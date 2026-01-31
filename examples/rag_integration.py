#!/usr/bin/env python3
"""
RAG integration example for NotebookLM-style citations.

This example shows how to integrate the citation formatter with a RAG system.
"""

import sys
import os

# Add scripts directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))

from citation_formatter import CitationManager, process_rag_results


def simulate_rag_query(query):
    """
    Simulate a RAG system returning relevant documents.
    
    In a real system, this would:
    1. Embed the query
    2. Search a vector database
    3. Return the most relevant chunks
    """
    
    # Simulated RAG results
    if "productivity" in query.lower():
        return [
            {
                "source": "Remote Work Productivity Study 2023",
                "content": "We observed a 13% increase in productivity among remote workers compared to their in-office counterparts over the six-month study period. This was consistent across different industries and company sizes.",
                "page": "12",
                "score": 0.95
            },
            {
                "source": "Workplace Efficiency Report",
                "content": "Remote workers reported 22% fewer distractions and completed tasks 15% faster on average. However, collaboration tasks took longer.",
                "page": "8",
                "score": 0.87
            }
        ]
    
    elif "climate" in query.lower():
        return [
            {
                "source": "IPCC Climate Report 2024",
                "content": "Global temperatures have risen 1.1°C above pre-industrial levels as of 2024. Without immediate action, warming could exceed 1.5°C by 2030.",
                "page": "23",
                "score": 0.98
            },
            {
                "source": "Environmental Impact Study",
                "content": "Carbon emissions must decrease by 45% by 2030 to limit warming to 1.5°C according to scientific consensus.",
                "page": "15",
                "score": 0.92
            }
        ]
    
    return []


def generate_rag_response_with_citations(query):
    """
    Complete RAG pipeline with citations.
    
    1. Retrieve relevant documents
    2. Generate response
    3. Add citations
    4. Format references
    """
    
    print(f"Query: {query}\n")
    
    # Step 1: Retrieve documents
    rag_results = simulate_rag_query(query)
    
    if not rag_results:
        return "No relevant information found."
    
    # Step 2: Process into citations
    manager = process_rag_results(rag_results)
    
    # Step 3: Generate response with citations
    # In a real system, this would use an LLM to generate the response
    if "productivity" in query.lower():
        response = "Studies show that remote work significantly increases productivity[1], "
        response += "with workers reporting fewer distractions and faster task completion[2]."
    
    elif "climate" in query.lower():
        response = "Global temperatures have risen 1.1°C above pre-industrial levels[1]. "
        response += "To limit warming to 1.5°C, emissions must decrease by 45% by 2030[2]."
    
    # Step 4: Add reference list
    response += "\n\n" + manager.format_references()
    
    return response


def rag_integration_example():
    """Demonstrate full RAG integration."""
    
    print("="*70)
    print("RAG INTEGRATION EXAMPLE")
    print("="*70 + "\n")
    
    # Example 1: Productivity query
    query1 = "How does remote work affect productivity?"
    response1 = generate_rag_response_with_citations(query1)
    print(response1)
    
    print("\n" + "="*70 + "\n")
    
    # Example 2: Climate query
    query2 = "What is the current state of climate change?"
    response2 = generate_rag_response_with_citations(query2)
    print(response2)


def custom_rag_format_example():
    """Show how to work with custom RAG output formats."""
    
    print("\n" + "="*70)
    print("CUSTOM RAG FORMAT EXAMPLE")
    print("="*70 + "\n")
    
    # Custom RAG format (different field names)
    custom_results = [
        {
            "document_name": "Sales Analysis Q4",
            "text": "Q4 sales exceeded targets by 18%, driven primarily by enterprise customers.",
            "metadata": {"page_num": "3", "section": "Executive Summary"}
        },
        {
            "document_name": "Marketing Report",
            "text": "Lead generation increased 45% after implementing the new strategy.",
            "metadata": {"page_num": "7", "section": "Results"}
        }
    ]
    
    # Convert to standard format
    manager = CitationManager()
    
    for result in custom_results:
        cite_num = manager.add_citation(
            source_title=result["document_name"],
            quote=result["text"][:150],  # Truncate if needed
            page=result["metadata"].get("page_num")
        )
    
    # Generate response
    response = "The company had a strong Q4, with sales exceeding targets[1] "
    response += "and successful lead generation from the new marketing strategy[2]."
    
    response += "\n\n" + manager.format_references()
    
    print(response)


if __name__ == "__main__":
    rag_integration_example()
    custom_rag_format_example()
