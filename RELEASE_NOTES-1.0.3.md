# Audible PDF Renamer 1.0.3

Final freeze release: 2026-11-30 (America/Denver). Distributed through GitHub; no PyPI publication.

## Purpose

Preserve a usable local utility with a tested installation path, clearer instructions, and final demonstrated safety/correctness fixes. The project is frozen and provided as-is. No ongoing maintenance, security updates, compatibility updates, support, or review of contributions is promised.

## Changes

- No-replace destination creation, safe handling of concurrent destination conflicts, and explicit partial-failure behavior.
- Symbolic-link source exclusion, dangling-link collision handling, Windows device-stem fixes, UTF-8 filename budget, terminal escaping, and clearer discovery errors.
- Distinct duplicate-title preview destinations, OCR render-size bound, and OCR executable checks.
- Valid package metadata, updated pypdf and setuptools bounds, and a dated hash-pinned Python dependency snapshot.
- Synthetic walkthrough, real PDF parsing/CLI preservation evals, optional real OCR eval, and expanded filesystem regression coverage.
- Encoding-safe CLI output for Windows pipes and log capture, without changing Unicode filenames.
- Consistent freeze policy in user/contributor/agent documentation, a security-boundaries document, and dated verification evidence.

## Compatibility and recovery

Python 3.11+ is required. Execution now requires filesystem hard-link support to guarantee no destination replacement. Unsupported filesystems fail safely; copy files to a supported local filesystem or rename manually. If source-name removal fails after linking, both names may remain. Original PDF bytes are preserved in successful operations.

Windows reserved device titles now receive a leading underscore. Long multibyte titles may produce shorter names. Review a preview on copies before applying. There is no built-in undo.

## Verification and remaining risks

Local validation passed 66 evals on Python 3.11 with real synthetic OCR; Python 3.14 passed 65 with the opt-in OCR eval skipped. All eight hosted checks passed on the final runtime changes across Windows, macOS, and Linux. Clean wheel/source installations, artifact contents, guide parity, and dated dependency/security scans were checked. The release commit must also pass its own hosted matrix before tagging.

Assets are `audible_pdf_renamer-1.0.3-py3-none-any.whl`, `audible_pdf_renamer-1.0.3.tar.gz`, `audible-pdf-renamer-1.0.3.zip`, and `SHA256SUMS-1.0.3.txt`. The wheel supplies the CLI; the source archives include the walkthrough, tests, documentation, and frozen dependency snapshot. GitHub's release metadata and asset digests establish publication; a local build does not.

See [the dated freeze review](docs/freeze-review.md) and [eval instructions](docs/evals.md). Earlier archives remain historical and do not contain the 1.0.3 fixes. Repository archival preserves public reading, forking, and release downloads while indicating there is no active maintenance.

Parser/OCR dependencies still process untrusted inputs locally. Size checks and OCR limits are not a whole-process memory/time sandbox. Use trusted stable folders, keep separate backups, and protect private terminal output. Frozen dependency hashes do not promise future security or package availability. See [SECURITY.md](SECURITY.md).
