"""
Tests for PubMed downloader.
"""
import pytest
from services.pubmed_downloader import PubMedDownloader


def test_search_pubmed():
    """Test PubMed search functionality."""
    downloader = PubMedDownloader()
    
    # Search for a common topic
    pmids = downloader.search_pubmed(
        query="Multiple Sclerosis[MeSH Terms]",
        max_results=10
    )
    
    assert len(pmids) > 0
    assert all(isinstance(pmid, str) for pmid in pmids)


def test_fetch_paper_details():
    """Test fetching paper details."""
    downloader = PubMedDownloader()
    
    # Get some test PMIDs
    pmids = downloader.search_pubmed(
        query="Multiple Sclerosis[MeSH Terms]",
        max_results=5
    )
    
    if pmids:
        papers = downloader.fetch_paper_details(pmids[:2])
        
        assert len(papers) > 0
        assert "pmid" in papers[0]
        assert "title" in papers[0]
        assert "authors" in papers[0]


def test_download_by_topic():
    """Test downloading papers by topic."""
    downloader = PubMedDownloader()
    
    papers = downloader.download_by_topic(
        topic="Multiple Sclerosis",
        max_results=5,
        days_back=365
    )
    
    assert len(papers) <= 5
    if papers:
        assert "pmid" in papers[0]
        assert "title" in papers[0]

