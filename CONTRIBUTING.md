# Contributing to HealthBuddy

Thank you for your interest in contributing to HealthBuddy! This document provides guidelines and instructions for contributing.

## Code of Conduct

- Be respectful and inclusive
- Welcome diverse perspectives
- Focus on constructive feedback
- Support fellow contributors

## Getting Started

1. **Fork the repository** on GitHub
2. **Clone your fork** locally:
   ```bash
   git clone https://github.com/YOUR-USERNAME/HealthBuddy.git
   cd HealthBuddy
   ```
3. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Making Changes

1. **Create a feature branch**:
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes** and test them:
   ```bash
   pytest tests/
   ```

3. **Follow code style**:
   - Follow PEP 8 guidelines
   - Use meaningful variable/function names
   - Add docstrings to functions
   - Comment complex logic

4. **Commit with clear messages**:
   ```bash
   git commit -m "Add: feature description"
   git commit -m "Fix: bug description"
   git commit -m "Docs: documentation update"
   ```

## Submitting Changes

1. **Push to your fork**:
   ```bash
   git push origin feature/your-feature-name
   ```

2. **Create a Pull Request**:
   - Go to the original repository
   - Click "New Pull Request"
   - Compare your fork with the main branch
   - Provide a clear description of changes

3. **PR Description should include**:
   - What does this PR do?
   - Why is this change needed?
   - How was this tested?
   - Any breaking changes?

## Types of Contributions

### 🐛 Bug Reports
- Use GitHub Issues
- Include: description, steps to reproduce, expected behavior, actual behavior
- Provide Python version and OS information

### ✨ Feature Requests
- Use GitHub Issues with "enhancement" label
- Describe the feature and use case
- Explain expected benefits

### 📚 Documentation
- Improve README, guides, or code comments
- Fix typos or unclear explanations
- Add examples and use cases

### 🧪 Tests
- Improve test coverage
- Add tests for new features
- Fix flaky tests

### 🎨 UI/UX Improvements
- Enhance web interface
- Improve user experience
- Better visualizations

## Testing

Before submitting a PR:

```bash
# Run all tests
pytest tests/ -v

# Check coverage
pytest --cov=app tests/

# Run specific test file
pytest tests/test_api.py -v
```

## Code Review Process

1. At least one maintainer review required
2. All tests must pass
3. No merge conflicts
4. Code follows project standards

## Questions?

- Check existing issues and discussions
- Open a GitHub Discussion
- Comment on relevant issues

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

Thank you for making HealthBuddy better! 🙏
