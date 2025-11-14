"""
Main FastAPI application for the Medical Research Assistant.
"""
from fastapi import FastAPI, Depends, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Optional, Dict
import logging

from database import get_db, init_db
from services.pubmed_downloader import PubMedDownloader
from services.embeddings import EmbeddingService
from services.llm_service import LLMService
from services.author_metrics import AuthorMetricsCalculator
from services.google_sheets import GoogleSheetsService
from services.medical_terminology import MedicalTerminologyService
from services.conferences import ConferenceDiscoveryService
from services.resources import ResourceRecommendationService
from services.data_sources import MultiSourceSearcher
from models import Paper, Author, QueryHistory
from config import settings

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="Medical Research Assistant API",
    description="AI-powered medical research assistant for PubMed analysis",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify actual origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services (singletons)
embedding_service = EmbeddingService()
llm_service = LLMService()
google_sheets_service = GoogleSheetsService()
medical_terminology_service = MedicalTerminologyService(llm_service)
conference_service = ConferenceDiscoveryService()
resource_service = ResourceRecommendationService(llm_service)
multi_source_searcher = MultiSourceSearcher()


# Initialize database on startup
@app.on_event("startup")
async def startup_event():
    init_db()
    logger.info("Application started")


# Pydantic models for request/response
class QueryRequest(BaseModel):
    query: str
    use_perplexity: bool = False
    max_results: int = 10


class QueryResponse(BaseModel):
    answer: str
    citations: List[Dict]
    relevant_papers: List[Dict]
    perplexity_citations: List[str] = []


class KOLResponse(BaseModel):
    name: str
    affiliation: Optional[str]
    email: Optional[str]
    h_index: int
    publication_count: int
    total_citations: int
    research_topics: List[str]


class PaperResponse(BaseModel):
    pmid: str
    title: str
    abstract: Optional[str]
    authors: List[Dict]
    publication_date: Optional[str]
    journal: Optional[str]
    mesh_terms: List[str]
    doi: Optional[str]
    citations: int


# API Endpoints

@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "Medical Research Assistant API",
        "version": "1.0.0",
        "status": "running"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}


@app.post("/api/query", response_model=QueryResponse)
async def query(
    request: QueryRequest,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):
    """
    Process a natural language query and return an answer with citations.
    """
    try:
        # Search for relevant papers using embeddings
        search_results = embedding_service.search(
            query_text=request.query,
            k=request.max_results
        )
        
        # Get full paper details from database
        pmids = [r["pmid"] for r in search_results if r.get("pmid")]
        papers = db.query(Paper).filter(Paper.pmid.in_(pmids)).all()
        
        # Convert to dict format
        paper_dicts = []
        for paper in papers:
            paper_dict = {
                "pmid": paper.pmid,
                "title": paper.title,
                "abstract": paper.abstract,
                "authors": paper.authors or [],
                "publication_date": str(paper.publication_date) if paper.publication_date else None,
                "journal": paper.journal,
                "mesh_terms": paper.mesh_terms or [],
                "doi": paper.doi,
                "citations": paper.citations
            }
            # Add score from search results
            for result in search_results:
                if result.get("pmid") == paper.pmid:
                    paper_dict["score"] = result.get("score", 0)
                    break
            paper_dicts.append(paper_dict)
        
        # Generate RAG answer
        rag_result = await llm_service.generate_rag_answer(
            query=request.query,
            retrieved_papers=paper_dicts,
            use_perplexity=request.use_perplexity
        )
        
        # Save query to history
        query_history = QueryHistory(
            query=request.query,
            response=rag_result["answer"],
            relevant_papers=pmids
        )
        db.add(query_history)
        db.commit()
        
        return QueryResponse(**rag_result)
    
    except Exception as e:
        logger.error(f"Error processing query: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/kols", response_model=List[KOLResponse])
