import os
import re
from pathlib import Path

POLICY_DIR = Path("data/company_policy")


def load_documents(folder_path: Path = POLICY_DIR) -> list[dict]:
    """Read all .txt files, handle missing/empty files, and print a summary."""
    documents = []
    if not folder_path.exists():
        print(f"Error: Folder '{folder_path}' not found.")
        return documents

    print(f"{'Document':<30} {'Characters':>10}")
    print("-" * 42)

    for file_path in sorted(folder_path.glob("*.txt")):
        try:
            content = file_path.read_text(encoding="utf-8")
        except Exception as e:
            print(f"Could not read {file_path.name}: {e}")
            continue

        if not content.strip():
            print(f"{file_path.name:<30} {'EMPTY (skipped)':>10}")
            continue

        print(f"{file_path.name:<30} {len(content):>10,}")
        documents.append({"filename": file_path.name, "content": content})

    return documents


def clean_text(text: str) -> str:
    """Normalize whitespace while preserving headings, bullets, and currency symbols."""
    if not text or not text.strip():
        return ""
    text = text.replace("\r\n", "\n")
    text = re.sub(r"[ \t]+", " ", text)        # collapse extra spaces/tabs
    text = re.sub(r"\n{3,}", "\n\n", text)     # keep paragraph breaks, drop huge gaps
    return text.strip()


def build_metadata(filename: str) -> dict:
    """Attach source, policy_type, and country metadata to a document."""
    name = filename.lower()
    if "india" in name:
        country = "India"
    elif "us" in name:
        country = "US"
    else:
        country = "Global"

    if "airport" in name:
        policy_type = "airport"
    elif "eligibility" in name:
        policy_type = "eligibility"
    elif "expense" in name:
        policy_type = "expense"
    elif "cancellation" in name:
        policy_type = "cancellation"
    elif "approval" in name:
        policy_type = "approval"
    else:
        policy_type = "travel"

    return {
        "source": filename,
        "policy_type": policy_type,
        "country": country,
    }


def chunk_text(text: str, chunk_size: int = 400, chunk_overlap: int = 50) -> list[str]:
    """Split text into overlapping chunks of roughly chunk_size characters."""
    if not text:
        return []
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end].strip())
        start += chunk_size - chunk_overlap
    return chunks


def process_policies(chunk_size: int = 400, chunk_overlap: int = 50) -> list[dict]:
    """Run the full Day 1 ingestion pipeline and return chunked records with metadata."""
    raw_docs = load_documents()
    all_chunks = []

    for doc in raw_docs:
        cleaned = clean_text(doc["content"])
        meta = build_metadata(doc["filename"])
        chunks = chunk_text(cleaned, chunk_size=chunk_size, chunk_overlap=chunk_overlap)

        for idx, chunk in enumerate(chunks):
            all_chunks.append({
                "chunk_id": f"{doc['filename']}_chunk_{idx}",
                "text": chunk,
                "metadata": meta,
            })

    print(f"\nTotal chunks created: {len(all_chunks)} (size={chunk_size}, overlap={chunk_overlap})")
    return all_chunks


if __name__ == "__main__":
    chunks = process_policies(chunk_size=400, chunk_overlap=50)
    if chunks:
        print("\nSample Chunk:")
        print(chunks[0])