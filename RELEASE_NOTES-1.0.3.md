# Audible PDF Renamer 1.0.3 freeze candidate

Prepared: 2026-11-30. Unpublished release candidate; no release date, tag, or registry publication is asserted.

## Purpose

Preserve a usable local utility with a tested installation path, clearer instructions, and final demonstrated safety/correctness fixes. The project is frozen and provided as-is. No ongoing maintenance, security updates, compatibility updates, support, or review of contributions is promised.

## Changes

- No-replace destination creation, safe handling of concurrent destination conflicts, and explicit partial-failure behavior.
- Symbolic-link source exclusion, dangling-link collision handling, Windows device-stem fixes, UTF-8 filename budget, terminal escaping, and clearer discovery errors.
- Distinct duplicate-title preview destinations, OCR render-size bound, and OCR executable checks.
- Valid package metadata, updated pypdf and setuptools bounds, and a dated hash-pinned Python dependency snapshot.
- Synthetic walkthrough, real PDF parsing/CLI preservation evals, optional real OCR eval, and expanded filesystem regression coverage.
- Consistent freeze policy in user/contributor/agent documentation, a security-boundaries document, and dated verification evidence.

## Compatibility and recovery

Python 3.11+ is required. Execution now requires filesystem hard-link support to guarantee no destination replacement. Unsupported filesystems fail safely; copy files to a supported local filesystem or rename manually. If source-name removal fails after linking, both names may remain. Original PDF bytes are preserved in successful operations.

Windows reserved device titles now receive a leading underscore. Long multibyte titles may produce shorter names. Review a preview on copies before applying. There is no built-in undo.

## Verification and remaining risks

See [the dated freeze review](docs/freeze-review.md) and [eval instructions](docs/evals.md). These records distinguish local validation from CI, external review, delivery, publication, and archival. The existing v1.0.2 archives remain historical and do not contain these candidate changes.

Parser/OCR dependencies still process untrusted inputs locally. Size checks and OCR limits are not a whole-process memory/time sandbox. Use trusted stable folders, keep separate backups, and protect private terminal output. Frozen dependency hashes do not promise future security or package availability. See [SECURITY.md](SECURITY.md).
