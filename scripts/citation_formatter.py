#!/usr/bin/env python3
"""
NotebookLM-style citation generator for RAG systems.

This script helps format RAG retrieval results into NotebookLM-style citations.
"""

import json
import re
from typing import List, Dict, Any
from dataclasses import dataclass


@dataclass
class Citation:
    """Represents a single citation."""
    number: int
    source_title: str
    quote: str
    page: str = None
    
    def format(self) -> str:
        """Format citation in NotebookLM style."""
        citation = f"[{self.number}] **{self.source_title}** - \"{self.quote}\""
        if self.page:
            citation += f" (Page {self.page})"
        return citation


class CitationManager:
    """Manages citations for NotebookLM-style formatting."""
    
    def __init__(self):
        self.citations: List[Citation] = []
        self.citation_map: Dict[str, int] = {}  # Maps source content to citation number
    
    def add_citation(self, source_title: str, quote: str, page: str = None) -> int:
        """
        Add a citation and return its number.
        
        If the exact quote from this source already exists, return existing number.
        Otherwise, create new citation.
        """
        # Create unique key for this source+quote combination
        key = f"{source_title}::{quote}"
        
        if key in self.citation_map:
            return self.citation_map[key]
        
        citation_num = len(self.citations) + 1
        citation = Citation(
            number=citation_num,
            source_title=source_title,
            quote=quote,
            page=page
        )
        
        self.citations.append(citation)
        self.citation_map[key] = citation_num
        
        return citation_num
    
    def format_references(self) -> str:
        """Format all citations as a reference list."""
        if not self.citations:
            return ""
        
        references = ["## References\n"]
        for citation in self.citations:
            references.append(citation.format())
        
        return "\n\n".join(references)


def process_rag_results(rag_results: List[Dict[str, Any]]) -> CitationManager:
    """
    Process RAG retrieval results into citations.
    
    Expected format for each result:
    {
        "source": "Document Title",
        "content": "Retrieved text content",
        "page": "5" (optional),
        "score": 0.95 (optional)
    }
    """
    manager = CitationManager()
    
    for result in rag_results:
        source = result.get("source", "Unknown Source")
        content = result.get("content", "")
        page = result.get("page")
        
        # Extract meaningful quote (first sentence or up to 200 chars)
        quote = extract_quote(content)
        
        manager.add_citation(source, quote, page)
    
    return manager


def extract_quote(text: str, max_length: int = 200) -> str:
    """Extract a meaningful quote from text content."""
    # Clean whitespace
    text = " ".join(text.split())
    
    # Try to get first complete sentence
    sentences = re.split(r'[.!?]+', text)
    if sentences and len(sentences[0]) < max_length:
        return sentences[0].strip() + "."
    
    # Otherwise truncate at max_length
    if len(text) <= max_length:
        return text.strip()
    
    # Truncate at last complete word before max_length
    truncated = text[:max_length].rsplit(' ', 1)[0]
    return truncated.strip() + "..."


def format_with_citations(text: str, citation_numbers: List[int]) -> str:
    """
    Add citation numbers to text.
    
    Args:
        text: The text to add citations to
        citation_numbers: List of citation numbers to add
    
    Returns:
        Text with inline citations
    """
    if not citation_numbers:
        return text
    
    # Format citations based on count and sequence
    if len(citation_numbers) == 1:
        citations_str = f"[{citation_numbers[0]}]"
    elif len(citation_numbers) == 2:
        citations_str = f"[{citation_numbers[0]},{citation_numbers[1]}]"
    elif is_sequential(citation_numbers):
        citations_str = f"[{citation_numbers[0]}-{citation_numbers[-1]}]"
    else:
        # Multiple non-sequential citations
        citations_str = "".join([f"[{n}]" for n in citation_numbers])
    
    return f"{text}{citations_str}"


def is_sequential(numbers: List[int]) -> bool:
    """Check if list of numbers is sequential."""
    if len(numbers) < 3:
        return False
    sorted_nums = sorted(numbers)
    return sorted_nums == list(range(sorted_nums[0], sorted_nums[-1] + 1))


# Example usage
if __name__ == "__main__":
    # Example RAG results
    rag_results = [
        {
            "source": "Remote Work Study 2024",
            "content": "We observed a 13% increase in productivity among remote workers compared to their in-office counterparts over the six-month study period. This was consistent across different industries.",
            "page": "12"
        },
        {
            "source": "Employee Satisfaction Report",
            "content": "Satisfaction scores varied significantly by role, with management positions averaging 8.2/10 compared to 6.5/10 for individual contributors.",
            "page": "7"
        },
        {
            "source": "Junior Employee Survey",
            "content": "45% of junior employees (0-2 years experience) reported feelings of isolation and disconnection from team culture when working remotely.",
            "page": "3"
        }
    ]
    
    # Process into citations
    manager = process_rag_results(rag_results)
    
    # Create text with citations
    text = "The study found that remote work increased productivity by 13%"
    cited_text = format_with_citations(text, [1])
    
    print(cited_text)
    print()
    print(manager.format_references())
