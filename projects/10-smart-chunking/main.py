from pathlib import Path

here = Path(__file__).parent
text = (here.parent / "08-file-rag" / "notes.txt").read_text(encoding="utf-8")


def chunk_by_size(text, size=300, overlap=50):
    chunks = []
    start = 0
    while start < len(text):
        end = start + size
        chunks.append(text[start:end])
        start = end - overlap
    return chunks


chunks = chunk_by_size(text)

print(f"Made {len(chunks)} chunks\n")
for i, chunk in enumerate(chunks[:3]):
    print(f"--- chunk {i} ---")
    print(chunk)
    print()