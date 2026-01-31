# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-01-31

### Added
- Initial release of NotebookLM-style citations skill
- Core `CitationManager` class for managing citations
- `process_rag_results()` function for converting RAG output to citations
- `format_with_citations()` for adding inline citation markers
- `extract_quote()` for intelligent quote extraction from long text
- `is_sequential()` utility for detecting sequential citation numbers
- Comprehensive SKILL.md documentation with:
  - Quick start guide
  - Citation formatting principles
  - Workflow instructions
  - Common patterns and best practices
- Reference documentation in `references/citation_patterns.md` with:
  - Multi-source citation examples
  - Conflicting source handling
  - Page-level vs document-level citations
  - Statistical claims and research summaries
- Python utilities in `scripts/citation_formatter.py`:
  - Zero external dependencies (pure Python stdlib)
  - Full API for programmatic usage
  - Working code examples
- Example files demonstrating usage:
  - `examples/basic_usage.py` - Simple citation examples
  - `examples/rag_integration.py` - RAG system integration
  - `examples/advanced_patterns.py` - Complex scenarios
- Unit tests in `tests/test_citation_formatter.py`:
  - 25+ test cases
  - Integration tests
  - Edge case coverage
- Complete documentation:
  - README.md with installation and usage
  - CONTRIBUTING.md with contribution guidelines
  - LICENSE (MIT)
  - CHANGELOG.md (this file)

### Citation Formats Supported
- Single citation: `[1]`
- Multiple citations: `[1,2]` or `[1][2][3]`
- Sequential citations: `[1-3]`
- Citation reuse for identical source+quote combinations

### Reference List Features
- Bold source titles
- Verbatim quotes in quotation marks
- Optional page numbers
- Proper formatting: `[N] **Title** - "Quote" (Page X)`

## [Unreleased]

### Planned Features
- Integration examples for LangChain and LlamaIndex
- CLI tool for batch citation formatting
- Support for additional citation styles (APA, MLA, Chicago)
- Citation export formats (BibTeX, EndNote)
- Improved quote selection algorithms
- Performance optimizations for large document sets

### Under Consideration
- Citation validation tools
- Automatic source verification
- Citation merging for similar quotes
- Interactive citation editor
- Web UI for citation management

## Version History

- **1.0.0** (2026-01-31) - Initial release

---

For more details on each release, see the [GitHub releases page](../../releases).
