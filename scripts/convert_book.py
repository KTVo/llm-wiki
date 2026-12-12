"""Split the local Head First C# PDF into page-addressable Markdown extracts."""

import argparse
import hashlib
import json
import re
from pathlib import Path

try:
    from pypdf import PdfReader
except ImportError:
    raise SystemExit(
        r"Use .\.venv\Scripts\python.exe and install Settings/Python/requirements.txt"
    ) from None

ROOT = Path(__file__).resolve().parents[1]
BOOK_DIR = ROOT / "Wiki" / "raw" / "books" / "head-first-csharp-5e"
PDF_PATH = BOOK_DIR / "original.pdf"
MAX_PAGES = 4


def outline(reader, entries, depth=0):
    for item in entries:
        if isinstance(item, list):
            yield from outline(reader, item, depth + 1)
        else:
            index = reader.get_destination_page_number(item)
            if index is not None and index >= 0:
                yield index + 1, item.title.strip(), depth


def plan(reader):
    starts = {1: "front"}
    headings = set()
    for page, title, depth in outline(reader, reader.outline):
        if depth:
            headings.add(page)
        elif match := re.fullmatch(r"(Chapter |Unity Lab #)(\d+)", title):
            prefix = "ch" if title.startswith("Chapter") else "lab"
            starts[page] = f"{prefix}{int(match[2]):02d}"
        elif title == "Introduction":
            starts[page] = "intro"
        elif title.startswith("Thank you for reading"):
            starts[page] = "closing"
        elif title == "Index":
            starts[page] = "index"

    expected = {f"ch{i:02d}" for i in range(1, 13)}
    expected.update(f"lab{i:02d}" for i in range(1, 7))
    if not expected.issubset(starts.values()) or len(set(starts.values())) != len(starts):
        raise SystemExit("Unexpected bookmarks. Check the Head First C# edition.")

    boundaries = sorted(starts) + [len(reader.pages) + 1]
    for first, stop in zip(boundaries, boundaries[1:]):
        page = first
        while page < stop:
            # Pack short topics together, preferring a bookmark at the next start.
            limit = min(page + MAX_PAGES, stop)
            next_page = max(
                (n for n in range(page + 1, limit + 1) if n in headings or n == stop),
                default=limit,
            )
            yield starts[first], page, next_page - 1
            page = next_page


def render(reader, labels, unit, start, end):
    parts = [
        "---", "type: extract", "status: unverified", f"book: {BOOK_DIR.name}",
        f"unit: {unit}", f"pdf_start: {start}", f"pdf_end: {end}",
        f"page_labels: {json.dumps(labels[start - 1:end])}", "---",
        f"# {unit} | PDF {start}–{end}", "",
    ]
    empty = []
    for number in range(start, end + 1):
        text = reader.pages[number - 1].extract_text().strip()
        if not text:
            empty.append(number)
            text = "[No text extracted. Inspect the PDF visually.]"
        # Indent literal PDF text so Markdown syntax cannot change the document.
        parts.extend([
            f"## PDF {number} | Label {labels[number - 1]}",
            f"[[raw/books/{BOOK_DIR.name}/original.pdf#page={number}|Open PDF {number}]]",
            "", *("    " + line for line in text.splitlines()), "",
        ])
    return "\n".join(parts).encode("utf-8"), empty


def write_once(path, data):
    if path.exists():
        if path.read_bytes() != data:
            raise SystemExit(f"Existing file differs. Left untouched: {path}")
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as stream:
        stream.write(data)
    return True


def convert_book(pdf_path=PDF_PATH, output=BOOK_DIR / "extracts", unit=None, dry_run=False):
    if not pdf_path.is_file():
        raise SystemExit(f"Missing PDF: {pdf_path}")
    with pdf_path.open("rb") as stream:
        reader = PdfReader(stream)
        chunks = [row for row in plan(reader) if unit is None or row[0] == unit]
        if not chunks:
            raise SystemExit(f"Unknown unit: {unit}. Try ch01 or lab01.")
        print(f"{len(chunks)} files covering {sum(b-a+1 for _, a, b in chunks)} pages")
        if dry_run:
            for name, a, b in chunks:
                print(f"{name}/p{a:04d}-{b:04d}.md")
            return

        stream.seek(0)
        digest = hashlib.sha256()
        while block := stream.read(1024 * 1024):
            digest.update(block)
        write_once(output / "original.sha256", digest.hexdigest().encode("ascii"))
        labels = reader.page_labels
        created = 0
        empty = []
        for i, (name, start, end) in enumerate(chunks, 1):
            file = output / name / f"p{start:04d}-{end:04d}.md"
            data, missing = render(reader, labels, name, start, end)
            empty.extend(missing)
            created += write_once(file, data)
            if i == 1 or i % 20 == 0 or i == len(chunks):
                print(f"[{i}/{len(chunks)}] {name} through PDF {end}", flush=True)
        print(f"{created} created, {len(chunks) - created} unchanged in {output}")
        if empty:
            print("No text on PDF pages:", *empty)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--unit", help="Only one unit, e.g. ch01, lab01, intro or index")
    parser.add_argument("--dry-run", action="store_true", help="List planned files only")
    args = parser.parse_args()
    convert_book(unit=args.unit, dry_run=args.dry_run)
