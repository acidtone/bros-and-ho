#!/usr/bin/env python3
import sys
from pathlib import Path

try:
    from pdfminer.high_level import extract_text
except Exception as e:
    print("Missing dependency: pdfminer.six. Install with: pip install pdfminer.six", file=sys.stderr)
    raise


def pdf_to_markdown(input_pdf: Path) -> str:
    text = extract_text(str(input_pdf)) or ""
    # Normalize newlines
    text = text.replace('\r\n', '\n').replace('\r', '\n')
    # Collapse excessive blank lines to at most two
    lines = text.split('\n')
    out_lines = []
    blank_run = 0
    for line in lines:
        stripped = line.rstrip()
        if stripped == "":
            blank_run += 1
            if blank_run > 2:
                continue
        else:
            blank_run = 0
        out_lines.append(stripped)
    md = "\n".join(out_lines).strip() + "\n"
    return md


def main():
    if len(sys.argv) != 3:
        print("Usage: pdf_to_md.py <input.pdf> <output.md>")
        sys.exit(1)
    src = Path(sys.argv[1])
    dst = Path(sys.argv[2])
    if not src.exists():
        print(f"Input not found: {src}", file=sys.stderr)
        sys.exit(2)
    md = pdf_to_markdown(src)
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(md, encoding="utf-8")
    print(f"Converted {src} -> {dst} ({len(md)} bytes)")


if __name__ == "__main__":
    main()


