"""Protect the guide mirror distributed with the source tree."""

from pathlib import Path


def test_assistant_guide_mirror_is_byte_identical():
    root = Path(__file__).resolve().parents[1]
    assert (root / "assistant-guide.txt").read_bytes() == (
        root / ".well-known" / "assistant-guide.txt"
    ).read_bytes()
