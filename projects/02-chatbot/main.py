from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()

chat = client.chats.create(model='gemini-3.5-flash-lite')

while True: 
    user_input = input('You: ')
    response = chat.send_message(user_input)
    
    print('AI: ',response.text)
