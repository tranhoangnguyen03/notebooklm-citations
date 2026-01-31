---
name: notebooklm-citations
description: "Format RAG (Retrieval-Augmented Generation) responses with NotebookLM-style inline citations and reference lists. Use when building RAG systems, chatbots, or any application where you need to: (1) Add verifiable citations to AI-generated content, (2) Link claims to source documents, (3) Format retrieved context as readable references, (4) Create transparent, auditable AI responses. Trigger on requests mentioning 'citations', 'references', 'sources', 'RAG', 'NotebookLM-style', or when building systems that need source attribution."
---

# NotebookLM-Style Citations

Format RAG responses with inline citations and comprehensive reference lists in NotebookLM's transparent, verifiable style.

## Quick Start

**Basic workflow:**

1. Retrieve relevant documents/chunks from your RAG system
2. Generate response text with inline citation markers [1], [2], etc.
3. Format reference list with document titles, quotes, and page numbers
4. Present combined output to user

**Example output:**

```
The study found that remote work increased productivity by 13%[1], though 
employee satisfaction varied by role[2].

## References

[1] **Remote Work Study 2024** - "We observed a 13% increase in productivity 
among remote workers compared to their in-office counterparts." (Page 12)

[2] **Employee Satisfaction Report** - "Satisfaction scores varied significantly 
by role, with management averaging 8.2/10." (Page 7)
```

## Core Principles

### 1. Claim-Level Citations
Add citations immediately after each distinct claim, not at paragraph end:

✅ **Good:** "Sales increased 20%[1], while costs decreased 15%[2]."  
❌ **Bad:** "Sales increased 20%, while costs decreased 15%[1][2]."

### 2. Verbatim Quotes in References
Reference list must include exact quotes from source documents:

✅ **Good:** [1] **Q3 Report** - "Revenue grew by 23% quarter-over-quarter."  
❌ **Bad:** [1] **Q3 Report** - Revenue increased significantly.

### 3. Transparent Attribution
Each citation must be verifiable. Include enough quote context that readers can validate the claim.

### 4. Sequential Numbering
Number citations sequentially [1], [2], [3], etc. Reuse numbers only for the exact same source+quote combination.

## Citation Formats

### Inline Citations

**Single source:**
```
The temperature reached 95°F[1].
```

**Multiple sources (2):**
```
The market grew substantially[1,2].
```

**Multiple sources (3+):**
```
Studies confirm this effect[1][2][3].
```

**Sequential sources:**
```
Research supports this finding[1-3].
```

### Reference List Format

```
[NUMBER] **Source Title** - "Direct quote from source" (Page X)
```

**Components:**
- `[NUMBER]` - Citation number in square brackets
- `**Source Title**` - Bold document/source name
- `"Direct quote"` - Verbatim excerpt in quotes
- `(Page X)` - Optional page/section reference

## Workflow

### Step 1: Extract Source Information

From each retrieved RAG chunk, identify:
- **source_title**: Document name or identifier
- **content**: Retrieved text
- **page**: Page number (if available)
- **chunk_id**: Unique identifier for the chunk

### Step 2: Generate Response with Citation Placeholders

As you compose the response, mark where citations belong:

```python
# While generating response, track which source supports each claim
response = "The study found productivity increased by 13%{CITE:1}"
```

### Step 3: Format Citations

Use the citation formatter script to create properly formatted output:

```bash
python scripts/citation_formatter.py --input rag_results.json --output response.md
```

Or format manually following the patterns in `references/citation_patterns.md`.

### Step 4: Assemble Final Output

Combine:
1. Response text with inline citations [1][2][3]
2. Reference list at the end

## Common Patterns

### Pattern 1: Single Document, Multiple Claims

```
Document analysis revealed three key findings: revenue increased 15%[1], 
customer satisfaction improved[1], and churn decreased[1].

## References

[1] **Q4 Business Review** - "Q4 results showed revenue growth of 15%, 
customer satisfaction scores rose from 7.8 to 8.4, and customer churn 
rate fell from 5% to 3%." (Page 3)
```

### Pattern 2: Synthesizing Multiple Sources

```
Cloud adoption is accelerating[1][2], with security as a top priority[3].

## References

[1] **Cloud Trends 2024** - "Cloud adoption rates increased 34% year-over-year."
[2] **Enterprise Survey** - "87% of enterprises plan to increase cloud spending."
[3] **Security Report** - "92% of CTOs cite security as primary consideration."
```

### Pattern 3: Conflicting Sources

When sources disagree, cite both and acknowledge discrepancy:

```
Market size estimates vary, with projections ranging from $500B[1] to $750B[2].

## References

[1] **Analyst Firm A** - "We project the market will reach $500 billion by 2025."
[2] **Analyst Firm B** - "Our models indicate $750 billion by 2025."
```

## Best Practices

### Quote Selection
- Extract complete sentences when possible
- Include enough context to validate the claim
- Limit quotes to 200 characters for readability
- Use "..." for truncated quotes

### Page Numbers
- Include when available and document is >10 pages
- Use format: (Page 5) or (Section 3.2)
- Omit for short documents, web articles, emails

### Citation Density
- Every factual claim needs a citation
- Avoid over-citing obvious/general knowledge
- Balance transparency with readability

### Handling Edge Cases

**No page number available:**
```
[1] **Company Blog Post** - "Our new feature launched last week."
```

**Multiple pages:**
```
[1] **Research Paper** - "The methodology section describes..." (Pages 8-12)
```

**Web source:**
```
[1] **TechCrunch Article** - "The startup announced Series B funding."
```

## Programmatic Usage

The `citation_formatter.py` script provides a Python API:

```python
from citation_formatter import CitationManager, process_rag_results

# Your RAG results
rag_results = [
    {
        "source": "Q3 Report",
        "content": "Revenue grew 23% quarter-over-quarter...",
        "page": "5"
    }
]

# Process into citations
manager = process_rag_results(rag_results)

# Add citation to text
cite_num = manager.add_citation("Q3 Report", "Revenue grew 23%...", "5")
cited_text = f"Revenue increased significantly[{cite_num}]."

# Get formatted references
references = manager.format_references()
```

See `scripts/citation_formatter.py` for complete API documentation.

## Additional Resources

- `references/citation_patterns.md` - Comprehensive examples and edge cases
- `scripts/citation_formatter.py` - Python utilities for citation formatting
