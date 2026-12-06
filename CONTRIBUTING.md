# Contributing to AltStreamSDK

Thank you for your interest in contributing to AltStreamSDK! Contributions, bug reports, documentation improvements, and feature suggestions are welcome.

## Development Requirements

- Python 3.11 or newer
- [uv](https://docs.astral.sh/uv/)
- Node.js 24 or newer (for documentation development)
- Git

## Development Setup

Fork the repository, then clone your fork:

```bash
git clone https://github.com/<your-username>/altstreamsdk.git
cd altstreamsdk
```

Install Python dependencies:

```bash
uv sync --all-groups
```

Install documentation dependencies:

```bash
npm ci
```

## Development Guidelines

- Follow the existing project structure and coding conventions.
- Use asynchronous programming for network operations.
- Include type annotations for all functions and methods.
- Use Google-style docstrings for public classes, functions, and methods.
- Use Pydantic models for structured API data.
- Keep internal implementation details within the `_internal` package where appropriate.
- Include tests for new functionality and bug fixes.
- Update documentation when modifying public interfaces.
- Never commit credentials, API tokens, or other sensitive information.

## Code Quality

Run the following checks before submitting a pull request.

### Linting

```bash
uv run ruff check .
```

### Formatting

```bash
uv run ruff format .
```

### Type Checking

```bash
uv run mypy src
```

### Testing

```bash
uv run pytest
```

To generate a coverage report:

```bash
uv run pytest --cov=altstreamsdk --cov-report=term-missing
```

Tests should not require live AltStream credentials or depend on the availability of the AltStream API. Use mocked HTTP responses where appropriate.

## Documentation

Documentation is built using MkDocs Material, mkdocstrings, and Sass.

Start the local documentation development server:

```bash
npm run docs:serve
```

Build and validate the documentation:

```bash
npm run docs:build
```

Make stylesheet changes within `docs/styles/` rather than directly editing the generated CSS.

## Submitting Changes

1. Fork the repository.
2. Create a descriptive branch for your changes.
3. Implement and test your changes.
4. Update relevant documentation.
5. Add a changelog entry when appropriate.
6. Ensure all quality checks pass.
7. Submit a pull request targeting the `main` branch.

Pull requests should clearly describe the changes and reference relevant issues where applicable.

## Reporting Issues

Use [GitHub Issues](https://github.com/AltStreamSDK/altstreamsdk/issues) to report bugs, request features, or suggest improvements.

When reporting a bug, include relevant information such as:

- AltStreamSDK version
- Python version
- Operating system
- Steps to reproduce
- Expected and actual behavior
- Relevant error messages or tracebacks

Do not include credentials or sensitive information in public issues.

## License

By contributing to AltStreamSDK, you agree that your contributions will be licensed under the project's [MIT License](LICENSE).