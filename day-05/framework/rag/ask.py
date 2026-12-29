"""Search the ingested BRD, user stories and test cases for a question.

Run:  rag\\.venv\\Scripts\\python rag\\ask.py "What alert is shown for a wrong password?"

This only searches. It prints the best-matching chunks and writes no answer:
no LLM is called and no API key is used. The question is embedded on this
computer with the same model that ingest.py used.
"""

import argparse
import sys

# Importing ingest first also keeps ChromaDB away from the project's .env.
from ingest import COLLECTION, DB_DIR

import chromadb
from chromadb.config import Settings
from chromadb.errors import NotFoundError
from chromadb.utils.embedding_functions import DefaultEmbeddingFunction


def search(question, top):
    """Return [(text, metadata, distance)], best match first."""
    client = chromadb.PersistentClient(
        path=str(DB_DIR),
        settings=Settings(_env_file=None, anonymized_telemetry=False),
    )
    try:
        collection = client.get_collection(
            COLLECTION, embedding_function=DefaultEmbeddingFunction()
        )
    except NotFoundError:
        raise SystemExit("Nothing is ingested yet. Run rag/ingest.py first.")
    found = collection.query(query_texts=[question], n_results=top)
    return list(zip(found["documents"][0], found["metadatas"][0], found["distances"][0]))


def positive(value):
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("must be 1 or more")
    return number


def main():
    parser = argparse.ArgumentParser(description="Search the ingested documents.")
    parser.add_argument("question", nargs="*", help="the question, in double quotes")
    parser.add_argument("-n", "--top", type=positive, default=5, help="chunks to show (default 5)")
    args = parser.parse_args()
    question = " ".join(args.question).strip() or input("Your question: ").strip()
    if not question:
        raise SystemExit("No question given.")

    sys.stdout.reconfigure(errors="replace")  # never fail on a console code page
    results = search(question, args.top)
    print(f"Question: {question}")
    print(f"Best {len(results)} matches (distance: lower is closer)")
    for rank, (text, meta, distance) in enumerate(results, start=1):
        # The first line of a chunk is its section, which is printed on its own.
        body = text.removeprefix(meta["section"]).strip()
        print(f"\n[{rank}] {meta['item_id'] or '(no ID)'}   distance {distance:.4f}")
        print(f"    Source:  {meta['source']}")
        print(f"    Section: {meta['section']}")
        for line in body.splitlines():
            print(f"      {line}")


if __name__ == "__main__":
    main()
