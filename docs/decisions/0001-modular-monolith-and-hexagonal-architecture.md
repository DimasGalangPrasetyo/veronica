# ADR 0001: Modular Monolith and Hexagonal Architecture

- Status: Accepted
- Date: 2026-12-02

## Context

VERONICA requires multiple cooperating capabilities, including discovery,
identity management, lineage, provenance, reconciliation, and plugins.

These capabilities must remain independently understandable without
introducing the operational complexity of distributed services.

## Decision

Use a modular monolith with hexagonal architecture principles.

The application will be deployed as one application initially.
Internal modules will have explicit responsibilities and dependency
boundaries.

## Consequences

Positive:
- Lower operational complexity.
- Easier local-first deployment.
- Clear separation of business rules and infrastructure.
- Future extraction of modules remains possible.

Trade-offs:
- Module boundaries must be enforced through code review and tests.
- A monolith can become tightly coupled if boundaries are ignored.
