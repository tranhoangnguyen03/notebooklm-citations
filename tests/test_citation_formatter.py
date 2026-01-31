#!/usr/bin/env python3
"""
Unit tests for citation_formatter.py

Run with: python -m pytest tests/test_citation_formatter.py
or simply: python tests/test_citation_formatter.py
"""

import sys
import os
import unittest

# Add scripts directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))

from citation_formatter import (
    Citation,
    CitationManager,
    process_rag_results,
    format_with_citations,
    extract_quote,
    is_sequential
)


class TestCitation(unittest.TestCase):
    """Test the Citation dataclass."""
    
    def test_citation_format_with_page(self):
        """Test citation formatting with page number."""
        citation = Citation(
            number=1,
            source_title="Test Document",
            quote="This is a test quote.",
            page="5"
        )
        
        expected = '[1] **Test Document** - "This is a test quote." (Page 5)'
        self.assertEqual(citation.format(), expected)
    
    def test_citation_format_without_page(self):
        """Test citation formatting without page number."""
        citation = Citation(
            number=2,
            source_title="Web Article",
            quote="Quote from web article."
        )
        
        expected = '[2] **Web Article** - "Quote from web article."'
        self.assertEqual(citation.format(), expected)


class TestCitationManager(unittest.TestCase):
    """Test the CitationManager class."""
    
    def test_add_single_citation(self):
        """Test adding a single citation."""
        manager = CitationManager()
        
        cite_num = manager.add_citation(
            source_title="Document A",
            quote="Quote from document A",
            page="10"
        )
        
        self.assertEqual(cite_num, 1)
        self.assertEqual(len(manager.citations), 1)
    
    def test_add_multiple_citations(self):
        """Test adding multiple citations."""
        manager = CitationManager()
        
        cite1 = manager.add_citation("Doc 1", "Quote 1")
        cite2 = manager.add_citation("Doc 2", "Quote 2")
        cite3 = manager.add_citation("Doc 3", "Quote 3")
        
        self.assertEqual(cite1, 1)
        self.assertEqual(cite2, 2)
        self.assertEqual(cite3, 3)
        self.assertEqual(len(manager.citations), 3)
    
    def test_duplicate_citation_reuse(self):
        """Test that duplicate citations reuse the same number."""
        manager = CitationManager()
        
        cite1 = manager.add_citation("Doc A", "Quote X", "5")
        cite2 = manager.add_citation("Doc A", "Quote X", "5")
        
        self.assertEqual(cite1, cite2)
        self.assertEqual(len(manager.citations), 1)
    
    def test_different_quote_same_source(self):
        """Test different quotes from same source get different numbers."""
        manager = CitationManager()
        
        cite1 = manager.add_citation("Doc A", "Quote 1")
        cite2 = manager.add_citation("Doc A", "Quote 2")
        
        self.assertNotEqual(cite1, cite2)
        self.assertEqual(len(manager.citations), 2)
    
    def test_format_references(self):
        """Test formatting the reference list."""
        manager = CitationManager()
        
        manager.add_citation("Doc 1", "Quote 1", "5")
        manager.add_citation("Doc 2", "Quote 2")
        
        references = manager.format_references()
        
        self.assertIn("## References", references)
        self.assertIn("[1] **Doc 1**", references)
        self.assertIn("[2] **Doc 2**", references)
    
    def test_empty_references(self):
        """Test formatting empty reference list."""
        manager = CitationManager()
        references = manager.format_references()
        
        self.assertEqual(references, "")


class TestProcessRagResults(unittest.TestCase):
    """Test the process_rag_results function."""
    
    def test_process_basic_rag_results(self):
        """Test processing basic RAG results."""
        rag_results = [
            {
                "source": "Document 1",
                "content": "This is the content from document 1.",
                "page": "10"
            },
            {
                "source": "Document 2",
                "content": "This is the content from document 2."
            }
        ]
        
        manager = process_rag_results(rag_results)
        
        self.assertEqual(len(manager.citations), 2)
        self.assertEqual(manager.citations[0].source_title, "Document 1")
        self.assertEqual(manager.citations[1].source_title, "Document 2")
    
    def test_process_empty_rag_results(self):
        """Test processing empty RAG results."""
        manager = process_rag_results([])
        
        self.assertEqual(len(manager.citations), 0)


