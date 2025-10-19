import streamlit as st
from gtts import gTTS
import os
from io import BytesIO
from time import sleep

# --- Page setup ---
st.set_page_config(page_title="AI Voice Agent Demo", page_icon="🎙️", layout="centered")
st.title("🎙️ AI Voice Agent Demo (Indian Accent)")
st.write("A friendly and human-like conversation between you and the AI voice agent.")

# --- Conversation text ---
conversation = [
    ("You", "Hello there!"),
    ("AI", "Hi! Good to hear from you. How are you doing today?"),
    ("You", "I'm doing fine, thank you. How about you?"),
    ("AI", "I'm doing great too, thanks for asking! Just here to assist you."),
    ("You", "That’s nice. You sound very natural."),
    ("AI", "Thank you! I try to sound as human as possible."),
    ("You", "Okay, talk to you soon."),
    ("AI", "Sure! Have a wonderful day ahead.")
]

# --- Button to play demo ---
if st.button("▶️ Start Conversation"):
    for speaker, line in conversation:
        with st.chat_message(speaker):
            st.markdown(f"**{speaker}:** {line}")

            if speaker == "AI":
                # Convert text to speech
                tts = gTTS(text=line, lang='en', tld='co.in')  # Indian English accent
                voice_bytes = BytesIO()
                tts.write_to_fp(voice_bytes)
                voice_bytes.seek(0)

                # Play in Streamlit
                st.audio(voice_bytes, format='audio/mp3')
                sleep(1.2)
            else:
                sleep(1.2)

st.info("💡 Tip: You can re-run the app to replay the demo or modify the text above.")
