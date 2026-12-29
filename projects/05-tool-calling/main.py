from dotenv import load_dotenv
from google.genai import Client, types

from tools import get_weather, add_numbers, get_time

load_dotenv()
client = Client()

while True:
    response = client.models.generate_content(
        model='gemini-3.5-flash-lite',
        contents=input('You: '),
        config=types.GenerateContentConfig(
            tools=[get_weather, add_numbers, get_time]
        )
    )
    print("Ai: ", response.text)