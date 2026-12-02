# ADR 0002: Local-First Storage with SQLite

- Status: Accepted
- Date: 2026-12-02

## Context

VERONICA is intended to preserve digital asset identity and provenance
under user control.

The initial application must be usable without requiring a remote service
or external database server.

## Decision

Use SQLite as the initial persistence engine.

Use SQLAlchemy for database interaction and Alembic for schema migrations.

Represent graph nodes and relationships through relational tables.

## Consequences

Positive:
- Simple local deployment.
- Transactional persistence.
- No mandatory database server.
- Portable database file.

Trade-offs:
- Concurrent write throughput is limited compared with server databases.
- Graph traversal performance must be measured as data volume grows.
- Database migration discipline is required.
