"""Download PubMed data for all major therapeutic areas."""
import argparse
import sys
import os
from tqdm import tqdm
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from database import init_db, SessionLocal
from services.pubmed_downloader import PubMedDownloader
from services.embeddings import EmbeddingService
from services.author_metrics import AuthorMetricsCalculator
from models import Paper
import logging

logger = logging.getLogger(__name__)

MAJOR_THERAPEUTIC_AREAS = [
    "Multiple Sclerosis", "Alzheimer's Disease", "Parkinson's Disease", "Epilepsy", "Stroke",
    "Breast Cancer", "Lung Cancer", "Colorectal Cancer", "Prostate Cancer", "Leukemia",
    "Rheumatoid Arthritis", "Type 1 Diabetes", "Type 2 Diabetes", "Obesity",
    "COVID-19", "HIV", "Asthma", "COPD", "Depression", "Anxiety Disorders",
    "Chronic Kidney Disease", "Heart Failure", "Hypertension", "Coronary Artery Disease",
]

def download_topic(topic, max_results, days_back, db, downloader):
    try:
        papers = downloader.download_by_topic(topic, max_results, days_back)
        if not papers: return 0
        new_count = 0
        for p in papers:
            if not db.query(Paper).filter(Paper.pmid == p["pmid"]).first():
                db.add(Paper(pmid=p["pmid"], title=p["title"], abstract=p.get("abstract"),
                    authors=p.get("authors", []), publication_date=p.get("publication_date"),
                    journal=p.get("journal"), mesh_terms=p.get("mesh_terms", []),
                    doi=p.get("doi"), citations=p.get("citations", 0)))
                new_count += 1
        db.commit()
        return new_count
    except Exception as e:
        logger.error(f"Error with {topic}: {e}")
        db.rollback()
        return 0

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--max-results-per-topic', type=int, default=200)
    parser.add_argument('--days-back', type=int, default=730)
    parser.add_argument('--topics', nargs='+', default=None)
    args = parser.parse_args()
    
    init_db()
    db = SessionLocal()
    topics = args.topics or MAJOR_THERAPEUTIC_AREAS
    
    logger.info(f"Downloading {len(topics)} topics...")
    downloader = PubMedDownloader()
    total = 0
    
    for topic in tqdm(topics):
        total += download_topic(topic, args.max_results_per_topic, args.days_back, db, downloader)
    
    logger.info(f"✅ Complete! {total} new papers")
    
    # Generate embeddings
    logger.info("Generating embeddings...")
    embedding_service = EmbeddingService()
    all_papers = [p for p in db.query(Paper).all() if not p.embeddings]
    if all_papers:
        texts = [f"{p.title} {p.abstract or ''}" for p in all_papers]
        paper_dicts = [{"id": p.id, "pmid": p.pmid, "title": p.title, "abstract": p.abstract} for p in all_papers]
        embedding_service.add_papers(paper_dicts, texts)
        embedding_service.save_index()
    
    # Update metrics
    calculator = AuthorMetricsCalculator(db)
    calculator.save_author_metrics(calculator.update_author_metrics(db.query(Paper).all()))
    
    logger.info(f"📊 Total papers: {db.query(Paper).count()}")
    db.close()

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format='%(levelname)s - %(message)s')
    main()
