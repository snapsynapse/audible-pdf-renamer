"""Adversarial filesystem and terminal regressions; no private PDFs."""

import errno
import os
import subprocess
import sys
from pathlib import Path

import pytest

import audible_pdf_renamer as renamer


@pytest.mark.parametrize("kind", ["file", "directory", "dangling_symlink"])
def test_destination_created_after_planning_is_never_replaced(tmp_path, kind):
    source = tmp_path / "bk_source.pdf"
    source.write_bytes(b"original source")
    destination = renamer.resolve_destination(source, "Example")
    plan = renamer.RenamePlan(source, destination, "Example", "metadata", "planned")
    if kind == "file":
        destination.write_bytes(b"other owner's file")
    elif kind == "directory":
        destination.mkdir()
    else:
        try:
            destination.symlink_to(tmp_path / "absent.pdf")
        except OSError:
            pytest.skip("Creating symlinks is not available for this user")

    result = renamer.execute_rename_plan(plan)

    assert result.status == "rename_failed"
    assert source.read_bytes() == b"original source"
    if kind == "file":
        assert destination.read_bytes() == b"other owner's file"
    elif kind == "directory":
        assert destination.is_dir()
    else:
        assert destination.is_symlink()


def test_dangling_destination_symlink_gets_numeric_suffix(tmp_path):
    source = tmp_path / "bk_source.pdf"
    source.touch()
    try:
        (tmp_path / "Example.pdf").symlink_to(tmp_path / "absent.pdf")
    except OSError:
        pytest.skip("Creating symlinks is not available for this user")
    assert renamer.resolve_destination(source, "Example") == tmp_path / "Example (2).pdf"


def test_unsupported_hard_links_fail_without_renaming(tmp_path, monkeypatch):
    source = tmp_path / "bk_source.pdf"
    source.write_bytes(b"original")
    destination = tmp_path / "Example.pdf"

    def unsupported(*args, **kwargs):
        raise OSError(errno.ENOTSUP, "hard links unavailable")

    monkeypatch.setattr(os, "link", unsupported)
    plan = renamer.RenamePlan(source, destination, "Example", "text", "planned")
    result = renamer.execute_rename_plan(plan)
    assert result.status == "rename_failed"
    assert source.read_bytes() == b"original"
    assert not destination.exists()


def test_source_unlink_failure_preserves_both_names(tmp_path, monkeypatch):
    source = tmp_path / "bk_source.pdf"
    source.write_bytes(b"original")
    destination = tmp_path / "Example.pdf"
    original_unlink = Path.unlink

    def denied(path, *args, **kwargs):
        if path == source:
            raise PermissionError("source is locked")
        return original_unlink(path, *args, **kwargs)

    monkeypatch.setattr(Path, "unlink", denied)
    plan = renamer.RenamePlan(source, destination, "Example", "text", "planned")
    result = renamer.execute_rename_plan(plan)
    assert result.status == "rename_failed"
    assert "both names may remain" in result.detail
    assert source.read_bytes() == destination.read_bytes() == b"original"


@pytest.mark.parametrize("pattern", ["bk_*", "*", "**/*.pdf"])
def test_discovery_excludes_directories_and_source_symlinks(tmp_path, pattern):
    source = tmp_path / "bk_source.pdf"
    source.touch()
    (tmp_path / "bk_directory.pdf").mkdir()
    try:
        (tmp_path / "bk_link.pdf").symlink_to(source)
    except OSError:
        pytest.skip("Creating symlinks is not available for this user")
    assert renamer.find_pdfs(tmp_path, pattern) == [source]


def test_direct_extraction_rejects_symlink_before_parsing(tmp_path, monkeypatch):
    source = tmp_path / "original.pdf"
    source.touch()
    link = tmp_path / "bk_link.pdf"
    try:
        link.symlink_to(source)
    except OSError:
        pytest.skip("Creating symlinks is not available for this user")

    def unexpected():
        pytest.fail("a symlink must not reach the PDF parsers")

    monkeypatch.setattr(renamer, "ensure_required_packages", unexpected)
    assert renamer.TitleExtractor().extract(link) == (None, None)


