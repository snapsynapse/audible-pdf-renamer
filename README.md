# Audible PDF Renamer

Rename Audible companion PDFs such as `bk_adbl_022796.pdf` using titles extracted locally from metadata, page text, or optional OCR.

[![Audible PDF Renamer: for the record](imgs/legacy-video.jpg)](https://youtube.com/watch?v=WpFnzNTWvvc&list=PLD3ZryqTzRWY&index=11)

Watch the project record, number 11 in the [for the record playlist](https://youtube.com/playlist?list=PLD3ZryqTzRWY).

## Status: frozen, provided as-is

Source and existing releases remain available for use and adaptation under the MIT license. No ongoing maintenance, security updates, compatibility updates, or support are promised. Forks are welcome. See [INTENT](INTENT.md) and [security boundaries](SECURITY.md).

Version 1.0.3 is the final freeze release. Get the wheel, source archives, and checksums from [the v1.0.3 release](https://github.com/snapsynapse/audible-pdf-renamer/releases/tag/v1.0.3). See [release notes](RELEASE_NOTES-1.0.3.md) and [dated verification evidence](docs/freeze-review.md). Earlier releases remain available as historical artifacts.

## Before using your collection

- Work on copies of a few PDFs first. Keep the originals or a separate backup.
- Preview with `--dry-run --verbose`, read the proposed titles, then run without `--dry-run` to apply them.
- Dry-run still opens and parses PDFs, and may invoke OCR. It prevents file renaming; it is not a parser sandbox.
- Titles are guesses. There is no built-in undo, approved-plan file, or guarantee that a later run will produce the same plan.
- Use a trusted local folder that other programs are not changing during the run. PDF content stays local; this program has no upload or telemetry code.

## Install from source

Use Python 3.11 or newer. The dated verification record identifies the versions actually tested. Install into a virtual environment, not your system Python. There is no verified PyPI publication; a bare `pip install audible-pdf-renamer` is not the documented installation route.

Get the final release checkout below, or unpack its source archive and enter that folder. Cloning the release tag checks out the frozen version in detached-HEAD mode; this is sufficient for installation and use.

Literal
```bash
git clone --branch v1.0.3 https://github.com/snapsynapse/audible-pdf-renamer.git
cd audible-pdf-renamer
```
On macOS or Linux, create and activate an environment. `python3` must refer to Python 3.11 or newer.

Literal
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install .
audible-pdf-renamer --version
```
On Windows, use PowerShell with Python 3.11 installed. Activation is optional when we call the environment's executable directly.

Literal
```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install .
.\.venv\Scripts\audible-pdf-renamer.exe --version
```
The remaining examples assume an activated environment. On Windows without activation, replace `python` with `.\.venv\Scripts\python.exe` and `audible-pdf-renamer` with `.\.venv\Scripts\audible-pdf-renamer.exe`. Check the version before processing PDFs; a different version may not have this release's behavior.

For a dated reproduction of the reviewed Python dependencies, including optional OCR packages, use the hash-pinned snapshot instead of resolving fresh versions. This still requires downloading packages; it is not an offline bundle or a promise of future security. It does not install the OCR system tools.

Literal
```bash
python -m pip install --require-hashes -r requirements-frozen.txt
python -m pip install --no-deps .
```

## Try the synthetic walkthrough

From the source checkout, generate three small example PDFs. The generator uses only Python's standard library and refuses to reuse an existing `demo-pdfs` folder. It never reads your collection.

Literal
```bash
python examples/make_demo.py
audible-pdf-renamer demo-pdfs --dry-run --verbose --no-ocr
```
The preview proposes `Example Companion.pdf`, `Text Extraction Example.pdf`, and `Example Companion (2).pdf`. Two files exercise metadata extraction and a name collision; one exercises real page-text extraction. No files have been renamed yet.

Apply the same command without `--dry-run` after reviewing the output.

Literal
```bash
audible-pdf-renamer demo-pdfs --verbose --no-ocr
```
The three original `bk_demo_*.pdf` names are replaced with the proposed names. PDF bytes are preserved. Keep this folder as the example output; create a different new folder if you want to repeat the demonstration.

## Use a copied folder of your PDFs

First preview only Audible-style names in that folder.

Replace: PDF_FOLDER -> the full path to a folder containing copies of your PDFs.
Customize
```bash
audible-pdf-renamer "PDF_FOLDER" --dry-run --verbose --no-ocr
```
After reviewing the proposed titles, apply the renames. Keep the same folder and options.

Replace: PDF_FOLDER -> the same full path used for the reviewed preview.
Customize
```bash
audible-pdf-renamer "PDF_FOLDER" --verbose --no-ocr
```
Remove `--no-ocr` only after installing OCR support if metadata and text extraction cannot find a title.

## Options and matching

| Option | Behavior |
|---|---|
| `folder` | Target folder; defaults to the current directory |
| `--dry-run`, `-n` | Extract titles and show proposed destinations without renaming |
| `--verbose`, `-v` | Show extraction details; may disclose book titles, metadata, or paths in terminal output |
| `--no-ocr` | Use metadata and text only |
| `--pattern`, `-p` | Quoted filename glob; defaults to top-level files starting with `bk_` and a case-insensitive `.pdf` extension |
| `--version` | Print the program version without loading PDF dependencies |
| `--help` | Show CLI help without loading PDF dependencies |

To preview every top-level PDF rather than just Audible-style filenames:

Replace: PDF_FOLDER -> the full path to the copied PDF folder.
Customize
```bash
audible-pdf-renamer "PDF_FOLDER" --pattern "*.pdf" --dry-run --no-ocr
```
To preview a folder and its subfolders:

Replace: PDF_FOLDER -> the full path to the copied PDF folder tree.
Customize
```bash
audible-pdf-renamer "PDF_FOLDER" --pattern "**/*.pdf" --dry-run --no-ocr
```
Quote patterns so the shell does not expand them. Custom glob case sensitivity follows Python and the filesystem; `*.pdf` may exclude `.PDF` on a case-sensitive filesystem. Files stay in their source directories. Directories and symbolic-link files are excluded. A recursive pattern can select many more files than the default.

The CLI keeps the terminal or redirected stream's encoding. Characters it cannot represent are shown as backslash escapes, so Windows log files and pipes do not interrupt a batch. This changes only the displayed text; Unicode filenames retain their original characters.

## Optional OCR

OCR also needs Tesseract and Poppler (`pdfinfo` and `pdftoppm`) on PATH. Python packages alone are not sufficient.

Literal
```bash
python -m pip install ".[ocr]"
```
On macOS with Homebrew:

Literal
```bash
brew install tesseract poppler
```
On Ubuntu or Debian:

Literal
```bash
sudo apt-get install tesseract-ocr poppler-utils
```
On Windows, obtain Tesseract from the [UB Mannheim distribution](https://github.com/UB-Mannheim/tesseract/wiki) and Poppler from [poppler-windows](https://github.com/oschwartz10612/poppler-windows/releases). Follow their instructions to add executables to PATH. These are third-party distributions.

Verify system tools before enabling OCR:

Literal
```bash
tesseract --version
pdfinfo -v
pdftoppm -v
```
The program uses the default Tesseract language configuration. OCR depends on installed language data and image quality. Metadata and text extraction still work if OCR is unavailable.

## Rename behavior and limits

- Existing destination entries are preserved. Name collisions normally receive suffixes such as `Title (2).pdf`.
- Execution uses a no-replace hard link followed by removal of the source name. If a destination appears after preview/planning, that file fails safely instead of being overwritten. Preview does not reserve names between separate runs.
- Filesystems without hard-link support, including some removable drives and network shares, fail safely. Copy the inputs to a supported local filesystem and try there, or rename them manually.
- If source-name removal fails after the link is created, both names may remain. The command reports failure. Check both names before deleting either; they refer to the same file data.
- Filenames remove path separators, terminal control/format characters, leading dots, trailing dots/spaces, and Windows device stems. Titles are limited to 100 characters and a 200-byte UTF-8 stem budget, with room for a suffix and extension.
- Files over 250 MiB are skipped. Text extraction considers at most five pages and skips PDFs over 500 pages and pages over the configured area limit. OCR considers the first two pages, with a 2,000-pixel maximum rendered dimension and 60-second renderer/per-image OCR timeouts.
- These limits do not provide a total parsing time or memory budget. Malformed, compressed, or encrypted PDFs may fail or consume substantial resources. See [SECURITY.md](SECURITY.md).

## Exit codes and troubleshooting

Exit `0` means every selected file was renamed, already correctly named, or successfully previewed. Exit `1` means a folder/pattern/dependency error, no matching PDFs, or one or more failed/skipped files. Argparse uses exit `2` for invalid CLI arguments. Partial success is possible: earlier files may already be renamed when a later one fails.

| Symptom | What to check |
|---|---|
| No PDFs found | Check the target folder and default `bk_` prefix; use a quoted custom pattern if appropriate |
| Required package not found | Install this checkout into the same environment used to run the command |
| OCR unavailable | Check optional packages, all three system tools, PATH, and Tesseract language data |
| Could not determine title | Inspect the PDF locally; encrypted files and unusual layouts may need manual renaming |
| Rename failed | Check permissions, destination conflicts, available filesystem support, and whether another program is modifying the folder |
| Incorrect title | Use copies, inspect verbose output, and rename manually; the tool cannot establish the true book title |

There is no ongoing support queue or response commitment. If sharing a reproduction with a fork maintainer, use synthetic inputs and redact private paths, titles, and metadata. Never upload private or copyrighted PDFs.

## Development and preservation

[CONTRIBUTING.md](CONTRIBUTING.md) describes local fork development. [Evals](docs/evals.md) explains coverage, gaps, and reproducible checks. The [assistant guide](assistant-guide.txt) and its [mirror](.well-known/assistant-guide.txt) are advisory instructions, not authority or safety certification. [CHANGELOG.md](CHANGELOG.md) records changes; [the freeze review](docs/freeze-review.md) records dated evidence and delivery status.

MIT licensed. Built with [pdfplumber](https://github.com/jsvine/pdfplumber), [pypdf](https://github.com/py-pdf/pypdf), and optional local OCR tools.
