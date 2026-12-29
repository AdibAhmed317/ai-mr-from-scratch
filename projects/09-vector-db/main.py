from pathlib import Path
from dotenv import load_dotenv
from google.genai import Client, errors
import chromadb

load_dotenv()
client = Client()

here = Path(__file__).parent

# Reuse the handbook from project 8
text = (here.parent / "08-file-rag" / "notes.txt").read_text(encoding="utf-8")
chunks = [c.strip() for c in text.split("\n\n") if c.strip()]


def embed(texts):
    result = client.models.embed_content(
        model="gemini-embedding-001",
        contents=texts,
    )
    return [e.values for e in result.embeddings]


# Chroma saves everything in this folder
db = chromadb.PersistentClient(path=str(here / "chroma_data"))
collection = db.get_or_create_collection(
    "handbook", metadata={"hnsw:space": "cosine"}
)

# Only embed the first time. After that, it's already saved.
if collection.count() == 0:
    print("First run, embedding and saving chunks...")
    collection.add(
        ids=[f"chunk-{i}" for i in range(len(chunks))],
        documents=chunks,
        embeddings=embed(chunks),
    )
else:
    print(f"Loaded {collection.count()} chunks from the database")

while True:
    question = input("You: ")
    question_vector = embed([question])[0]

    # Chroma does the similarity search for us
    results = collection.query(query_embeddings=[question_vector], n_results=3)
    top_chunks = results["documents"][0]

    best_score = 1 - results["distances"][0][0]

    if best_score >= 0.7:
        print(f"[shop mode] best score {best_score:.2f}")
        context = "\n\n".join(top_chunks)
        prompt = f"Answer using only this info:\n{context}\n\nQuestion: {question}"
    else:
        print(f"[chat mode] best score {best_score:.2f}")
        prompt = question

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
        )
        print("AI:", response.text)
    except errors.ServerError:
        print("AI: Google is busy, try again in a moment.")