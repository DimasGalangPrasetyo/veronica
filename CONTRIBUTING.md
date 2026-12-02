# Contributing to VERONICA

Thank you for your interest in contributing to VERONICA.

VERONICA is an early-stage project. Contributions should prioritize correctness, architectural consistency, maintainability, and clear documentation.

## Before Contributing

1. Read the project README.
2. Review the architecture documentation in docs/architecture/.
3. Check existing issues and discussions.
4. Discuss substantial architectural changes before implementation.

## Development Requirements

- Python 3.13+
- uv
- Git

## Installation

Run the following command to install project dependencies:

    uv sync --all-groups

## Development Checks

Run these commands before submitting changes:

    uv run pytest -v
    uv run ruff check .
    uv run pyright
    uv build

## Coding Standards

- Follow the existing modular architecture.
- Use type annotations.
- Keep domain logic independent of infrastructure.
- Avoid unnecessary dependencies.
- Add tests for new behavior and regression fixes.
- Never commit credentials, private keys, tokens, or personal data.

## Architectural Boundaries

- Domain must not depend on infrastructure or adapters.
- Application may depend on domain and ports.
- Adapters implement defined ports.
- Infrastructure provides technical implementations.
- CLI must delegate business behavior to application use cases.

## Pull Requests

Every pull request should describe the problem, proposed solution, relevant tests, and architectural implications.

Keep pull requests focused and update documentation when necessary.
