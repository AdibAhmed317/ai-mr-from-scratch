from dotenv import load_dotenv
from google.genai import Client, types
from pydantic import BaseModel

load_dotenv()
client = Client()

class Movie(BaseModel):
    title: str
    year: int
    genre: str

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Recommend one sci-fi movie",
    config=types.GenerateContentConfig(
        response_mime_type='application/json',
        response_schema=Movie
    )
)

movie = response.parsed
print(movie.title, movie.year, movie.genre)