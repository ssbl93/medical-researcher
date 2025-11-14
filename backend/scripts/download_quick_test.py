"""Quick test script - download just a few topics for testing."""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from database import init_db, SessionLocal
from services.pubmed_downloader import PubMedDownloader
from services.embeddings import EmbeddingService
from services.author_metrics import AuthorMetricsCalculator
from models import Paper
import logging

logging.basicConfig(level=logging.INFO, format='%(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Just 3 topics for quick testing
TEST_TOPICS = ["Multiple Sclerosis", "Alzheimer's Disease", "Breast Cancer"]

def main():
    init_db()
    db = SessionLocal()
    downloader = PubMedDownloader()
    
    logger.info(f"Quick test: Downloading {len(TEST_TOPICS)} topics (50 papers each)...")
    
    total = 0
    for topic in TEST_TOPICS:
        logger.info(f"📥 {topic}...")
        papers = downloader.download_by_topic(topic, max_results=50, days_back=365)
        if papers:
            for p in papers:
                if not db.query(Paper).filter(Paper.pmid == p["pmid"]).first():
                    db.add(Paper(pmid=p["pmid"], title=p["title"], abstract=p.get("abstract"),
                        authors=p.get("authors", []), publication_date=p.get("publication_date"),
                        journal=p.get("journal"), mesh_terms=p.get("mesh_terms", []),
                        doi=p.get("doi"), citations=p.get("citations", 0)))
                    total += 1
            db.commit()
    
    logger.info(f"✅ Downloaded {total} papers")
    
    # Quick embeddings
    if total > 0:
        logger.info("Generating embeddings...")
        embedding_service = EmbeddingService()
        new_papers = [p for p in db.query(Paper).all() if not p.embeddings]
        if new_papers:
            texts = [f"{p.title} {p.abstract or ''}" for p in new_papers]
            paper_dicts = [{"id": p.id, "pmid": p.pmid, "title": p.title, "abstract": p.abstract} for p in new_papers]
            embedding_service.add_papers(paper_dicts, texts)
            embedding_service.save_index()
    
    logger.info(f"📊 Total papers: {db.query(Paper).count()}")
    db.close()

if __name__ == "__main__":
    main()

