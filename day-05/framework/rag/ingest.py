"""Ingest the PRD, user stories and test cases from docs/ into ChromaDB.

Everything:  rag\\.venv\\Scripts\\python rag\\ingest.py all
One file:    rag\\.venv\\Scripts\\python rag\\ingest.py docs/Stories/cart.md

Paths are relative to the project folder. Without an argument, everything is
ingested. Ingesting one file never touches the chunks of the other files.

Only the Markdown files matched by SOURCES are read. Chunk IDs are derived from
the file and the item (for example TC-CRT-001), so a re-run updates chunks in
place, and chunks whose source text is gone are removed.
"""

import argparse
import os
import re
from collections import Counter
from pathlib import Path

RAG_DIR = Path(__file__).resolve().parent
DOCS_DIR = RAG_DIR.parent / "docs"
DB_DIR = RAG_DIR / "chroma_db"
COLLECTION = "product_store_docs"

# (document type, pattern inside docs/). Anything else in docs/ is skipped.
SOURCES = (
    ("prd", "BRD.md"),
    ("user_story", "Stories/*.md"),
    ("test_case", "Testcases/*.md"),
)

# ChromaDB's built-in model ignores everything after 256 tokens.
MAX_TOKENS = 256

# ChromaDB loads a .env from the current folder when it is imported. Moving to
# the database folder first keeps it away from the project's .env.
DB_DIR.mkdir(exist_ok=True)
os.chdir(DB_DIR)

import chromadb  # noqa: E402
from chromadb.config import Settings  # noqa: E402
from chromadb.utils.embedding_functions import (  # noqa: E402
    DefaultEmbeddingFunction,
    ONNXMiniLM_L6_V2,
)
from tokenizers import Tokenizer  # noqa: E402

ITEM_ID = re.compile(r"\b(?:TC-[A-Z]+|US|NFR|FR|BR)-\d+\b")
HEADING = re.compile(r"^(#{1,6})\s+(.+)$")


def find_files():
    """Return ([(type, path)], [skipped paths]), never leaving docs/."""
    root = DOCS_DIR.resolve()
    files = [
        (doc_type, path)
        for doc_type, pattern in SOURCES
        for path in sorted(DOCS_DIR.glob(pattern))
        if path.is_file() and path.resolve().is_relative_to(root)
    ]
    chosen = {path for _, path in files}
    skipped = sorted(p for p in DOCS_DIR.rglob("*") if p.is_file() and p not in chosen)
    return files, skipped


def pick_file(files, target):
    """Return the one ingestible file that target names, or stop."""
    wanted = (DOCS_DIR.parent / target).resolve()
    picked = [(doc_type, path) for doc_type, path in files if path.resolve() == wanted]
    if not picked:
        names = "\n".join(f"  {p.relative_to(DOCS_DIR.parent).as_posix()}" for _, p in files)
        raise SystemExit(f"Cannot ingest '{target}'. Use 'all' or one of:\n{names}")
    return picked


def clean(text):
    """Remove Markdown that adds tokens but no meaning."""
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"<br\s*/?>", "\n", text)
    return text.replace("**", "").strip()


def cells(row):
    row = row.strip().removeprefix("|").removesuffix("|")
    return [clean(cell) for cell in re.split(r"(?<!\\)\|", row)]


def read_sections(text):
    """Split Markdown into sections: (heading path, body lines)."""
    path, sections = [], []
    for line in text.splitlines():
        match = HEADING.match(line)
        if match:
            level = len(match[1])
            path = path[: level - 1] + [clean(match[2])]
            sections.append((path, []))
        elif line.strip():
            if not sections:
                sections.append(([], []))
            sections[-1][1].append(line.strip())
    return sections


def read_units(lines):
    """Turn body lines into units: (item ID of a table row or None, fields).

    Each table row becomes one unit that carries its column names, so it still
    makes sense when it is separated from the table.
    """
    units, i = [], 0
    while i < len(lines):
        is_table = (
            lines[i].startswith("|")
            and i + 1 < len(lines)
            and re.fullmatch(r"[|\s:-]+", lines[i + 1])
        )
        if not is_table:
            units.append((None, [("", clean(lines[i]))]))
            i += 1
            continue
        header = cells(lines[i])
        key_value = header == ["", ""] or header == ["Field", "Details"]
        i += 2
        while i < len(lines) and lines[i].startswith("|"):
            row = cells(lines[i])
            i += 1
            if key_value:
                units.append((None, [(row[0], row[1])]))
            else:
                match = ITEM_ID.match(row[0])
                units.append((match[0] if match else None, list(zip(header, row))))
    return units


def render(fields):
    """One line per unit, or a label followed by lines for multi-line values."""
    parts = []
    for label, value in fields:
        if value:
            separator = ":\n" if "\n" in value else ": "
            parts.append(f"{label}{separator}{value}" if label else value)
    return " | ".join(parts)


def pack(prefix, texts, count_tokens):
    """Join texts into as few chunks as possible, each within MAX_TOKENS."""

    def fits(body):
        return count_tokens(f"{prefix}\n{body}") <= MAX_TOKENS

    def split(text, separators=("\n", ". ", " ")):
        if fits(text) or not separators:
            return [text]
        pieces, current = [], ""
        for piece in text.split(separators[0]):
            joined = f"{current}{separators[0]}{piece}" if current else piece
            if fits(joined):
                current = joined
            else:
                if current:
                    pieces.append(current)
                current = piece
        pieces.append(current)
        return [part for p in pieces for part in split(p, separators[1:])]

    chunks, current = [], ""
    for text in (part for t in texts for part in split(t)):
        joined = f"{current}\n{text}" if current else text
        if current and not fits(joined):
            chunks.append(current)
            joined = text
        current = joined
    if current:
        chunks.append(current)
    return [f"{prefix}\n{chunk}" for chunk in chunks]


