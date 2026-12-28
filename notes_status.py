#!/usr/bin/env python3
"""Count the Markdown notes in a folder by their frontmatter status."""
import collections, pathlib, re, sys

def status(path):
    text = path.read_text(encoding="utf-8", errors="replace")
    head = re.match(r"---\r?\n(.*?)\r?\n---", text, re.S)
    found = head and re.search(r"^status:[ \t]*(\S.*?)[ \t]*\r?$", head[1], re.M)
    return found[1].strip("\"'") if found else "(none)"

def main():
    if len(sys.argv) != 2:
        sys.exit("usage: notes_status.py <folder>")
    folder = pathlib.Path(sys.argv[1])
    if not folder.is_dir():
        print(f"not a folder: {folder}", file=sys.stderr)
        sys.exit(2)
    counts = collections.Counter(status(p) for p in folder.rglob("*.md") if p.is_file())
    for name, count in sorted(counts.items()):
        print(f"{name}: {count}")

if __name__ == "__main__":
    main()
