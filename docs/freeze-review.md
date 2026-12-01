# Freeze preparation review

Date: 2026-11-30 (America/Denver). Scope: Audible PDF Renamer only.

## Decision and delivery state

The owner authorized a final hardening/usability pass, with documentation and eval improvements, before freezing the code. Source and existing releases remain available under the MIT license. There is no ongoing maintenance, security-update, compatibility, support, or contribution-review commitment.

This is candidate version 1.0.3 on `codex/freeze-preparation`, based on `83bc64b9cb5eaefe0bbd33f473f15c637766164b`. The opening fetch found clean synchronized `main`, no unpushed work, no other branches/stashes/worktrees, and no open GitHub issues/PRs. Existing GitHub release v1.0.2 and its ZIP/tar assets were confirmed; the public PyPI metadata endpoint returned 404 for this package name.

At the implementation checkpoint, no commit, push, PR, tag, publication, provider-setting change, or GitHub archival had been performed. The owner subsequently authorized staging, committing, and pushing this candidate branch. That authority does not include a PR, merge, tag, release, registry publication, or archival. The public main branch and v1.0.2 release do not contain this candidate. Historical releases and local files were preserved; no private PDFs or library folders were accessed.

## Findings and disposition

| Finding | Evidence before change | Candidate disposition |
|---|---|---|
| Destination replacement | A sentinel destination created after planning was overwritten on macOS | No-replace hard-link creation, then source unlink; file/directory/dangling-link races covered |
| Invalid package metadata | Setuptools rejected `project.optional-dependencies.classifiers[0]` | Classifiers moved to project metadata; obsolete license classifier removed for the patched backend |
| Vulnerable build backend allowed/required | The isolated baseline installed setuptools 80.10.2; pip-audit returned three records representing two unique IDs | Build backend now requires setuptools 84.1+ below 85; tested 84.2.1 |
| pypdf range excluded upstream fixes | Old `<7` range excludes the upstream cross-reference-stream memory fix | Require the tested 7.2.0+ below 8; upstream-advisory review supplements scanner results |
| Filename portability | 100 CJK characters produced a 304-byte filename; suffixing `CON.txt_` retained a reserved Windows stem | UTF-8 byte budget, reserved-stem prefix, superscript-device-name and truncation regressions |
| Unclear/unsafe edge behavior | Default discovery accepted PDF-named directories/links; some error/header text was unescaped; duplicate previews reused destination names | Regular-file discovery, source-link rejection, remaining terminal escaping, reserved preview destinations |
| OCR readiness/resources | Python packages alone were reported available; renderer dimension was unbounded | Require executable discovery and bound rendered dimension to 2,000 pixels; actual OCR eval added |

The setuptools IDs were `PYSEC-2026-3447` (duplicated in the scanner response) and `GHSA-xmj3-9gf7-h52w`. These are dependency-presence findings, not proof that the CLI exercises the vulnerable legacy installation paths. The pypdf advisory review likewise does not assert all advisory paths are reachable here.

## Automated and behavioral evidence

- Bandit 1.9.4: no findings in the runtime and synthetic demo generator.
- pip-audit 2.10.0: zero reported vulnerabilities for the corrected isolated environment and the exact hash-pinned runtime/OCR snapshot. This result is dated and advisory-database-specific.
- macOS arm64, Python 3.11.18: 61 evals passed with real OCR enabled, using generated PDFs and disposable filesystem sentinels.
- macOS arm64, Python 3.14.10: 60 evals passed; the one opt-in real OCR eval skipped in the core-only environment.
- Real OCR used Tesseract 5.5.4 and Poppler 26.11.0. Ordinary eval runs do not require those system executables.
- Built wheel and source distributions successfully with setuptools 84.2.1. Fresh wheel installation with the hash-checked snapshot on Python 3.11, source-distribution installation on Python 3.14, and the README's standard `python -m pip install .` route on Python 3.11 passed.
- Installed wheel/source console entrypoints were exercised from outside the checkout: version/import identity, synthetic preview, apply, expected collision suffixes, and original PDF byte preservation passed.
- Both assistant guides are byte-identical, ASCII, LF-only, with no BOM/trailing spaces: 6,952 bytes, maximum line length 117. SHA-256: `5aa5e63f0d137aea2a52fc5691e460c307f170efda2630faf010123db7b03de5`. No achieved GuideCheck conformance level or renewed human acceptance is claimed.
- Local documentation targets, command labels, Python syntax, and `git diff --check` passed. The revised cross-platform CI has not run, and native Windows/Linux behavior has not been verified in this pass.
- Current tracked-text secret-pattern scan: no matches. No tracked `.env`, `.pem`, or `.key` files, and no additions of those path types in fetched Git history. This is not an exhaustive historical secret audit.

