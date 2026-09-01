# Contributing to Audible PDF Renamer

Audible PDF Renamer is feature-complete and maintained only for security,
compatibility, and demonstrated correctness fixes. This document explains how
to propose maintenance work.

## Ways to Contribute

- **Report reproducible bugs**: Open an issue describing the problem
- **Report compatibility or security concerns**: Include affected versions and a safe reproduction
- **Improve documentation**: Fix inaccuracies or clarify existing behavior
- **Submit focused fixes**: Discuss the issue before opening a pull request

## Reporting Bugs

When reporting a bug, please include:

1. **Python version**: `python --version`
2. **Package versions**: `pip list | grep -E "pdfplumber|pypdf|pytesseract|pdf2image"`
3. **Operating system**: macOS, Windows, Linux distribution
4. **Steps to reproduce**: What commands did you run?
5. **Expected vs actual behavior**: What did you expect? What happened?
6. **Sample PDF info** (if applicable): Publisher, type of content (text/images), any identifying info

**Note**: Please don't upload copyrighted PDF files. Instead, describe the PDF's characteristics.

If verbose output includes private book titles, local paths, or PDF metadata,
redact those details before posting. If the tool skipped the file because it
exceeded a resource limit, include the reported limit message instead of the
file itself.

## Scope

New features, user-interface work, configuration systems, and broad extraction
heuristic changes are not planned. A proposal may be considered only when it
addresses a security issue, a supported-runtime compatibility failure, or a
demonstrated correctness defect.

Before investing in implementation, open an issue with a minimal reproduction,
the expected behavior, and the observed behavior.

## Development Setup

1. Fork and clone the repository:
   ```bash
   git clone https://github.com/yourusername/audible-pdf-renamer.git
   cd audible-pdf-renamer
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Install development dependencies:
   ```bash
   pip install pytest black flake8
   ```

## Assistant-Facing Guidance

This repository publishes a GuideCheck assistant guide at
`assistant-guide.txt` and `.well-known/assistant-guide.txt`. Treat it as a
bounded review and local-development guide, not as release authorization.
GuideCheck conformance is form evidence, not a safety guarantee. Human review,
sandboxing, least privilege, and explicit approval gates still apply.

## Code Style

- Follow [PEP 8](https://pep8.org/) style guidelines
- Use [Black](https://github.com/psf/black) for formatting: `black audible_pdf_renamer.py`
- Run linting before committing: `flake8 audible_pdf_renamer.py`

## Submitting Pull Requests

1. Open or reference an issue that establishes the maintenance need.

2. Create a focused branch:
   ```bash
   git checkout -b fix/short-description
   ```

3. Make the smallest change that resolves the confirmed issue.

4. Test your changes:
   ```bash
   # Run the automated eval suite
   pytest -q

   # Run with --dry-run on sample PDFs
   python audible_pdf_renamer.py /path/to/test/pdfs --dry-run --verbose
   ```

5. Format and lint:
   ```bash
   black audible_pdf_renamer.py
   flake8 audible_pdf_renamer.py
   ```

6. Commit with a clear message:
   ```bash
   git commit -m "fix: describe the confirmed issue"
   ```

7. Push and create a pull request:
   ```bash
   git push origin fix/short-description
   ```

## Pull Request Guidelines

- Keep changes focused: one confirmed maintenance issue per PR
- Update documentation if needed
- Add comments for complex logic
- Test with various PDF types if modifying extraction logic

## Questions?

For questions about documented behavior or a possible maintenance fix, open an issue with the relevant context.

## Code of Conduct

Please be respectful and constructive in all interactions. We're all here to make a useful tool better!
