# Contributing to NotebookLM Citations

Thank you for your interest in contributing! This document provides guidelines for contributing to the project.

## Getting Started

1. **Fork the repository**
   ```bash
   git clone https://github.com/yourusername/notebooklm-citations.git
   cd notebooklm-citations
   ```

2. **Create a branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make your changes**
   - Follow the code style guidelines below
   - Add tests for new functionality
   - Update documentation as needed

4. **Test your changes**
   ```bash
   python -m pytest tests/
   python examples/basic_usage.py
   ```

5. **Submit a pull request**
   - Provide a clear description of your changes
   - Reference any related issues
   - Ensure all tests pass

## Code Style

### Python
- Follow [PEP 8](https://pep8.org/) style guide
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Keep functions focused and under 50 lines when possible

```python
def example_function(param1: str, param2: int) -> bool:
    """
    Brief description of what the function does.
    
    Args:
        param1: Description of param1
        param2: Description of param2
    
    Returns:
        Description of return value
    """
    # Implementation
    pass
```

### Documentation
- Use clear, concise language
- Include code examples where helpful
- Keep line length under 80 characters for readability
- Use Markdown formatting consistently

## Testing

### Writing Tests
- Place tests in the `tests/` directory
- Name test files `test_*.py`
- Use descriptive test names: `test_citation_format_with_page()`
- Test both success and failure cases
- Aim for >80% code coverage

### Running Tests
```bash
# Run all tests
python -m pytest tests/

# Run specific test file
python tests/test_citation_formatter.py

# Run with verbose output
python -m pytest tests/ -v
```

## Documentation

### Updating SKILL.md
- Keep it concise (under 500 lines)
- Use imperative mood ("Add citation", not "Adding citation")
- Include practical examples
- Reference bundled resources when relevant

### Adding Examples
- Create examples in `examples/` directory
- Include docstrings explaining what the example demonstrates
- Make examples runnable standalone
- Add comments for clarity

### Reference Documentation
- Place detailed docs in `references/` directory
- Use for comprehensive guides and edge cases
- Link from SKILL.md when appropriate

## Commit Messages

Use clear, descriptive commit messages:

```
Good:
- "Add support for citation ranges [1-5]"
- "Fix duplicate citation detection bug"
- "Update documentation for RAG integration"

Avoid:
- "Fix bug"
- "Update code"
- "WIP"
```

## Pull Request Process

1. **Before submitting:**
   - Ensure all tests pass
   - Update documentation
   - Add examples if adding new features
   - Update CHANGELOG.md

2. **PR description should include:**
   - What changes were made and why
   - How to test the changes
   - Any breaking changes
   - Screenshots (if UI changes)

3. **Review process:**
   - Maintainers will review within 1 week
   - Address review feedback
   - Once approved, maintainers will merge

## Feature Requests and Bug Reports

### Reporting Bugs
Include:
- Description of the bug
- Steps to reproduce
- Expected behavior
- Actual behavior
- Python version and OS
- Code snippet if applicable

### Requesting Features
Include:
- Use case for the feature
- Example of how it would work
- Any alternative solutions considered

## Development Setup

### Optional Tools
```bash
# Code formatting
pip install black

# Linting
pip install flake8

# Testing
pip install pytest
```

### Running Formatters
```bash
# Format code
black scripts/ examples/ tests/

# Check code
flake8 scripts/ examples/ tests/
```

## Areas for Contribution

### High Priority
- Additional citation format support
- Performance optimizations
- More comprehensive tests
- Documentation improvements

### Medium Priority
- Integration examples (LangChain, LlamaIndex, etc.)
- CLI tool for citation formatting
- GitHub Actions for CI/CD

### Good First Issues
- Adding more examples
- Improving docstrings
- Fixing typos in documentation
- Adding edge case tests

## Code of Conduct

### Our Standards
- Be respectful and inclusive
- Welcome newcomers
- Accept constructive criticism
- Focus on what's best for the community

### Not Acceptable
- Harassment or discrimination
- Trolling or insulting comments
- Publishing others' private information
- Other unprofessional conduct

## Questions?

- Open an issue for general questions
- Tag maintainers for urgent matters
- Check existing issues and documentation first

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing to NotebookLM Citations! 🎉
