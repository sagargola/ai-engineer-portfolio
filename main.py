import os
from openai import OpenAI
from dotenv import load_dotenv

# 1. Load the secret API key from the .env file
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

messages = []

while True:
    user_input = input("You: ")
    
    messages.append({"role": "user", "content": user_input})
    
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages
    )
    
    reply = response.choices[0].message.content
    print("AI:", reply)
    
    messages.append({"role": "assistant", "content": reply})

# 3. Print the result
print(response.choices[0].message.content)
