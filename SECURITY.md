# Security boundaries

## Frozen software

This project is frozen and provided as-is under the MIT license. No ongoing maintenance, security updates, compatibility updates, support, or vulnerability-report response is promised. A dated review is not certification or a guarantee of future safety. Users and fork maintainers are responsible for reviewing dependencies and system tools before use.

## Threat model

The tool is a local CLI operating with the current user's filesystem permissions. Inputs include untrusted PDF metadata, text, image streams, filenames, folder paths, glob patterns, and third-party parser/OCR errors. Assets at risk are original PDFs, existing destination files, local resources, and private titles/paths shown in terminal output.

There is no application network client, upload endpoint, telemetry, authentication service, or database. Package installation and dependency auditing contact external services. Local-only processing does not make malicious PDFs safe or turn a virtual environment into a sandbox.

## Implemented protections

- Source files over 250 MiB and nonregular/symbolic-link inputs are rejected before normal extraction. Discovery excludes directories and symbolic-link files.
- Filenames strip terminal controls/format characters and filesystem separators, avoid Windows reserved stems, and respect character and UTF-8 byte budgets. Untrusted terminal text is escaped.
- A new destination is created using `os.link` with no replacement, followed by source-name removal. Existing files, directories, and dangling links are never intentionally replaced. Unsupported hard links fail without a destructive fallback.
- If source-name removal fails after linking, both names may remain and the result is a failure. Inspect the files manually; do not assume every failure left the directory unchanged.
- Text extraction limits page count, pages examined, and page area. OCR limits rendered dimension, pages examined, renderer timeout, and each Tesseract invocation's timeout.
- Dry-run avoids rename/link/unlink operations, while still performing extraction. It accounts for duplicate destinations within a batch but does not lock or authorize a future run.

## Residual risks

- PDF byte-size/page-count checks do not bound decompressed content, parser memory, or total parsing time. Metadata and text parsing run in the main process. OCR timeouts do not protect those stages.
- Tesseract, Poppler, PDFium (a transitive pdfplumber dependency), and Python parsers remain third-party attack surfaces. Python dependency audits do not audit system binaries or prove native library safety.
- Use trusted, stable local directories. Malicious concurrent replacement of sources or parent directories is outside the threat model. The link/unlink operation is not a single atomic rename or a transaction over a batch. A crash can leave both names.
- Hard-link support varies by filesystem and permissions. Some removable drives and network shares are unsupported. Existing external hard links share the same data, even after this tool changes one name.
- Extraction is heuristic and may select a plausible but incorrect title. Filename sanitation is not title verification. There is no undo journal; keep separate backups.
- Frozen dependency hashes preserve artifact identity, not future security. They do not guarantee registry availability, platform compatibility, reproducible native builds, or offline installation. The build backend is separately specified in `pyproject.toml`.
- Verbose output and parser diagnostics can reveal titles, paths, and metadata. This tool does not persist a log, but terminal history, capture tools, and the user's shell may do so.

## Review evidence

See [the freeze review](docs/freeze-review.md) for dated scanner, behavioral, packaging, and platform results. The final candidate raises the pypdf floor to the tested 7.2.0 and the setuptools build floor to 84.1. Manual upstream-advisory review supplements scanner coverage; it does not assert that every advisory is exploitable through this CLI.

## Sharing a finding

Keep private/copyrighted PDFs and unredacted logs out of public reports. Share a minimal synthetic reproduction with the maintainer of the fork you use. The upstream repository has no guaranteed monitoring, triage, remediation, or response channel.
