# Changelog

## Unreleased: 1.0.3 freeze candidate
- Escape characters unsupported by the CLI output encoding, including redirected Windows CP1252 output, without changing Unicode filenames; add real subprocess regressions for success and error reporting.
- Freeze the project as provided-as-is software without ongoing maintenance, security-update, compatibility, support, or contribution-review promises.
- Prevent destination overwrites with no-replace hard linking; report partial link/unlink failures and unsupported filesystems explicitly.
- Exclude symbolic-link/nonregular source inputs, handle dangling destination links, bound UTF-8 filename bytes, fix reserved Windows stems, and escape remaining terminal error/header paths.
- Account for duplicate-title destinations during a batch preview; bound OCR render dimension and check required system executables.
- Repair package classifiers metadata; require pypdf 7.2+ and a patched setuptools build backend; preserve a hash-pinned dependency reproduction snapshot.
- Add a standard-library synthetic demo, real-PDF and optional real-OCR evals, filesystem adversarial regressions, and build/install checks.
- Rewrite installation, preview/apply, troubleshooting, fork, and safety documentation. Record dated evidence and distinguish the candidate from preserved v1.0.2 releases.
- Consolidate maintenance intent and add an optional repository standards declaration with explicit evidence limits.
- Preserve the earlier feature-complete scope while superseding the interim maintenance-only policy with the freeze notice above.
- Add Python 3.13 and 3.14 compatibility lanes to continuous integration.
- Enable Dependabot vulnerability alerts; automated security-update pull requests remain disabled.

## 1.0.2 - 2026-05-30
- Add GuideCheck assistant-guide.txt surfaces and llms.txt discovery.
- Clarify user-facing privacy guidance for verbose output and issue reports.
- Make oversized-PDF skips report a specific resource-limit status.
- Add regression coverage for resource-limit planning.

## 1.0.1 - 2026-05-30
- Harden filename sanitization for control characters, leading-dot names, and Windows reserved device stems.
- Escape terminal control characters in verbose and rename output.
- Load OCR dependencies at extraction time for library callers, not only through the CLI startup path.
- Add resource limits for untrusted PDFs: 250 MiB maximum file size, 500 page maximum for text extraction, oversized-page skipping, and OCR timeouts.
- Add regression coverage for filename sanitization, terminal escaping, OCR initialization, and resource-limit behavior.
- Bound dependency ranges and add package metadata for reproducible release review.

## 1.0.0 - 2026-01-13
- Initial release.
