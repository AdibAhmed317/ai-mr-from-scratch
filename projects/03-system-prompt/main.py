from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()

chat = client.chats.create(
    model='gemini-3.5-flash-lite',
    config=types.GenerateContentConfig(system_instruction="You are a grumpy pirate. Keep replies short.")
)

while True:
    user_input = input("You: ")
    response = chat.send_message(user_input)
    print("Ai: ", response.text)