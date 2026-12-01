# INTENT

Scope: Audible PDF Renamer only. Frozen, publicly available source and historical releases, with no ongoing maintenance or support commitment.

## What this product is

A local Python utility that derives titles from Audible companion PDFs and renames files using metadata, extracted text and optional OCR. It is distributed as source and Python package metadata with a console entrypoint.

## Why it exists

Audible companion PDFs often have opaque filenames. The utility makes a local collection easier to identify without manually renaming each file.

## Design invariants

1. Preserve the frozen, provided-as-is posture. No ongoing maintenance, security updates, compatibility updates, support, or review of contributions is promised.
2. Treat PDF content as untrusted local input and preserve the implemented resource limits, filename sanitation and terminal-output escaping.
3. Keep dry-run inspection available before renaming a new collection; do not claim extraction is always correct.
4. Keep private PDFs, book titles and local paths out of public reports unless the owner deliberately provides sanitized material.

## Scope boundaries

The final hardening tranche is version 1.0.3: demonstrated filesystem and packaging fixes, a security-reviewed dependency snapshot, synthetic usage examples, and stronger evals. This does not open a feature roadmap or ongoing maintenance program. Forks may adapt the MIT-licensed source. No hosted service is defined; tracked guide/discovery files do not establish a deployed website.

Source and existing releases are preserved. Do not withdraw packages, delete release artifacts, or process private PDFs as part of the freeze. The owner authorized merging PR #1, publishing GitHub release v1.0.3 with source/wheel/checksums, and then freezing the repository through GitHub archival. No PyPI publication, hosted deployment, or new monitoring program is included. Dated implementation and delivery evidence lives in `docs/freeze-review.md`; provider records establish actual merge, tag, release, asset, and archive state.

The owner unarchived the GitHub repository on November 30, 2026, for project-record documentation. On December 1, the owner supplied the published video and authorized finalizing the README and freezing the repository again. The README thumbnail opens the record at position 11 in the [for the record playlist](https://youtube.com/watch?v=WpFnzNTWvvc&list=PLD3ZryqTzRWY&index=11), verified against the public playlist and video metadata. This documentation follow-through does not change the final v1.0.3 runtime release or the frozen, provided-as-is policy. Sam published the video; this repository workflow did not upload it.

## Conformance philosophy

N/A as an open-spec requirement. Native tests establish the behaviors they exercise; GuideCheck form evidence is not a safety guarantee. The guide retains profile 0.4.0 and revision 1.0.3. No achieved conformance level is asserted.

## Admission criteria for changes

The authorized final tranche addresses demonstrated defects and self-service usability with relevant validation. Future changes in forks follow CONTRIBUTING.md. Upstream does not promise to accept, review, or implement requests.

## Relationships to other PAICE standards

The repository publishes an assistant guide for bounded local development and release review. The optional [standards declaration](repo-standards.yaml) records applicability and verification expectations; it is not a conformance result or execution authority. INTENT remains authoritative for purpose, boundaries and exceptions. Other adoption decisions remain unassessed where evidence is absent.

## Exceptions to Repo Standards

No new exception is granted by this tranche. Hosted rules require evidence of a hosted surface; existing omissions and unresolved applicability must be assessed rather than silently waived.

## Changelog

- 2026-12-01: Owner approved the finished record video, supplied its YouTube URL, and requested the README link through verified playlist position 11 and another repository freeze. Added the linked thumbnail and preserved the no-maintenance policy and v1.0.3 release.
- 2026-11-30: Owner reported unarchiving the repository, verified against GitHub, and requested README video placement after supplying the YouTube URL. This authorizes documentation follow-through without opening a maintenance program.
- 2026-11-30: Owner authorized PR #1 merge, final GitHub v1.0.3 release, and repository freeze. Preserve public source/releases and the no-maintenance policy; no registry or hosted-service expansion.
- 2026-11-30: Owner authorized the final hardening/usability tranche, documentation and eval improvements, and a publicly useful freeze without maintenance promises. Prepared local version 1.0.3; commit, push, publication, and GitHub archival remain separate actions.
- 2026-09-08: Consolidated existing maintenance and privacy boundaries from README.md and CONTRIBUTING.md; added an optional standards declaration without changing runtime, guide or package versions.
