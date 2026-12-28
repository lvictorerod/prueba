#!/usr/bin/env python3
"""Count the Markdown notes in a folder by their frontmatter status."""
import argparse, collections, pathlib, re, sys

def field(head, key):
    found = re.search(rf"^{key}:[ \t]*(\S.*?)[ \t]*\r?$", head, re.M)
    return found[1].strip("\"'") if found else None

def frontmatter(path):
    text = path.read_text(encoding="utf-8", errors="replace")
    head = re.match(r"---\r?\n(.*?)^---", text, re.S | re.M)
    return head[1] if head else ""

def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("folder")
    parser.add_argument("--type", metavar="value", help="count only notes of this frontmatter type")
    args = parser.parse_args()
    folder = pathlib.Path(args.folder)
    if not folder.is_dir():
        print(f"not a folder: {folder}", file=sys.stderr)
        sys.exit(2)
    heads = (frontmatter(p) for p in folder.rglob("*.md") if p.is_file())
    statuses = (field(h, "status") for h in heads
                if args.type is None or field(h, "type") == args.type)
    counts = collections.Counter("(none)" if v is None else v for v in statuses)
    for name, count in sorted(counts.items()):
        print(f"{name}: {count}")

if __name__ == "__main__":
    main()
