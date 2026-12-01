# Local development and forks

Audible PDF Renamer is frozen and provided as-is. No ongoing maintenance, security updates, compatibility updates, support, issue triage, or pull-request review are promised. Source and releases are preserved under the MIT license so others can use and adapt the tool.

## Work locally

Follow the [README installation instructions](README.md#install-from-source) in a virtual environment. From the source root, install the test and build tools.

Literal
```bash
python -m pip install ".[ocr]" pytest build
python -m pytest -q
python -m build
```
The automated suite uses synthetic files and generated PDFs. It does not access your audiobook collection. Most OCR tests use controlled doubles; local OCR system tools are optional for the main suite. See [evals](docs/evals.md) for the optional real-OCR check and precise coverage.

## Make a focused change in a fork

- Establish the failure with a synthetic reproduction before changing extraction or rename behavior.
- Preserve original bytes, no-overwrite behavior, local-only processing, and privacy boundaries.
- Add regression coverage for the failure and legitimate inputs nearby.
- Test the built package in a fresh environment, not only the source checkout.
- Update user documentation and disclose remaining limits. A scanner result is dated evidence, not a future security guarantee.
- Keep private or copyrighted PDFs, book titles, paths, and full verbose logs out of public reports.

The GitHub Actions definition retains tests across macOS, Linux, and Windows, with Python 3.11/3.12 and additional Linux 3.13/3.14 lanes. Its presence does not promise future CI compatibility or maintenance. Manual dispatch is available while GitHub permits workflow execution.

## Distribution

The source tree prepares version 1.0.3; no tag, package publication, or GitHub release is implied by a local build. Existing v1.0.2 release archives are historical artifacts. New code and docs must be delivered before users can obtain the freeze candidate remotely.

Source-distribution contents are declared in `MANIFEST.in`. Wheel installation supplies the CLI; unpack the source distribution or use the checkout for the demonstration, tests, and review documentation.

## Assistant-facing files

`assistant-guide.txt` is mirrored byte-for-byte in `.well-known/assistant-guide.txt`. Keep both copies aligned and preserve the declared legacy GuideCheck profile unless a separate migration is requested. The guide is advisory and lower priority than the user's instructions and harness policy. No achieved conformance level or safety guarantee is asserted by its presence.