async def get_kols(
    topic: Optional[str] = None,
    min_h_index: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """
    Get top KOLs (Key Opinion Leaders) ranked by metrics.
    """
    try:
        calculator = AuthorMetricsCalculator(db)
        authors = calculator.get_top_kols(
            topic=topic,
            min_h_index=min_h_index,
            limit=limit
        )
        
        return [
            KOLResponse(
                name=author.name,
                affiliation=author.affiliation,
                email=author.email,
                h_index=author.h_index,
                publication_count=author.publication_count,
                total_citations=author.total_citations,
                research_topics=author.research_topics or []
            )
            for author in authors
        ]
    except Exception as e:
        logger.error(f"Error fetching KOLs: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/papers", response_model=List[PaperResponse])
async def search_papers(
    query: Optional[str] = None,
    topic: Optional[str] = None,
    limit: int = 50,
    db: Session = Depends(get_db)
):
    """
    Search papers with optional filters.
    """
    try:
        db_query = db.query(Paper)
        
        if query:
            # Simple text search in title and abstract
            db_query = db_query.filter(
                (Paper.title.contains(query)) |
                (Paper.abstract.contains(query))
            )
        
        if topic:
            # Search in MeSH terms
            db_query = db_query.filter(Paper.mesh_terms.contains([topic]))
        
        papers = db_query.order_by(Paper.publication_date.desc()).limit(limit).all()
        
        return [
            PaperResponse(
                pmid=paper.pmid,
                title=paper.title,
                abstract=paper.abstract,
                authors=paper.authors or [],
                publication_date=str(paper.publication_date) if paper.publication_date else None,
                journal=paper.journal,
                mesh_terms=paper.mesh_terms or [],
                doi=paper.doi,
                citations=paper.citations
            )
            for paper in papers
        ]
    except Exception as e:
        logger.error(f"Error searching papers: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/export-to-sheets")
async def export_to_sheets(
    query: str,
    answer: str,
    papers: List[Dict],
    sheet_name: str = "Query Results"
):
    """
    Export query results to Google Sheets.
    """
    try:
        success = google_sheets_service.export_query_results(
            query=query,
            answer=answer,
            papers=papers,
            sheet_name=sheet_name
        )
        
        if success:
            return {"status": "success", "message": "Results exported to Google Sheets"}
        else:
            raise HTTPException(status_code=500, detail="Failed to export to Google Sheets")
    except Exception as e:
        logger.error(f"Error exporting to sheets: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/update-data")
async def update_data(
    topic: Optional[str] = None,
    max_results: int = 1000,
    days_back: int = 365,
    background_tasks: BackgroundTasks = None,
    db: Session = Depends(get_db)
):
    """
    Trigger data update from PubMed.
    This is a long-running operation, so it runs in the background.
    """
    async def update_task():
        try:
            downloader = PubMedDownloader()
            
            if topic:
                papers = downloader.download_by_topic(
                    topic=topic,
                    max_results=max_results,
                    days_back=days_back
                )
            else:
                papers = downloader.download_recent(
                    max_results=max_results,
                    days_back=days_back
                )
            
            # Save papers to database
            for paper_data in papers:
                # Check if paper exists
                existing = db.query(Paper).filter(Paper.pmid == paper_data["pmid"]).first()
                
                if not existing:
                    paper = Paper(
                        pmid=paper_data["pmid"],
                        title=paper_data["title"],
                        abstract=paper_data.get("abstract"),
                        authors=paper_data.get("authors", []),
                        publication_date=paper_data.get("publication_date"),
                        journal=paper_data.get("journal"),
                        mesh_terms=paper_data.get("mesh_terms", []),
                        doi=paper_data.get("doi"),
                        citations=paper_data.get("citations", 0)
                    )
                    db.add(paper)
            
            db.commit()
            
            # Generate embeddings for new papers
            new_papers = db.query(Paper).filter(
                ~Paper.id.in_([e.id for e in db.query(Paper).join(Paper.embeddings).all()])
            ).all()
            
            if new_papers:
                texts = []
                paper_dicts = []
                for paper in new_papers:
                    text = f"{paper.title} {paper.abstract or ''}"
                    texts.append(text)
                    paper_dicts.append({"id": paper.id, "pmid": paper.pmid, "title": paper.title, "abstract": paper.abstract})
                
                embedding_service.add_papers(paper_dicts, texts)
                embedding_service.save_index()
            
            # Update author metrics
            all_papers = db.query(Paper).all()
            calculator = AuthorMetricsCalculator(db)
            author_metrics = calculator.update_author_metrics(all_papers)
            calculator.save_author_metrics(author_metrics)
            
            logger.info(f"Data update completed: {len(papers)} papers processed")
        
        except Exception as e:
            logger.error(f"Error in background update: {e}")
    
    if background_tasks:
        background_tasks.add_task(update_task)
        return {"status": "started", "message": "Data update started in background"}
    else:
        await update_task()
        return {"status": "completed", "message": "Data update completed"}


@app.get("/api/stats")
async def get_stats(db: Session = Depends(get_db)):
    """Get statistics about the database."""
    paper_count = db.query(Paper).count()
    author_count = db.query(Author).count()
    index_stats = embedding_service.get_index_stats()
    
    return {
        "papers": paper_count,
        "authors": author_count,
        "vector_index": index_stats
    }


class ExplainTermRequest(BaseModel):
    term: str
    context: Optional[str] = None


class ExplainAbstractRequest(BaseModel):
    abstract: str


@app.post("/api/explain-term")
async def explain_term(request: ExplainTermRequest):
    """
    Explain a medical term or concept.
    """
    try:
        explanation = await medical_terminology_service.explain_term(request.term, request.context)
        return explanation
    except Exception as e:
        logger.error(f"Error explaining term: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/explain-abstract")
async def explain_abstract(request: ExplainAbstractRequest):
    """
    Provide a simplified explanation of a research abstract.
    """
    try:
        explanation = await medical_terminology_service.explain_abstract(request.abstract)
        return explanation
    except Exception as e:
        logger.error(f"Error explaining abstract: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/conferences")
async def get_conferences(
    topic: Optional[str] = None,
    specialty: Optional[str] = None,
    limit: int = 10
):
    """
    Get upcoming medical conferences related to a topic.
    """
    try:
        if topic:
            conferences = conference_service.search_conferences(topic)
        else:
            conferences = await conference_service.get_upcoming_conferences(specialty, limit)
        return {"conferences": conferences}
    except Exception as e:
        logger.error(f"Error fetching conferences: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/resources")
async def get_resources(
    topic: str,
    resource_types: Optional[str] = None
):
    """
    Get recommended learning resources for a topic.
    
    Args:
        topic: Medical topic
        resource_types: Comma-separated list (books,courses,journals,online_resources)
    """
    try:
        types_list = resource_types.split(",") if resource_types else ["books", "courses", "journals"]
        recommendations = await resource_service.recommend_resources(topic, types_list)
        return recommendations
    except Exception as e:
        logger.error(f"Error getting resources: {e}")
        raise HTTPException(status_code=500, detail=str(e))


class MultiSourceSearchRequest(BaseModel):
    query: str
    sources: Optional[str] = None
    max_results: int = 10


@app.post("/api/search-multi-source")
async def search_multi_source(request: MultiSourceSearchRequest):
    """
    Search across multiple data sources (PubMed, Google Scholar, Cochrane).
    
    Args:
        query: Search query
        sources: Comma-separated list (pubmed,scholar,cochrane)
        max_results: Max results per source
    """
    try:
        sources_list = request.sources.split(",") if request.sources else ["pubmed"]
        
        # Set PubMed downloader if needed
        if "pubmed" in sources_list:
            downloader = PubMedDownloader()
            multi_source_searcher.set_pubmed_downloader(downloader)
        
        results = multi_source_searcher.search_all_sources(
            query=request.query,
            sources=sources_list,
            max_results_per_source=request.max_results
        )
        
        return results
    except Exception as e:
        logger.error(f"Error in multi-source search: {e}")
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=settings.host, port=settings.port)

