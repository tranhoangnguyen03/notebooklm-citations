#!/usr/bin/env python3
"""
Advanced citation patterns for NotebookLM-style citations.

Demonstrates complex scenarios like conflicting sources, sequential citations,
and multi-level references.
"""

import sys
import os

# Add scripts directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))

from citation_formatter import CitationManager, format_with_citations, is_sequential


def conflicting_sources_example():
    """Handle sources that disagree."""
    
    print("="*70)
    print("CONFLICTING SOURCES")
    print("="*70 + "\n")
    
    manager = CitationManager()
    
    cite1 = manager.add_citation(
        source_title="Market Analysis Firm A",
        quote="We project the market will reach $500 billion by 2025 based on current growth trajectories."
    )
    
    cite2 = manager.add_citation(
        source_title="Market Analysis Firm B", 
        quote="Our models indicate a market size of $750 billion by 2025, assuming continued investment trends."
    )
    
    response = "Market size estimates vary significantly, with projections ranging "
    response += f"from $500B[{cite1}] to $750B[{cite2}]."
    
    response += "\n\n" + manager.format_references()
    
    print(response)


def sequential_citations_example():
    """Use sequential citation notation [1-5]."""
    
    print("\n" + "="*70)
    print("SEQUENTIAL CITATIONS")
    print("="*70 + "\n")
    
    manager = CitationManager()
    
    # Add multiple sequential citations
    citations = []
    for i in range(1, 6):
        cite = manager.add_citation(
            source_title=f"Research Study {i}",
            quote=f"Study {i} confirms the hypothesis with p < 0.05."
        )
        citations.append(cite)
    
    # Check if sequential
    if is_sequential(citations):
        response = f"Multiple studies confirm this finding[{citations[0]}-{citations[-1]}]."
    else:
        response = "Multiple studies confirm this finding"
        response += "".join([f"[{c}]" for c in citations]) + "."
    
    response += "\n\n" + manager.format_references()
    
    print(response)


def mixed_citation_types_example():
    """Combine different citation patterns in one response."""
    
    print("\n" + "="*70)
    print("MIXED CITATION TYPES")
    print("="*70 + "\n")
    
    manager = CitationManager()
    
    # Single citations
    cite1 = manager.add_citation(
        source_title="Industry Overview 2024",
        quote="The industry grew 28% year-over-year, the fastest rate in a decade.",
        page="5"
    )
    
    # Multiple citations for one claim
    cite2 = manager.add_citation(
        source_title="Consumer Survey",
        quote="Consumer confidence reached an all-time high of 89.5.",
        page="12"
    )
    
    cite3 = manager.add_citation(
        source_title="Economic Indicators Report",
        quote="Consumer spending increased across all categories.",
        page="8"
    )
    
    # Another single citation
    cite4 = manager.add_citation(
        source_title="Federal Reserve Statement",
        quote="We observe strong economic fundamentals supporting continued growth.",
        page="2"
    )
    
    # Construct response with mixed patterns
    response = f"The industry experienced record growth[{cite1}], driven by strong "
    response += f"consumer confidence[{cite2}][{cite3}]. Economic fundamentals remain "
    response += f"solid[{cite4}]."
    
    response += "\n\n" + manager.format_references()
    
    print(response)


def no_page_numbers_example():
    """Handle sources without page numbers (web articles, emails, etc.)."""
    
    print("\n" + "="*70)
    print("SOURCES WITHOUT PAGE NUMBERS")
    print("="*70 + "\n")
    
    manager = CitationManager()
    
    cite1 = manager.add_citation(
        source_title="TechCrunch Article",
        quote="The startup announced $50M Series B funding led by Sequoia Capital."
        # No page number for web article
    )
    
    cite2 = manager.add_citation(
        source_title="CEO Email to Staff",
        quote="We're excited to welcome 50 new team members this quarter."
        # No page number for email
    )
    
    cite3 = manager.add_citation(
        source_title="Company Blog Post",
        quote="Our new AI feature is now available to all premium users."
        # No page number for blog
    )
    
    response = f"The company raised $50M in Series B funding[{cite1}], "
    response += f"plans to expand the team significantly[{cite2}], "
    response += f"and launched a new AI feature[{cite3}]."
    
    response += "\n\n" + manager.format_references()
    
    print(response)


def duplicate_citation_handling():
    """Show how duplicate citations are handled."""
    
    print("\n" + "="*70)
    print("DUPLICATE CITATION HANDLING")
    print("="*70 + "\n")
    
    manager = CitationManager()
    
    # Add citation
    cite1 = manager.add_citation(
        source_title="Annual Report 2024",
        quote="Revenue reached $1.2 billion, a 45% increase from 2023.",
        page="3"
    )
    
    # Try to add the EXACT same citation again
    cite1_duplicate = manager.add_citation(
        source_title="Annual Report 2024",
        quote="Revenue reached $1.2 billion, a 45% increase from 2023.",
        page="3"
    )
    
    print(f"First citation number: {cite1}")
    print(f"Duplicate citation number: {cite1_duplicate}")
    print(f"Same citation reused: {cite1 == cite1_duplicate}\n")
    
    # Different quote from same source gets new number
    cite2 = manager.add_citation(
        source_title="Annual Report 2024",
        quote="Customer acquisition costs decreased by 30%.",
        page="7"
    )
    
    print(f"Different quote citation number: {cite2}")
    print(f"Total unique citations: {len(manager.citations)}\n")
    
    response = f"The company achieved record revenue[{cite1}] while improving "
    response += f"efficiency metrics[{cite2}]. The revenue growth[{cite1_duplicate}] "
    response += "was particularly impressive."
    
    response += "\n\n" + manager.format_references()
    
    print(response)


def long_quote_handling():
    """Handle long quotes with truncation."""
    
    print("\n" + "="*70)
    print("LONG QUOTE HANDLING")
    print("="*70 + "\n")
    
    manager = CitationManager()
    
    long_text = """The research methodology involved a comprehensive analysis of over 
    10,000 participants across 50 different geographic regions, with data collection 
    spanning a period of 18 months. Each participant completed a detailed questionnaire 
    consisting of 150 questions covering various aspects of their daily routines, 
    work habits, and productivity metrics."""
    
    # Citation formatter will automatically extract a meaningful quote
    from citation_formatter import extract_quote
    
    quote = extract_quote(long_text, max_length=150)
    
    cite = manager.add_citation(
        source_title="Large Scale Research Study",
        quote=quote,
        page="45"
    )
    
    response = f"The study employed rigorous methodology[{cite}]."
    
    response += "\n\n" + manager.format_references()
    
    print(response)


if __name__ == "__main__":
    conflicting_sources_example()
    sequential_citations_example()
    mixed_citation_types_example()
    no_page_numbers_example()
    duplicate_citation_handling()
    long_quote_handling()