## Security coverage and remaining limits

| OWASP Top 10:2021 area | Applicability and review |
|---|---|
| A01 Access control | Local filesystem permissions; source/link handling and no-replace destination creation reviewed |
| A02 Cryptographic failures | No application cryptography; package hashes identify artifacts and do not prove safety |
| A03 Injection | No shell/eval/SQL execution in application; filename and terminal escaping reviewed |
| A04 Insecure design | Overwrite race reproduced and fixed; parser resource isolation and hostile-directory races remain outside the implemented guarantees |
| A05 Misconfiguration | Package metadata corrected; workflow permissions reduced; no web headers/CORS/server configuration applies |
| A06 Components | Python environment/snapshot audited; upstream pypdf advisories checked; system OCR/native binaries not vulnerability-certified |
| A07 Authentication | No application authentication or remote service |
| A08 Integrity | No-replace data preservation, hash-pinned snapshot, immutable action references, and package install checks |
| A09 Logging | Private titles/paths can appear locally; terminal control escaping covered; no persistent application logging or monitoring service |
| A10 SSRF | No application URL fetch or network client |

This was an inline code/behavior review with adversarial variants, not an independent external review. No external tickets were created. Positive controls include local-only processing, dry-run, byte-preserving renames, filename/output sanitation, and bounded OCR operations. Parser/OCR dependencies remain an untrusted-input attack surface. See [SECURITY.md](../SECURITY.md) for the residual-risk boundary and [evals](evals.md) for coverage and reproduction.

## Preservation and optional delivery

The original temporary repository-state handoff is reconciled by this record and INTENT. The owner's freeze/no-maintenance direction is resolved; optional delivery choices are not implementation blockers.

Local candidate artifacts are `dist/audible_pdf_renamer-1.0.3-py3-none-any.whl` and `dist/audible_pdf_renamer-1.0.3.tar.gz`, with adjacent `dist/SHA256SUMS-1.0.3.txt`. They are ignored local build outputs, not published releases. The source distribution includes the demo, tests, documentation, dependency snapshot, and both guide copies. The wheel supplies the runtime CLI.

The owner authorized commit and branch push after the local review. The retained workflow runs on main pushes, PRs, or manual dispatch; pushing this candidate branch alone does not establish CI evidence. Any later PR, merge, tag/release, or archival remains a separate action. Before a release, review the exact delivered revision, run the revised CI matrix, build final release assets from that revision, update candidate-only wording to the actual publication state, and verify uploaded digests. Do not silently relabel or overwrite the preserved v1.0.2 assets.

GitHub archival remains optional and was not authorized or performed. Public read access and existing release downloads can be retained whether the repository is frozen by policy or also archived. There is no automatic follow-up, scheduled audit, or maintenance commitment.

## PR #1 output-encoding follow-up

The first hosted [Python Tests run](https://github.com/snapsynapse/audible-pdf-renamer/actions/runs/46568012945) passed all six Linux/macOS lanes but failed both Windows lanes. Redirected stdout used strict CP1252, which could not encode status arrows/checkmarks. This was a runtime output bug, not a hard-link or installation failure.

Strict ASCII/CP1252 subprocess tests reproduced four failures locally; a UTF-8 control passed. The CLI now retains the selected output encoding and uses `backslashreplace` for unrepresentable characters on stdout/stderr. Five new parameterized cases cover Unicode-title preview/apply/byte preservation and corrupt-input failure summaries. This also prevents verbose-output encoding errors from being mistaken for extraction failures.

Post-fix local validation: Python 3.11 with real OCR enabled passed 66 evals; Python 3.14 passed 65 with the opt-in OCR eval skipped. Candidate archives were rebuilt. Hosted acceptance must be checked on the exact updated [PR #1 head](https://github.com/snapsynapse/audible-pdf-renamer/pull/1); earlier local or hosted results do not establish that state.

## Sources

- [pypdf cross-reference-stream advisory](https://github.com/py-pdf/pypdf/security/advisories/GHSA-59jv-x5x2-gg4c)
- [pypdf image-memory follow-up advisory](https://github.com/py-pdf/pypdf/security/advisories/GHSA-fhff-j4m8-439h)
- [Setuptools upstream advisory](https://github.com/pypa/setuptools/security/advisories/GHSA-xmj3-9gf7-h52w)
- [Windows filename conventions](https://learn.microsoft.com/en-us/windows/win32/fileio/naming-a-file)
- [GitHub archival behavior](https://docs.github.com/en/repositories/archiving-a-github-repository/archiving-repositories)
