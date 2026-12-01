# Evals and reproduction

## Purpose

The suite checks the bounded local CLI, filesystem safety, and generated examples. It runs without private PDFs, external AI services, or audiobook-library access. These are functional and regression evals, not an accuracy benchmark over real Audible publications or a sandbox certification.

From an activated development environment at the source root:

Literal
```bash
python -m pip install ".[ocr]" pytest build
python -m pytest -q
```

## Coverage

| Surface | Evidence |
|---|---|
| CLI | Help/version without parser dependencies; missing dependencies/folders; no matches; exit status; real preview/apply/rerun; strict ASCII/CP1252 redirected output and UTF-8 preservation |
| Metadata/text | Controlled fallback/boilerplate cases plus real parsers reading generated PDFs |
| OCR | Controlled tests for page selection, lazy imports, timeouts, render dimension, and missing system tools; optional real renderer/Tesseract eval |
| Preservation | Source and destination sentinel bytes; conflicts created after planning; dangling links; unsupported hard links; source-unlink failure; real PDF bytes before/after |
| Discovery | Top-level and recursive patterns, only regular PDF files, source symlink exclusion |
| Naming | Duplicate-title dry-run destinations; reserved Windows stems; Unicode byte limits; terminal controls; truncation |
| Failure | Encrypted/corrupt generated inputs in bounded subprocesses; invalid pattern; resource-limit rejection |
| Packaging | Build and clean wheel/source-distribution installation in the dated freeze review; CI builds distributions and installs package metadata |

Tests needing symlinks skip when the account/platform cannot create them. A skipped symlink test is not a pass on that platform. The ordinary suite does not require system OCR executables; the real OCR eval skips unless explicitly enabled.

## Optional real OCR eval

Install OCR packages and system tools using the README first. On macOS/Linux, enable the generated image-only OCR check:

Literal
```bash
RUN_OCR_EVAL=1 python -m pytest -q tests/test_integration.py -k real_ocr
```
This creates a synthetic image PDF in pytest's temporary directory and invokes local Poppler and Tesseract. It requires English language data. It does not test every language, operating system, scanned page quality, parser limit, or OCR distribution.

## Build and smoke-check the wheel

Build from the source root. Build isolation may download the declared backend.

Literal
```bash
python -m build
python -m venv .wheel-check
```
On macOS/Linux, install the release wheel into that new environment, then run its console entrypoint. These filenames apply to version 1.0.3.

Literal
```bash
.wheel-check/bin/python -m pip install dist/audible_pdf_renamer-1.0.3-py3-none-any.whl
.wheel-check/bin/audible-pdf-renamer --version
```
Use `.wheel-check\Scripts\python.exe` and `.wheel-check\Scripts\audible-pdf-renamer.exe` on Windows. For end-to-end smoke validation, create a new demo folder with `examples/make_demo.py`, then run the installed executable against that folder in preview and apply modes. Run from outside the source root when checking imports, so the checkout cannot mask a broken installation.

## Repeat the dependency review

Install the snapshot into a disposable environment and audit it, including transitive Python packages. Installing the audit tool itself is a separate network operation. This is an optional operator check, not a scheduled maintenance promise.

Literal
```bash
python -m pip install --require-hashes -r requirements-frozen.txt
python -m pip install pip-audit
python -m pip_audit
```
Also review upstream advisories and installed Tesseract/Poppler versions. A zero-result scan only describes its resolved package set and advisory database at that time. It can miss advisories and does not establish that every version permitted by broad installation ranges is safe.

## Known gaps

- No real private collection, commercial title corpus, extraction accuracy percentage, or human title-quality acceptance was evaluated.
- The hosted matrix passed on the final runtime changes, including Windows/Linux filesystem evals; see the linked dated review. Local macOS tests alone do not certify those platforms, and every future revision needs its own checks.
- There is no whole-process resource sandbox, fuzzing campaign, exhaustive history secret audit, malicious-directory race guarantee, or power-loss recovery test.
- Wheel/source installation, hashes, local checks, CI, review, publication, and GitHub archival are distinct states. See [dated evidence](freeze-review.md).
