#!/usr/bin/env python3
import re
from pathlib import Path
import sys


def is_heading_candidate(line: str) -> bool:
    s = line.strip()
    if not s:
        return False
    if s.startswith('#'):
        return False
    # Exclude lines that look like narrative (end in sentence punctuation)
    if s[-1:] in '.?!:;,"”’\'':
        return False
    # Avoid single-word lines (often names in dialogue)
    words = s.split()
    if len(words) < 2:
        return False
    if len(s) > 80:
        return False
    # Title-case heuristic: majority of words start uppercase or are small words
    small = {"the","a","an","of","and","or","to","in","on","at","for","from","with","by"}
    uppers = 0
    considered = 0
    for w in words:
        w_clean = re.sub(r"[^A-Za-z’'-]", "", w)
        if not w_clean:
            continue
        lw = w_clean.lower()
        if lw in small:
            continue
        considered += 1
        if w_clean[0].isupper():
            uppers += 1
    return considered >= 2 and uppers >= max(2, int(0.6 * considered))


def convert_quotes_to_blockquotes(line: str) -> str:
    s = line.strip()
    # Match a line that is just a quoted sentence (smart quotes or ASCII quotes)
    m = re.match(r'^[“"]([\s\S]+)[”"]$', s)
    if m:
        inner = m.group(1).strip()
        return "> " + inner
    return line


def format_file(path: Path) -> str:
    text = path.read_text(encoding='utf-8', errors='replace')
    text = text.replace('\f', '')
    lines = text.splitlines()

    # Ensure title and subtitle formatting at top
    i = 0
    # skip initial empties
    while i < len(lines) and not lines[i].strip():
        i += 1
    if i < len(lines) and lines[i].strip() == "Iron’Gaze Stonevein":
        lines[i] = "# Iron’Gaze Stonevein"
        # subtitle is next non-empty
        j = i + 1
        while j < len(lines) and not lines[j].strip():
            j += 1
        if j < len(lines) and lines[j].strip().lower().startswith("a making"):
            sub = lines[j].strip()
            lines[j] = f"*{sub}*"

    # Pass to convert quote-only lines to blockquotes
    lines = [convert_quotes_to_blockquotes(ln) for ln in lines]

    # Pass to add headings for candidate lines
    out_lines = []
    for idx, ln in enumerate(lines):
        stripped = ln.strip()
        if stripped and is_heading_candidate(ln):
            # Ensure blank line before
            if out_lines and out_lines[-1].strip():
                out_lines.append("")
            out_lines.append("## " + stripped)
            # Ensure blank line after (we'll add a blank next iteration if needed)
            out_lines.append("")
        else:
            out_lines.append(ln)

    # Collapse 3+ blank lines to at most 2
    final = []
    blanks = 0
    for ln in out_lines:
        if ln.strip() == "":
            blanks += 1
            if blanks > 2:
                continue
        else:
            blanks = 0
        final.append(ln.rstrip())

    result = "\n".join(final).rstrip() + "\n"
    return result


def main():
    if len(sys.argv) != 2:
        print("Usage: format_irongaze.py <path-to-markdown>")
        sys.exit(1)
    p = Path(sys.argv[1])
    if not p.exists():
        print(f"Not found: {p}", file=sys.stderr)
        sys.exit(2)
    formatted = format_file(p)
    p.write_text(formatted, encoding='utf-8')
    print(f"Formatted {p}")


if __name__ == '__main__':
    main()


