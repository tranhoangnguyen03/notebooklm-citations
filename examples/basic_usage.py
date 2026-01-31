#!/usr/bin/env python3
"""
Basic usage example for NotebookLM-style citations.

This example shows the simplest way to use the citation formatter.
"""

import sys
import os

# Add scripts directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))

from citation_formatter import CitationManager, format_with_citations


def basic_example():
    """Demonstrate basic citation usage."""
    
    # Create a citation manager
    manager = CitationManager()
    
    # Add citations
    cite1 = manager.add_citation(
        source_title="Remote Work Study 2024",
        quote="We observed a 13% increase in productivity among remote workers.",
        page="12"
    )
    
    cite2 = manager.add_citation(
        source_title="Employee Satisfaction Report",
        quote="Satisfaction scores varied significantly by role, with management averaging 8.2/10.",
        page="7"
    )
    
    # Create response with citations
    response = f"Recent studies show remote work increases productivity by 13%[{cite1}], "
    response += f"though satisfaction varies by role[{cite2}]."
    
    # Add reference list
    response += "\n\n" + manager.format_references()
    
    print(response)


def multiple_citations_example():
    """Show how to cite multiple sources for a single claim."""
    
    manager = CitationManager()
    
    cite1 = manager.add_citation(
        source_title="Cloud Trends 2024",
        quote="Cloud adoption rates increased 34% year-over-year."
    )
    
    cite2 = manager.add_citation(
        source_title="Enterprise IT Survey",
        quote="87% of enterprises plan to increase cloud spending."
    )
    
    # Multiple citations for one claim
    response = format_with_citations(
        "Cloud adoption is accelerating",
        [cite1, cite2]
    )
    
    response += "\n\n" + manager.format_references()
    
    print("\n" + "="*60)
    print("MULTIPLE CITATIONS EXAMPLE")
    print("="*60)
    print(response)


def reusing_citations_example():
    """Demonstrate citation reuse."""
    
    manager = CitationManager()
    
    # Add citation
    cite1 = manager.add_citation(
        source_title="Q3 Financial Report",
        quote="Revenue grew 23% quarter-over-quarter, exceeding expectations.",
        page="5"
    )
    
    # Reuse the same citation multiple times
    response = f"The company performed well in Q3[{cite1}]. "
    response += f"Revenue growth was particularly strong[{cite1}]."
    
    response += "\n\n" + manager.format_references()
    
    print("\n" + "="*60)
    print("CITATION REUSE EXAMPLE")
    print("="*60)
    print(response)


if __name__ == "__main__":
    print("="*60)
    print("BASIC USAGE EXAMPLE")
    print("="*60)
    basic_example()
    
    multiple_citations_example()
    reusing_citations_example()
