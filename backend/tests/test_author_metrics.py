"""
Tests for author metrics calculator.
"""
import pytest
from services.author_metrics import AuthorMetricsCalculator


def test_calculate_h_index():
    """Test h-index calculation."""
    calculator = AuthorMetricsCalculator(None)
    
    # Test case 1: Standard h-index
    citations = [10, 8, 5, 4, 3]
    h_index = calculator.calculate_h_index(citations)
    assert h_index == 4
    
    # Test case 2: All zeros
    citations = [0, 0, 0]
    h_index = calculator.calculate_h_index(citations)
    assert h_index == 0
    
    # Test case 3: Single high citation
    citations = [100]
    h_index = calculator.calculate_h_index(citations)
    assert h_index == 1


def test_normalize_author_name():
    """Test author name normalization."""
    calculator = AuthorMetricsCalculator(None)
    
    # Test "Last, First" format
    name = "Smith, John"
    normalized = calculator._normalize_author_name(name)
    assert "John" in normalized
    assert "Smith" in normalized
    
    # Test regular format
    name = "John Smith"
    normalized = calculator._normalize_author_name(name)
    assert normalized == "John Smith"

