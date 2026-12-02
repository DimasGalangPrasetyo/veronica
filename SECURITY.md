# Security Policy

## Project Status

VERONICA is in early development and is not yet intended for production-critical use.

## Reporting a Vulnerability

Do not disclose suspected vulnerabilities in public issues, discussions, or pull requests.

If GitHub private vulnerability reporting is enabled, use it to report the issue privately.

Include, where possible:

- Vulnerability description.
- Affected component or version.
- Reproduction steps.
- Potential impact.
- Relevant proof-of-concept material.

Never include private keys, credentials, access tokens, or sensitive user data in a report.

## Security Design Principles

VERONICA intends to follow these principles:

- Discovered files must never be executed automatically.
- Filesystem operations must account for path traversal and symbolic links.
- Imported manifests must be validated before application.
- Conflicting local information must not be silently overwritten.
- Private signing keys must never be embedded in manifests.
- Cryptographic signatures prove integrity and key linkage, not factual truth.
- Third-party plugins must not be assumed to be securely sandboxed.
- Sensitive information should be excluded or redacted from logs.

## Supported Versions

No production-supported release has been declared yet.
