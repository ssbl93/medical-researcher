"""
Tests for embedding service.
"""
import pytest
import numpy as np
from services.embeddings import EmbeddingService


def test_generate_embedding():
    """Test embedding generation."""
    service = EmbeddingService()
    
    text = "This is a test abstract about medical research."
    embedding = service.generate_embedding(text)
    
    assert isinstance(embedding, np.ndarray)
    assert embedding.shape == (service.embedding_dim,)
    assert embedding.dtype == np.float32


def test_generate_embeddings_batch():
    """Test batch embedding generation."""
    service = EmbeddingService()
    
    texts = [
        "First abstract about Multiple Sclerosis.",
        "Second abstract about Alzheimer's disease.",
        "Third abstract about cancer research."
    ]
    
    embeddings = service.generate_embeddings_batch(texts)
    
    assert embeddings.shape[0] == len(texts)
    assert embeddings.shape[1] == service.embedding_dim
    assert embeddings.dtype == np.float32


def test_add_and_search():
    """Test adding papers and searching."""
    service = EmbeddingService()
    
    papers = [
        {"id": 1, "pmid": "12345", "title": "Test Paper 1", "abstract": "This is about Multiple Sclerosis."},
        {"id": 2, "pmid": "12346", "title": "Test Paper 2", "abstract": "This is about Alzheimer's disease."}
    ]
    
    texts = [
        "Test Paper 1 This is about Multiple Sclerosis.",
        "Test Paper 2 This is about Alzheimer's disease."
    ]
    
    service.add_papers(papers, texts)
    
    # Search
    results = service.search("Multiple Sclerosis", k=2)
    
    assert len(results) > 0
    assert results[0]["pmid"] in ["12345", "12346"]

