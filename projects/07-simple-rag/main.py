import math
from dotenv import load_dotenv
from google.genai import Client

load_dotenv()
client = Client()

# documents converted into tiny chunks
chunks = [
    "Adib's shop opens at 9am and closes at 8pm.",
    "The shop is closed every Friday.",
    "Delivery is free for orders over 1000 taka.",
    "Returns are accepted within 7 days with a receipt.",
]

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

# Step 1: embed every chunk once
chunk_vectors = embed(chunks)

while True:
    question = input("You: ")

    # Step 2: embed the question
    question_vector = embed([question])[0]

    # Step 3: find the closest chunk
    scores = [similarity(question_vector, v) for v in chunk_vectors]
    best = chunks[scores.index(max(scores))]
    print("[found]", best)

    # Step 4: give that chunk to the chat model
    prompt = f"Answer using only this info:\n{best}\n\nQuestion: {question}"
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )
    print("AI:", response.text)