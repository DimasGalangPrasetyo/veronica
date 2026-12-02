# ADR 0003: Separate Content Identity from Logical Asset Identity

- Status: Accepted
- Date: 2026-12-02

## Context

Different files can contain identical bytes while representing
different conceptual objects.

Conversely, different file representations can represent the same
logical asset.

A cryptographic digest alone cannot resolve these distinctions.

## Decision

Represent logical assets, concrete representations, and content blobs
as separate domain concepts.

A content digest establishes byte-level equality under the selected
algorithm. It must not be treated as proof of logical asset identity.

Logical identity relationships require explicit declaration or
supporting provenance evidence.

Similarity-based matching may produce candidates but must not
automatically merge logical assets.

## Consequences

Positive:
- Avoids conflating byte equality with conceptual identity.
- Supports multiple representations of a logical asset.
- Preserves uncertainty and evidence.

Trade-offs:
- Identity resolution requires more domain concepts and validation.
- Some relationships will remain unresolved until evidence is available.