class TestFormatWithCitations(unittest.TestCase):
    """Test the format_with_citations function."""
    
    def test_single_citation(self):
        """Test formatting with single citation."""
        text = "This is a claim"
        result = format_with_citations(text, [1])
        
        self.assertEqual(result, "This is a claim[1]")
    
    def test_two_citations(self):
        """Test formatting with two citations."""
        text = "This is a claim"
        result = format_with_citations(text, [1, 2])
        
        self.assertEqual(result, "This is a claim[1,2]")
    
    def test_multiple_citations(self):
        """Test formatting with multiple non-sequential citations."""
        text = "This is a claim"
        result = format_with_citations(text, [1, 3, 5])
        
        self.assertEqual(result, "This is a claim[1][3][5]")
    
    def test_sequential_citations(self):
        """Test formatting with sequential citations."""
        text = "This is a claim"
        result = format_with_citations(text, [1, 2, 3, 4])
        
        self.assertEqual(result, "This is a claim[1-4]")
    
    def test_no_citations(self):
        """Test formatting with no citations."""
        text = "This is a claim"
        result = format_with_citations(text, [])
        
        self.assertEqual(result, "This is a claim")


class TestExtractQuote(unittest.TestCase):
    """Test the extract_quote function."""
    
    def test_short_text(self):
        """Test extracting quote from short text."""
        text = "This is a short sentence."
        quote = extract_quote(text)
        
        self.assertEqual(quote, "This is a short sentence.")
    
    def test_long_text_truncation(self):
        """Test that long text is truncated."""
        text = "This is a very long piece of text. " * 20
        quote = extract_quote(text, max_length=100)
        
        self.assertLessEqual(len(quote), 105)  # Allow for "..."
        self.assertTrue(quote.endswith("..."))
    
    def test_first_sentence_extraction(self):
        """Test extracting first complete sentence."""
        text = "First sentence. Second sentence. Third sentence."
        quote = extract_quote(text)
        
        self.assertEqual(quote, "First sentence.")
    
    def test_whitespace_cleaning(self):
        """Test that excessive whitespace is cleaned."""
        text = "This  has   extra    whitespace."
        quote = extract_quote(text)
        
        self.assertNotIn("  ", quote)


class TestIsSequential(unittest.TestCase):
    """Test the is_sequential function."""
    
    def test_sequential_numbers(self):
        """Test sequential number detection."""
        self.assertTrue(is_sequential([1, 2, 3, 4, 5]))
        self.assertTrue(is_sequential([5, 6, 7]))
    
    def test_non_sequential_numbers(self):
        """Test non-sequential number detection."""
        self.assertFalse(is_sequential([1, 3, 5]))
        self.assertFalse(is_sequential([1, 2, 4]))
    
    def test_too_few_numbers(self):
        """Test that fewer than 3 numbers returns False."""
        self.assertFalse(is_sequential([1, 2]))
        self.assertFalse(is_sequential([1]))
    
    def test_unordered_sequential(self):
        """Test sequential detection with unordered input."""
        self.assertTrue(is_sequential([3, 1, 2]))  # Should sort first


class TestIntegration(unittest.TestCase):
    """Integration tests for complete workflows."""
    
    def test_complete_citation_workflow(self):
        """Test a complete citation workflow from RAG results to formatted output."""
        # Simulate RAG results
        rag_results = [
            {
                "source": "Research Paper 2024",
                "content": "The study found a 13% increase in productivity.",
                "page": "12"
            }
        ]
        
        # Process results
        manager = process_rag_results(rag_results)
        
        # Create cited text
        cited_text = format_with_citations("Productivity increased", [1])
        
        # Get references
        references = manager.format_references()
        
        # Verify output
        self.assertIn("[1]", cited_text)
        self.assertIn("Research Paper 2024", references)
        self.assertIn("13% increase", references)


def run_tests():
    """Run all tests."""
    unittest.main(argv=[''], verbosity=2, exit=False)


if __name__ == "__main__":
    print("Running NotebookLM Citations Unit Tests\n")
    run_tests()
