import math
from pathlib import Path
from dotenv import load_dotenv
from google.genai import Client

load_dotenv()
client = Client()

# Step 1: read the file and split it into chunks at blank lines
text = Path(__file__).parent.joinpath("notes.txt").read_text(encoding="utf-8")
chunks = [c.strip() for c in text.split("\n\n") if c.strip()]
print(f"Loaded {len(chunks)} chunks")


def embed(texts):
    result = client.models.embed_content(
        model="gemini-embedding-001",
        contents=texts,
    )
    return [e.values for e in result.embeddings]


def similarity(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    size_a = math.sqrt(sum(x * x for x in a))
    size_b = math.sqrt(sum(x * x for x in b))
    return dot / (size_a * size_b)


# Step 2: embed every chunk once
chunk_vectors = embed(chunks)

while True:
    question = input("You: ")
    question_vector = embed([question])[0]

    # Step 3: score every chunk, keep the top 3
    scored = [(similarity(question_vector, v), c) for v, c in zip(chunk_vectors, chunks)]
    scored.sort(reverse=True)
    top = scored[:3]
    best_score = top[0][0]

    if best_score >= 0.7:
        # Route 1: about the shop, use the chunks
        print(f"[shop mode] best score {best_score:.2f}")
        context = "\n\n".join(chunk for _, chunk in top)
        prompt = f"Answer using only this info:\n{context}\n\nQuestion: {question}"
    else:
        # Route 2: general chat, no chunks
        print(f"[chat mode] best score {best_score:.2f}")
        prompt = question    

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )
    print("AI:", response.text)