"""Generate three synthetic companion PDFs without third-party dependencies."""

import argparse
from pathlib import Path


def pdf_bytes(title, *, metadata=True):
    """A one-page PDF with real text and optional title metadata."""
    escaped = title.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
    stream = f"BT /F1 24 Tf 72 720 Td ({escaped}) Tj ET\n".encode("ascii")
    objects = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] "
        b"/Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>",
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
        f"<< /Length {len(stream)} >>\nstream\n".encode() + stream + b"endstream",
    ]
    if metadata:
        objects.append(f"<< /Title ({escaped}) >>".encode("ascii"))
    output = bytearray(b"%PDF-1.4\n")
    offsets = [0]
    for index, obj in enumerate(objects, 1):
        offsets.append(len(output))
        output.extend(f"{index} 0 obj\n".encode() + obj + b"\nendobj\n")
    xref = len(output)
    output.extend(f"xref\n0 {len(offsets)}\n0000000000 65535 f \n".encode())
    for offset in offsets[1:]:
        output.extend(f"{offset:010d} 00000 n \n".encode())
    info = " /Info 6 0 R" if metadata else ""
    output.extend(
        f"trailer\n<< /Size {len(offsets)} /Root 1 0 R{info} >>\n"
        f"startxref\n{xref}\n%%EOF\n".encode()
    )
    return bytes(output)


def make_demo(folder):
    """Create a new folder only; never reuse or overwrite an existing one."""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=False)
    samples = [
        ("bk_demo_01.pdf", "Example Companion", True),
        ("bk_demo_02.pdf", "Text Extraction Example", False),
        ("bk_demo_03.pdf", "Example Companion", True),
    ]
    for filename, title, metadata in samples:
        with (folder / filename).open("xb") as stream:
            stream.write(pdf_bytes(title, metadata=metadata))
    return folder


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", nargs="?", default="demo-pdfs")
    args = parser.parse_args()
    try:
        folder = make_demo(args.folder)
    except OSError as error:
        parser.exit(1, f"Could not create demo folder: {error}\n")
    print(f"Created 3 synthetic PDFs in {folder}")


if __name__ == "__main__":
    main()
