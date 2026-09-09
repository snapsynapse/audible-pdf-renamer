# INTENT

Scope: Audible PDF Renamer only. This consolidates the existing README and CONTRIBUTING maintenance policy; it does not open a new feature roadmap.

## What this product is

A local Python utility that derives titles from Audible companion PDFs and renames files using metadata, extracted text and optional OCR. It is distributed as source and Python package metadata with a console entrypoint.

## Why it exists

Audible companion PDFs often have opaque filenames. The utility makes a local collection easier to identify without manually renaming each file.

## Design invariants

1. Preserve the documented feature-complete, maintenance-only posture.
2. Treat PDF content as untrusted local input and preserve the implemented resource limits, filename sanitation and terminal-output escaping.
3. Keep dry-run inspection available before renaming a new collection; do not claim extraction is always correct.
4. Keep private PDFs, book titles and local paths out of public reports unless the owner deliberately provides sanitized material.

## Scope boundaries

Maintenance covers security, supported-runtime compatibility and demonstrated correctness fixes. New features, UI work, configuration systems and broad extraction-heuristic changes are not planned. No hosted service is defined by this repository's current documented product scope. Tracked raw guide/discovery files do not establish a deployed website.

## Conformance philosophy

N/A as an open-spec requirement. Native tests establish the behaviors they exercise; GuideCheck form evidence is not a safety guarantee. The existing guide declares profile 0.4.0 and guide revision 1.0.2; this intent does not upgrade that profile or assert an achieved level.

## Admission criteria for changes

Follow CONTRIBUTING.md: changes must address a demonstrated maintenance need, remain focused and include relevant validation. Documentation may clarify existing behavior. This record introduces no new product commitments.

## Relationships to other PAICE standards

The repository publishes an assistant guide for bounded local development and release review. The optional [standards declaration](repo-standards.yaml) records applicability and verification expectations; it is not a conformance result or execution authority. INTENT remains authoritative for purpose, boundaries and exceptions. Other adoption decisions remain unassessed where evidence is absent.

## Exceptions to Repo Standards

No new exception is granted by this tranche. Hosted rules require evidence of a hosted surface; existing omissions and unresolved applicability must be assessed rather than silently waived.

## Changelog

- 2026-09-08: Consolidated existing maintenance and privacy boundaries from README.md and CONTRIBUTING.md; added an optional standards declaration without changing runtime, guide or package versions.
