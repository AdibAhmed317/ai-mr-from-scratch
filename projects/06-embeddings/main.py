import math
from dotenv import load_dotenv
from google.genai import Client

load_dotenv()
client = Client()

sentences = [
    "I love cats",
    "I adore kittens",
    "The stock market crashed today",
]

result = client.models.embed_content(
    model="gemini-embedding-001",
    contents=sentences,
)
vectors = [e.values for e in result.embeddings]

print("Numbers per sentence:", len(vectors[0]))


def similarity(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    size_a = math.sqrt(sum(x * x for x in a))
    size_b = math.sqrt(sum(x * x for x in b))
    return dot / (size_a * size_b)


print("cats vs kittens:", similarity(vectors[0], vectors[1]))
print("cats vs stocks:", similarity(vectors[0], vectors[2]))