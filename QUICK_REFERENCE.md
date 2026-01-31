# Quick Reference Guide

Fast lookup for common citation tasks.

## Installation

```bash
# Clone repository
git clone https://github.com/yourusername/notebooklm-citations.git

# Or download .skill file for Claude.ai
# Settings → Skills → Upload notebooklm-citations.skill
```

## Basic Usage

```python
from citation_formatter import CitationManager

# Create manager
manager = CitationManager()

# Add citation
cite_num = manager.add_citation(
    source_title="Document Name",
    quote="Exact quote from source",
    page="5"  # Optional
)

# Use in text
text = f"Your claim here[{cite_num}]."

# Get references
refs = manager.format_references()
```

## Citation Formats

| Pattern | Code | Result |
|---------|------|--------|
| Single | `text[1]` | text[1] |
| Two | `text[1,2]` | text[1,2] |
| Multiple | `text[1][2][3]` | text[1][2][3] |
| Sequential | `text[1-5]` | text[1-5] |

## Reference Format

```
[1] **Source Title** - "Direct quote from source" (Page 5)
[2] **Web Article** - "Quote without page number"
```

## Common Patterns

### Single Source, Multiple Claims

```python
manager = CitationManager()
cite = manager.add_citation("Report", "Full context quote", "3")

# Same citation reused
text = f"First claim[{cite}], second claim[{cite}]."
```

### Multiple Sources, One Claim

```python
cite1 = manager.add_citation("Study A", "Quote A")
cite2 = manager.add_citation("Study B", "Quote B")

text = f"Claim supported by multiple sources[{cite1}][{cite2}]."
```

### Conflicting Sources

```python
cite1 = manager.add_citation("Source A", "Says X")
cite2 = manager.add_citation("Source B", "Says Y")

text = f"Estimates range from X[{cite1}] to Y[{cite2}]."
```

## RAG Integration

```python
from citation_formatter import process_rag_results

# Your RAG results
rag_results = [
    {
        "source": "Doc Title",
        "content": "Retrieved text...",
        "page": "10"
    }
]

# Auto-convert to citations
manager = process_rag_results(rag_results)

# Now use manager.citations
```

## Helper Functions

### Extract Quote
```python
from citation_formatter import extract_quote

long_text = "Very long document text..."
short_quote = extract_quote(long_text, max_length=200)
```

### Format with Citations
```python
from citation_formatter import format_with_citations

text = "Your claim"
cited = format_with_citations(text, [1, 2, 3])
# Result: "Your claim[1][2][3]"
```

### Check Sequential
```python
from citation_formatter import is_sequential

is_sequential([1, 2, 3, 4])  # True
is_sequential([1, 3, 5])      # False
```

## Best Practices Checklist

- [ ] Every factual claim has a citation
- [ ] Quotes are verbatim from source
- [ ] Citations are at claim-level, not paragraph-level
- [ ] Page numbers included when available (>10 page docs)
- [ ] Reference list formatted correctly
- [ ] No over-citing of common knowledge

## File Structure

```
notebooklm-citations/
├── SKILL.md              # Main documentation
├── scripts/
│   └── citation_formatter.py
├── references/
│   └── citation_patterns.md
├── examples/
│   ├── basic_usage.py
│   ├── rag_integration.py
│   └── advanced_patterns.py
└── tests/
    └── test_citation_formatter.py
```

## Troubleshooting

### Citations not appearing

```python
# Make sure you're using the citation number
cite = manager.add_citation(...)
text = f"Claim[{cite}]"  # ✅ Correct

text = "Claim[1]"  # ❌ Hardcoded
```

### Duplicate citations

```python
# Exact same source+quote reuses number (intended)
cite1 = manager.add_citation("Doc", "Quote")
cite2 = manager.add_citation("Doc", "Quote")
# cite1 == cite2 → True

# Different quote gets new number
cite3 = manager.add_citation("Doc", "Different quote")
# cite3 != cite1
```

### Quote too long

```python
# Use extract_quote for auto-truncation
from citation_formatter import extract_quote

quote = extract_quote(long_text, max_length=150)
manager.add_citation("Source", quote)
```

## API Quick Reference

### CitationManager

| Method | Purpose |
|--------|---------|
| `add_citation(title, quote, page)` | Add new citation |
| `format_references()` | Get reference list |
| `citations` | List of all citations |

### Functions

| Function | Purpose |
|----------|---------|
| `process_rag_results(results)` | Convert RAG to citations |
| `format_with_citations(text, nums)` | Add inline citations |
| `extract_quote(text, max_len)` | Extract quote from text |
| `is_sequential(numbers)` | Check if numbers sequential |

## Examples

See `examples/` directory for full examples:
- `basic_usage.py` - Simple examples
- `rag_integration.py` - RAG system integration  
- `advanced_patterns.py` - Complex scenarios
- `framework_integrations.py` - LangChain, LlamaIndex

## Support

- 📖 [Full Documentation](README.md)
- 🐛 [Report Issues](../../issues)
- 💡 [Request Features](../../issues/new)
- 🤝 [Contributing Guide](CONTRIBUTING.md)

---

**Version 1.0** | [Full Documentation →](README.md)