def chunk_file(doc_type, path, count_tokens):
    """Return {chunk ID: (text, metadata)} for one file."""
    source = path.relative_to(DOCS_DIR.parent).as_posix()
    sections = [
        (heads, read_units(lines))
        for heads, lines in read_sections(path.read_text(encoding="utf-8-sig"))
    ]

    # A summary table repeats items that have their own section. Attach its
    # details (story, priority, basis...) to that section instead.
    own_section = {m[0] for heads, _ in sections if heads and (m := ITEM_ID.match(heads[-1]))}
    details = {
        item: fields
        for _, units in sections
        for item, fields in units
        if item in own_section
    }

    groups = []  # (heading path, item ID, texts)
    for heads, units in sections:
        match = ITEM_ID.match(heads[-1]) if heads else None
        if match:
            fields = details.get(match[0], []), *(f for _, f in units)
            texts = [
                render([(label, v) for label, v in unit if v not in heads[-1]])
                for unit in fields
            ]
            groups.append((heads, match[0], texts))
            continue
        groups.append((heads, "", [render(f) for item, f in units if not item]))
        groups += [
            (heads, item, [render(f)])
            for item, f in units
            if item and item not in own_section
        ]

    chunks, seen = {}, Counter()
    for heads, item, texts in groups:
        prefix = " > ".join(heads) or path.stem
        key = item or re.sub(r"[^a-z0-9]+", "-", (heads or [path.stem])[-1].lower()).strip("-")
        seen[key] += 1
        if seen[key] > 1:
            key = f"{key}~{seen[key]}"
        texts = [t for t in texts if t]
        related = sorted(set(ITEM_ID.findall("\n".join(texts))) - {item})
        for part, text in enumerate(pack(prefix, texts, count_tokens), start=1):
            chunks[f"{source}::{key}::{part}"] = (
                text,
                {
                    "source": source,
                    "doc_type": doc_type,
                    "section": prefix,
                    "item_id": item,
                    "related_ids": ", ".join(related),
                    "part": part,
                },
            )
    return chunks


def make_token_counter():
    model = ONNXMiniLM_L6_V2()
    model(["warm up"])  # downloads the model on first use
    tokenizer = Tokenizer.from_str(model.tokenizer.to_str())
    tokenizer.no_truncation()
    tokenizer.no_padding()
    return lambda text: len(tokenizer.encode(text).ids)


def sync(collection, chunks, source=None):
    """Make the collection match chunks. Return what changed.

    With a source, only that file's chunks are compared, updated and removed.
    """
    where = {"source": source} if source else None
    stored = collection.get(where=where, include=["documents", "metadatas"])
    old = dict(zip(stored["ids"], zip(stored["documents"], stored["metadatas"])))
    added = [i for i in chunks if i not in old]
    updated = [i for i in chunks if i in old and old[i] != chunks[i]]
    removed = [i for i in old if i not in chunks]

    changed = added + updated
    for start in range(0, len(changed), 100):
        ids = changed[start : start + 100]
        collection.upsert(
            ids=ids,
            documents=[chunks[i][0] for i in ids],
            metadatas=[chunks[i][1] for i in ids],
        )
    if removed:
        collection.delete(ids=removed)
    return len(added), len(updated), len(chunks) - len(changed), len(removed)


def main():
    parser = argparse.ArgumentParser(description="Ingest docs/ into ChromaDB.")
    parser.add_argument(
        "target", nargs="?", default="all", help="'all' or a file, e.g. docs/Stories/cart.md"
    )
    target = parser.parse_args().target.strip()

    files, skipped = find_files()
    source = None
    if target.lower() != "all":
        files, skipped = pick_file(files, target), []
        source = files[0][1].relative_to(DOCS_DIR.parent).as_posix()
    missing = [t for t, _ in SOURCES if t not in {doc_type for doc_type, _ in files}]
    if missing and not source:
        # Stop here, or the sync would remove their chunks from the database.
        raise SystemExit(f"No files found in {DOCS_DIR} for: {', '.join(missing)}")

    count_tokens = make_token_counter()
    chunks, file_counts, chunk_counts = {}, Counter(), Counter()
    print(f"Reading from {DOCS_DIR}\n")
    for doc_type, path in files:
        file_chunks = chunk_file(doc_type, path, count_tokens)
        chunks.update(file_chunks)
        file_counts[doc_type] += 1
        chunk_counts[doc_type] += len(file_chunks)
        name = path.relative_to(DOCS_DIR).as_posix()
        print(f"  {doc_type:<11} {name:<36} {len(file_chunks):>4} chunks")
    for path in skipped:
        print(f"  skipped     {path.relative_to(DOCS_DIR).as_posix()}")

    client = chromadb.PersistentClient(
        path=str(DB_DIR),
        settings=Settings(_env_file=None, anonymized_telemetry=False),
    )
    collection = client.get_or_create_collection(
        COLLECTION,
        embedding_function=DefaultEmbeddingFunction(),
        configuration={"hnsw": {"space": "cosine"}},
    )
    added, updated, unchanged, removed = sync(collection, chunks, source)

    print("\nBy type:")
    for doc_type in file_counts:
        print(f"  {doc_type:<11} {file_counts[doc_type]:>3} files {chunk_counts[doc_type]:>5} chunks")
    print(f"\nFiles:  {len(files)}")
    print(f"Chunks: {len(chunks)}")
    print(f"Changes: {added} added, {updated} updated, {unchanged} unchanged, {removed} removed")
    print(f"Collection '{COLLECTION}' now holds {collection.count()} chunks")


if __name__ == "__main__":
    main()
