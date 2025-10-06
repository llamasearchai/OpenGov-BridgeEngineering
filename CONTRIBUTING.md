# Contributing to OpenGov-BridgeEngineering

Thank you for your interest in contributing to OpenGov-BridgeEngineering. This document provides guidelines for contributing to the project.

## Code of Conduct

This project is dedicated to providing a welcoming and professional environment for all contributors. We expect all participants to treat each other with respect and professionalism.

## Development Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/llamasearchai/OpenGov-BridgeEngineering.git
   cd OpenGov-BridgeEngineering
   ```

2. Create a virtual environment and install dependencies:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   pip install -e ".[dev]"
   ```

3. Install development tools:
   ```bash
   pip install pytest pytest-cov ruff mypy
   ```

## Testing

All code contributions must include appropriate tests. We maintain a minimum of 90% code coverage.

Run tests:
```bash
pytest -v
```

Run tests with coverage:
```bash
pytest --cov=open_gov_bridge --cov-report=term-missing
```

## Code Quality

We use the following tools to maintain code quality:

1. **Ruff** for linting and formatting:
   ```bash
   ruff check .
   ruff format .
   ```

2. **MyPy** for type checking:
   ```bash
   mypy src
   ```

## Contribution Process

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/your-feature-name`)
3. Make your changes
4. Add tests for new functionality
5. Ensure all tests pass and coverage is maintained
6. Run code quality checks (ruff, mypy)
7. Commit your changes with descriptive commit messages
8. Push to your fork
9. Create a Pull Request

## Commit Message Guidelines

- Use present tense ("Add feature" not "Added feature")
- Use imperative mood ("Move cursor to..." not "Moves cursor to...")
- Limit first line to 72 characters
- Reference issues and pull requests when relevant

Examples:
```
Add pier scour calculation for HEC-18 CSU method
Fix bearing capacity calculation for purely cohesive soils
Update documentation for California state requirements
```

## Engineering Standards

All engineering calculations must:
- Be based on established standards (AASHTO LRFD, HEC-18/20, etc.)
- Include proper documentation and references
- Be validated against known solutions
- Include appropriate safety warnings for screening-level use

## Documentation

- Update README.md for user-facing changes
- Add docstrings to all functions and classes
- Include type hints for all function parameters and return values
- Update relevant examples and usage documentation

## Questions?

If you have questions about contributing, please open an issue for discussion.

## License

By contributing to this project, you agree that your contributions will be licensed under the MIT License.