def test_source_replaced_by_symlink_after_planning_is_not_renamed(tmp_path):
    source = tmp_path / "bk_source.pdf"
    source.write_bytes(b"original")
    destination = tmp_path / "Example.pdf"
    plan = renamer.RenamePlan(source, destination, "Example", "metadata", "planned")
    source.unlink()
    try:
        source.symlink_to(tmp_path / "outside.pdf")
    except OSError:
        pytest.skip("Creating symlinks is not available for this user")
    assert renamer.execute_rename_plan(plan).status == "rename_failed"
    assert source.is_symlink()
    assert not destination.exists()


@pytest.mark.parametrize("title", [
    "\u4e66" * 100, "\U0001f4da" * 100, "CON.txt", "LPT9.PDF",
    "CON" + " " * 110, "COM\u00b9.txt", "LPT\u00b2.pdf", "CON .txt",
])
def test_sanitized_names_can_be_created_without_reserved_stems(tmp_path, title):
    name = renamer.safe_filename(title)
    assert len((name + " (999).pdf").encode("utf-8")) <= 255
    assert name.split(".", 1)[0].rstrip().upper() not in renamer.WINDOWS_RESERVED_NAMES
    destination = tmp_path / (name + ".pdf")
    destination.write_bytes(b"safe filename")
    assert destination.read_bytes() == b"safe filename"


def test_reserved_stem_exposed_by_truncation_is_prefixed():
    assert renamer.safe_filename("CONversation", max_length=3) == "_CO"


def test_duplicate_titles_have_distinct_dry_run_destinations(tmp_path, monkeypatch, capsys):
    for name in ("bk_first.pdf", "bk_second.pdf"):
        (tmp_path / name).touch()
    monkeypatch.setattr(renamer, "ensure_required_packages", lambda: None)
    monkeypatch.setattr(renamer.TitleExtractor, "extract", lambda *_: ("Example", "text"))
    assert renamer.rename_pdfs(tmp_path, dry_run=True, use_ocr=False)
    output = capsys.readouterr().out
    assert "→ Example.pdf" in output
    assert "→ Example (2).pdf" in output
    assert sorted(p.name for p in tmp_path.iterdir()) == ["bk_first.pdf", "bk_second.pdf"]


def test_invalid_pattern_reports_failure_without_traceback(tmp_path, capsys):
    assert not renamer.rename_pdfs(tmp_path, pattern="/absolute/*.pdf")
    assert "Error finding PDFs" in capsys.readouterr().out


def test_error_paths_escape_terminal_controls(tmp_path, capsys):
    assert not renamer.rename_pdfs(tmp_path / "missing\x1b[31m")
    output = capsys.readouterr().out
    assert "\x1b" not in output
    assert "\\x1b" in output


def test_cli_header_and_no_match_pattern_escape_terminal_controls(tmp_path):
    script = Path(renamer.__file__).resolve()
    result = subprocess.run(
        [sys.executable, str(script), str(tmp_path / "missing\x1b[31m"), "--no-ocr"],
        capture_output=True, text=True, timeout=10,
    )
    assert result.returncode == 1
    assert "\x1b" not in result.stdout
    assert "\\x1b" in result.stdout
    result = subprocess.run(
        [sys.executable, str(script), str(tmp_path), "--pattern", "absent\x1b[31m*.pdf", "--no-ocr"],
        capture_output=True, text=True, timeout=10,
    )
    assert result.returncode == 1
    assert "\x1b" not in result.stdout
    assert "\\x1b" in result.stdout


def test_ocr_unavailable_when_system_tools_are_missing(monkeypatch):
    monkeypatch.setattr(renamer, "OCR_AVAILABLE", False)
    monkeypatch.setattr(renamer.shutil, "which", lambda _: None)
    assert not renamer.ensure_ocr_packages()
