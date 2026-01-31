# NotebookLM-Style Citations Skill

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)

Transform your RAG (Retrieval-Augmented Generation) bot responses into transparent, verifiable outputs with NotebookLM-style citations.

## 🎯 What This Does

This Claude skill teaches AI assistants to format responses with:
- **Inline citations** [1][2][3] that link claims to sources
- **Reference lists** with document titles, verbatim quotes, and page numbers  
- **Transparent attribution** that makes every claim verifiable

Perfect for building trustworthy RAG systems, research assistants, and any AI application where source transparency matters.

## 📊 Quick Example

**Before:**
```
Cloud adoption is accelerating and security is a top concern for enterprises.
```

**After:**
```
Cloud adoption is accelerating[1][2], with security as a top priority[3].

## References

[1] **Cloud Trends 2024** - "Cloud adoption rates increased 34% year-over-year, 
representing the fastest growth in the sector's history."

[2] **Enterprise IT Survey** - "87% of surveyed enterprises plan to increase 
cloud spending in the next fiscal year."

[3] **Security in Cloud Migration** - "Security remains the top concern, with 
92% of CTOs citing it as a primary consideration in cloud strategy."
```

## 🚀 Installation

### For Claude.ai Users

1. Download the [latest release](../../releases) (.skill file)
2. In Claude.ai: Settings → Skills → Upload Skill
3. Select the downloaded .skill file
4. Start using NotebookLM-style citations!

### For Developers

```bash
# Clone the repository
git clone https://github.com/yourusername/notebooklm-citations.git
cd notebooklm-citations

# Use the Python utilities
python scripts/citation_formatter.py
```

## 💡 Usage

### With Claude

Once installed, Claude will automatically apply NotebookLM-style formatting when you:

```
"Add NotebookLM-style citations to this RAG response"
"Help me format these retrieval results with citations"
"Generate a response with verifiable sources"
```

### Programmatic Usage

```python
from citation_formatter import CitationManager, process_rag_results

# Your RAG results
rag_results = [
    {
        "source": "Research Paper 2024",
        "content": "The study found a 13% productivity increase...",
        "page": "12"
    }
]

# Process into citations
manager = process_rag_results(rag_results)

# Add citation to text
cite_num = manager.add_citation(
    source_title="Research Paper 2024",
    quote="The study found a 13% productivity increase",
    page="12"
)

response = f"Productivity increased significantly[{cite_num}]."
print(response)
print(manager.format_references())
```

**Output:**
```
Productivity increased significantly[1].

## References

[1] **Research Paper 2024** - "The study found a 13% productivity increase" (Page 12)
```

## 📁 Repository Structure

```
notebooklm-citations/
├── SKILL.md                           # Main skill documentation
├── scripts/
│   └── citation_formatter.py         # Python utilities
├── references/
│   └── citation_patterns.md          # Comprehensive examples
├── examples/
│   ├── basic_usage.py                # Simple example
│   ├── rag_integration.py            # RAG system integration
│   └── advanced_patterns.py          # Complex scenarios
├── tests/
│   └── test_citation_formatter.py    # Unit tests
├── README.md                          # This file
├── LICENSE                            # MIT License
└── requirements.txt                   # Python dependencies
```

## ✨ Key Features

### Claim-Level Precision
Citations appear immediately after each claim:
```
Sales increased 20%[1], while costs decreased 15%[2].
```

### Verbatim Source Quotes
References include exact quotes for verification:
```
[1] **Q3 Report** - "Revenue grew by 23% quarter-over-quarter."
```

### Multiple Citation Formats
- Single: `[1]`
- Multiple: `[1,2]` or `[1][2]`  
- Sequential: `[1-3]`

### Zero Dependencies
Pure Python standard library - no external packages required.

## 🎓 Use Cases

- **RAG Chatbots** - Add transparent citations to AI responses
- **Research Tools** - Build academic assistants with proper attribution
- **Document Analysis** - Generate reports referencing source material
- **Compliance Systems** - Create auditable AI outputs
- **Knowledge Management** - Build verifiable information retrieval systems

## 🛠️ Development

### Running Tests

```bash
python -m pytest tests/
```

### Building the Skill Package

```bash
# Requires skill-creator tools
python package_skill.py . output/
```

### Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📖 Documentation

- [SKILL.md](SKILL.md) - Complete skill documentation
- [Citation Patterns](references/citation_patterns.md) - Comprehensive examples
- [API Reference](scripts/citation_formatter.py) - Python utilities documentation

## 🔗 Best Practices

1. **Every factual claim gets a citation** - Don't leave assertions unsupported
2. **Use verbatim quotes** - References must include exact source text
3. **Cite at claim-level** - Not at paragraph-level
4. **Include page numbers** - When available for documents >10 pages
5. **Balance transparency and readability** - Don't over-cite common knowledge

## 📝 Citation Format Reference

### Inline Citations
```
Single source:     text[1]
Two sources:       text[1,2]  
Multiple sources:  text[1][2][3]
Sequential:        text[1-3]
```

### Reference List
```
[NUMBER] **Source Title** - "Direct quote from source" (Page X)
```

## 🤝 Acknowledgments

- Built with Anthropic's [skill-creator](https://docs.anthropic.com/claude/docs/skills) framework
- Inspired by Google's [NotebookLM](https://notebooklm.google.com/) citation format
- Designed for RAG systems and transparent AI responses

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🐛 Issues & Support

Found a bug or have a suggestion? Please [open an issue](../../issues)!

## 🌟 Star History

If you find this useful, please star the repository!

---

**Made with ❤️ for transparent AI** | Built on Claude Skills Framework
