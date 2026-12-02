# VERONICA Architecture Overview

## 1. Purpose
VERONICA is designed as local-first infrastructure for representing digital asset identity, relationships, lineage, and provenance. Its architecture must support reliable identity management while remaining extensible across operating systems, storage systems, and future integrations.

## 2. Architectural Style
The project uses a modular monolith architecture with hexagonal architecture principles. A modular monolith keeps the initial system deployable as one application while maintaining explicit boundaries between functional modules. Hexagonal architecture separates business rules from external technologies through ports and adapters.

## 3. Architectural Layers
- **Presentation:** Responsible for user-facing entry points such as the CLI (`veronica`). It delegates operations to the application layer and must not contain core domain business rules.
- **Application:** Coordinates use cases, workflows, and ports to orchestrate domain operations without coupling to specific UI or storage implementations.
- **Domain:** Contains core concepts, invariants, and rules around digital asset identity, relationships, lineage, and provenance. Domain logic must not depend on CLI frameworks, database implementations, or filesystem adapters.
- **Adapters & Infrastructure:** Implement interfaces (ports) defined by the application and domain layers, handling concrete concerns such as filesystem access, persistence, serialization, and external integrations.
