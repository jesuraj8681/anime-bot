import streamlit as st
from google import genai
import os

API_KEY = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=API_KEY)

st.title("Anime Recommendation Bot")

user = st.text_input("Enter what do you want:")

if user:
    prompt = f"""
    You are AnimeBot.
    Recommend anime based on user preferences.
    Give rating, genre, and short summary.

    User: {user}
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    st.write(response.text)