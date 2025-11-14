"""
Script to download PubMed data for initial setup.
"""
import argparse
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database import init_db, SessionLocal
from services.pubmed_downloader import PubMedDownloader
from services.embeddings import EmbeddingService
from services.author_metrics import AuthorMetricsCalculator
from models import Paper

def main():
    parser = argparse.ArgumentParser(description='Download PubMed data')
    parser.add_argument('--topic', type=str, help='Research topic (e.g., "Multiple Sclerosis")')
    parser.add_argument('--max-results', type=int, default=100, help='Maximum number of papers')
    parser.add_argument('--days-back', type=int, default=365, help='Number of days to look back')
    args = parser.parse_args()
    
    # Initialize database
    init_db()
    db = SessionLocal()
    
    try:
        print(f"Downloading PubMed data...")
        print(f"Topic: {args.topic or 'Recent papers'}")
        print(f"Max results: {args.max_results}")
        print(f"Days back: {args.days_back}")
        
        # Download papers
        downloader = PubMedDownloader()
        
        if args.topic:
            papers = downloader.download_by_topic(
                topic=args.topic,
                max_results=args.max_results,
                days_back=args.days_back
            )
        else:
            papers = downloader.download_recent(
                max_results=args.max_results,
                days_back=args.days_back
            )
        
        print(f"\nDownloaded {len(papers)} papers")
        
        # Save to database
        print("Saving papers to database...")
        new_count = 0
        for paper_data in papers:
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
                new_count += 1
        
        db.commit()
        print(f"Saved {new_count} new papers to database")
        
        # Generate embeddings
        print("Generating embeddings...")
        embedding_service = EmbeddingService()
        
        all_papers = db.query(Paper).all()
        texts = []
        paper_dicts = []
        
        for paper in all_papers:
            text = f"{paper.title} {paper.abstract or ''}"
            texts.append(text)
            paper_dicts.append({
                "id": paper.id,
                "pmid": paper.pmid,
                "title": paper.title,
                "abstract": paper.abstract
            })
        
        if paper_dicts:
            embedding_service.add_papers(paper_dicts, texts)
            embedding_service.save_index()
            print(f"Generated embeddings for {len(paper_dicts)} papers")
        
        # Calculate author metrics
        print("Calculating author metrics...")
        calculator = AuthorMetricsCalculator(db)
        author_metrics = calculator.update_author_metrics(all_papers)
        calculator.save_author_metrics(author_metrics)
        print(f"Calculated metrics for {len(author_metrics)} authors")
        
        print("\n✅ Data download and processing complete!")
        print(f"Total papers: {len(all_papers)}")
        print(f"Total authors: {len(author_metrics)}")
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    main()

