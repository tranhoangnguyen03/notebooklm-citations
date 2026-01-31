#!/usr/bin/env python3
"""
Framework integration examples for NotebookLM-style citations.

Shows how to integrate with popular RAG frameworks like LangChain and LlamaIndex.
These are conceptual examples - actual integration would require installing the frameworks.
"""

import sys
import os

# Add scripts directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))

from citation_formatter import CitationManager


def langchain_integration_example():
    """
    Conceptual example of LangChain integration.
    
    Note: This is a simplified example. Real implementation would require:
    pip install langchain chromadb openai
    """
    
    print("="*70)
    print("LANGCHAIN INTEGRATION (Conceptual)")
    print("="*70 + "\n")
    
    # Simulated LangChain retrieval results
    # In real code, this would come from:
    # from langchain.vectorstores import Chroma
    # retriever = Chroma(...).as_retriever()
    # docs = retriever.get_relevant_documents(query)
    
    class MockDocument:
        def __init__(self, page_content, metadata):
            self.page_content = page_content
            self.metadata = metadata
    
    langchain_docs = [
        MockDocument(
            page_content="AI adoption in enterprises increased 45% in 2024.",
            metadata={"source": "Enterprise AI Report 2024", "page": 12}
        ),
        MockDocument(
            page_content="Companies report 30% efficiency gains from AI implementation.",
            metadata={"source": "AI ROI Study", "page": 8}
        )
    ]
    
    # Convert to citations
    manager = CitationManager()
    
    for doc in langchain_docs:
        manager.add_citation(
            source_title=doc.metadata.get("source", "Unknown"),
            quote=doc.page_content[:200],
            page=str(doc.metadata.get("page", ""))
        )
    
    # Generate response
    response = "Recent data shows rapid AI adoption in enterprises[1], "
    response += "with significant efficiency improvements[2]."
    
    response += "\n\n" + manager.format_references()
    
    print(response)
    print("\nIntegration code pattern:")
    print("""
# Real LangChain integration:
from langchain.vectorstores import Chroma
from citation_formatter import CitationManager

retriever = Chroma(...).as_retriever()
docs = retriever.get_relevant_documents(query)

manager = CitationManager()
for doc in docs:
    manager.add_citation(
        source_title=doc.metadata["source"],
        quote=doc.page_content[:200],
        page=str(doc.metadata.get("page", ""))
    )
    """)


def llamaindex_integration_example():
    """
    Conceptual example of LlamaIndex integration.
    
    Note: Real implementation would require:
    pip install llama-index
    """
    
    print("\n" + "="*70)
    print("LLAMAINDEX INTEGRATION (Conceptual)")
    print("="*70 + "\n")
    
    # Simulated LlamaIndex node results
    # In real code, this would come from:
    # from llama_index import VectorStoreIndex
    # index = VectorStoreIndex.from_documents(documents)
    # response = index.as_query_engine().query(query)
    
    class MockNode:
        def __init__(self, text, metadata):
            self.text = text
            self.metadata = metadata
    
    llamaindex_nodes = [
        MockNode(
            text="Cloud computing costs decreased 23% due to optimization.",
            metadata={"file_name": "Cloud Cost Analysis 2024", "page_label": "15"}
        ),
        MockNode(
            text="Migration to cloud reduced infrastructure overhead significantly.",
            metadata={"file_name": "IT Infrastructure Report", "page_label": "7"}
        )
    ]
    
    # Convert to citations
    manager = CitationManager()
    
    for node in llamaindex_nodes:
        manager.add_citation(
            source_title=node.metadata.get("file_name", "Unknown"),
            quote=node.text,
            page=node.metadata.get("page_label", "")
        )
    
    # Generate response
    response = "Cloud adoption led to significant cost savings[1] "
    response += "and reduced infrastructure complexity[2]."
    
    response += "\n\n" + manager.format_references()
    
    print(response)
    print("\nIntegration code pattern:")
    print("""
# Real LlamaIndex integration:
from llama_index import VectorStoreIndex
from citation_formatter import CitationManager

index = VectorStoreIndex.from_documents(documents)
response = index.as_query_engine().query(query)

manager = CitationManager()
for node in response.source_nodes:
    manager.add_citation(
        source_title=node.metadata["file_name"],
        quote=node.text,
        page=node.metadata.get("page_label", "")
    )
    """)


def custom_vector_db_example():
    """
    Example with a custom vector database implementation.
    """
    
    print("\n" + "="*70)
    print("CUSTOM VECTOR DATABASE INTEGRATION")
    print("="*70 + "\n")
    
    # Simulated vector DB results
    vector_results = [
        {
            "id": "doc_123",
            "text": "Machine learning model accuracy improved from 85% to 94%.",
            "metadata": {
                "title": "ML Performance Report Q4",
                "author": "Data Science Team",
                "date": "2024-01-15",
                "page": 22
            },
            "similarity_score": 0.92
        },
        {
            "id": "doc_456",
            "text": "Training time reduced by 40% using new optimization techniques.",
            "metadata": {
                "title": "Model Optimization Study",
                "author": "Research Lab",
                "date": "2024-01-10", 
                "page": 11
            },
            "similarity_score": 0.88
        }
    ]
    
    # Convert to citations
    manager = CitationManager()
    
    for result in vector_results:
        manager.add_citation(
            source_title=result["metadata"]["title"],
            quote=result["text"],
            page=str(result["metadata"]["page"])
        )
    
    # Generate response with citations
    response = "Recent ML improvements show significant gains in accuracy[1] "
    response += "and training efficiency[2]."
    
    response += "\n\n" + manager.format_references()
    
    print(response)


def openai_assistants_example():
    """
    Conceptual example for OpenAI Assistants API with file search.
    """
    
    print("\n" + "="*70)
    print("OPENAI ASSISTANTS API INTEGRATION (Conceptual)")
    print("="*70 + "\n")
    
    # Simulated OpenAI Assistants response with citations
    # Real API returns annotations with file citations
    
    class MockAnnotation:
        def __init__(self, text, file_citation):
            self.text = text
            self.file_citation = file_citation
    
    class MockFileCitation:
        def __init__(self, file_id, quote):
            self.file_id = file_id
            self.quote = quote
    
    # File metadata (from file upload)
    file_metadata = {
        "file_001": "Product Requirements Document",
        "file_002": "Technical Specifications"
    }
    
    annotations = [
        MockAnnotation(
            "The feature requires OAuth 2.0 authentication",
            MockFileCitation("file_001", "Authentication must use OAuth 2.0 standard")
        ),
        MockAnnotation(
            "Response time must be under 100ms",
            MockFileCitation("file_002", "API response time SLA: maximum 100ms")
        )
    ]
    
    # Convert to NotebookLM format
    manager = CitationManager()
    
    for annotation in annotations:
        file_name = file_metadata.get(
            annotation.file_citation.file_id, 
            "Unknown Document"
        )
        manager.add_citation(
            source_title=file_name,
            quote=annotation.file_citation.quote
        )
    
    response = "The feature requires OAuth 2.0 authentication[1] "
    response += "with response times under 100ms[2]."
    
    response += "\n\n" + manager.format_references()
    
    print(response)
    print("\nIntegration note:")
    print("""
OpenAI Assistants API already provides file citations, but you can convert
them to NotebookLM format for consistent citation style across your application.
    """)


if __name__ == "__main__":
    langchain_integration_example()
    llamaindex_integration_example()
    custom_vector_db_example()
    openai_assistants_example()
    
    print("\n" + "="*70)
    print("Note: These are conceptual examples.")
    print("Install the respective frameworks to use them in production.")
    print("="*70)
