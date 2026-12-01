"""Exercise real PDF parsing and the CLI using generated public fixtures."""

import importlib.util
import os
import subprocess
import sys
from pathlib import Path

from pypdf import PdfWriter
import pytest

import audible_pdf_renamer as renamer


ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("make_demo", ROOT / "examples" / "make_demo.py")
demo = importlib.util.module_from_spec(spec)
spec.loader.exec_module(demo)


def test_demo_real_metadata_and_text_extraction(tmp_path):
    folder = demo.make_demo(tmp_path / "samples")
    extractor = renamer.TitleExtractor(use_ocr=False)
    assert extractor.extract(folder / "bk_demo_01.pdf") == ("Example Companion", "metadata")
    assert extractor.extract(folder / "bk_demo_02.pdf") == ("Text Extraction Example", "text")


def test_demo_cli_preview_apply_and_idempotent_rerun(tmp_path):
    folder = demo.make_demo(tmp_path / "samples")
    before = {p.name: p.read_bytes() for p in folder.iterdir()}
    command = [sys.executable, str(ROOT / "audible_pdf_renamer.py"), str(folder), "--no-ocr"]
    preview = subprocess.run(command + ["--dry-run"], capture_output=True, text=True, timeout=30)
    assert preview.returncode == 0, preview.stdout + preview.stderr
    assert "Example Companion (2).pdf" in preview.stdout
    assert {p.name: p.read_bytes() for p in folder.iterdir()} == before
    applied = subprocess.run(command, capture_output=True, text=True, timeout=30)
    assert applied.returncode == 0, applied.stdout + applied.stderr
    assert {p.name for p in folder.iterdir()} == {
        "Example Companion.pdf", "Example Companion (2).pdf", "Text Extraction Example.pdf"
    }
    assert sorted(p.read_bytes() for p in folder.iterdir()) == sorted(before.values())
    rerun = subprocess.run(command + ["--pattern", "*.pdf"], capture_output=True, text=True, timeout=30)
    assert rerun.returncode == 0, rerun.stdout + rerun.stderr
    assert len(list(folder.iterdir())) == 3


def test_demo_refuses_to_reuse_an_existing_folder(tmp_path):
    folder = tmp_path / "existing"
    folder.mkdir()
    sentinel = folder / "keep.txt"
    sentinel.write_text("keep")
    result = subprocess.run(
        [sys.executable, str(ROOT / "examples" / "make_demo.py"), str(folder)],
        capture_output=True, text=True, timeout=10,
    )
    assert result.returncode == 1
    assert list(folder.iterdir()) == [sentinel]
    assert sentinel.read_text() == "keep"


def test_real_encrypted_and_corrupt_pdfs_fail_without_mutation(tmp_path):
    encrypted = tmp_path / "bk_encrypted.pdf"
    writer = PdfWriter()
    writer.add_blank_page(width=612, height=792)
    writer.add_metadata({"/Title": "Private Encrypted Title"})
    writer.encrypt("not-an-empty-password")
    writer.write(encrypted)
    corrupt = tmp_path / "bk_corrupt.pdf"
    corrupt.write_bytes(b"not a PDF")
    before = {p.name: p.read_bytes() for p in tmp_path.iterdir()}
    result = subprocess.run(
        [sys.executable, str(ROOT / "audible_pdf_renamer.py"), str(tmp_path), "--no-ocr"],
        capture_output=True, text=True, timeout=30,
    )
    assert result.returncode == 1
    assert "Failed: 2" in result.stdout
    assert {p.name: p.read_bytes() for p in tmp_path.iterdir()} == before


@pytest.mark.parametrize("encoding", ["ascii", "cp1252", "utf-8"])
def test_cli_preserves_unicode_files_with_strict_redirected_output(tmp_path, encoding):
    source = tmp_path / "bk_unicode.pdf"
    title = "Unicode \u4e66 caf\u00e9"
    writer = PdfWriter()
    writer.add_blank_page(width=612, height=792)
    writer.add_metadata({"/Title": title})
    writer.write(source)
    original = source.read_bytes()
    env = dict(os.environ, PYTHONIOENCODING=f"{encoding}:strict")
    command = [sys.executable, str(ROOT / "audible_pdf_renamer.py"), str(tmp_path), "--no-ocr"]
    preview = subprocess.run(
        command + ["--dry-run", "--verbose"], env=env,
        capture_output=True, timeout=30,
    )
    expected = title.encode(encoding, errors="backslashreplace").decode(encoding)
    assert preview.returncode == 0, preview.stderr.decode(encoding)
    assert expected in preview.stdout.decode(encoding)
    assert source.read_bytes() == original
    applied = subprocess.run(command, env=env, capture_output=True, timeout=30)
    assert applied.returncode == 0, applied.stderr.decode(encoding)
    assert expected in applied.stdout.decode(encoding)
    assert not source.exists()
    assert (tmp_path / f"{title}.pdf").read_bytes() == original


@pytest.mark.parametrize("encoding", ["ascii", "cp1252"])
def test_cli_reports_failures_with_strict_redirected_output(tmp_path, encoding):
    source = tmp_path / "bk_corrupt.pdf"
    source.write_bytes(b"not a PDF")
    result = subprocess.run(
        [sys.executable, str(ROOT / "audible_pdf_renamer.py"), str(tmp_path), "--no-ocr"],
        env=dict(os.environ, PYTHONIOENCODING=f"{encoding}:strict"),
        capture_output=True, timeout=30,
    )
    assert result.returncode == 1
    assert "Failed: 1" in result.stdout.decode(encoding)
    assert b"UnicodeEncodeError" not in result.stderr
    assert source.read_bytes() == b"not a PDF"


@pytest.mark.skipif(os.environ.get("RUN_OCR_EVAL") != "1", reason="opt-in real OCR eval")
def test_real_ocr_on_generated_image_pdf(tmp_path):
    from PIL import Image, ImageDraw, ImageFont

    assert renamer.ensure_ocr_packages(), "Install OCR packages, Tesseract, and Poppler first"
    image = Image.new("RGB", (1600, 600), "white")
    ImageDraw.Draw(image).text(
        (80, 180), "OCR Example Companion", fill="black", font=ImageFont.load_default(size=64)
    )
    source = tmp_path / "bk_image_only.pdf"
    image.save(source, "PDF", resolution=150)
    assert renamer.TitleExtractor(use_ocr=True).extract_from_ocr(source) == "OCR Example Companion"
