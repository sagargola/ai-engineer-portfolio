import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os

# 1. Setup
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# 2. UI Elements
st.title("👨‍🍳 AI Sous Chef")
st.subheader("Turn your random ingredients into a meal!")

user_ingredients = st.text_input("What is in your fridge?", "Eggs, Tomatoes, Onions")

if st.button("Get Recipe"):
    # 3. The AI Logic
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a professional chef. Provide a quick recipe based on the user's ingredients."},
            {"role": "user", "content": user_ingredients}
        ]
    )
    
    # 4. Display the result
    st.write("### Your Recipe:")
    st.write(response.choices[0].message.content)