import streamlit as st
import speech_recognition as sr
import pyttsx3
from openai import OpenAI

# Initialize OpenAI client
client = OpenAI(api_key="YOUR_OPENAI_API_KEY")

# Text-to-Speech setup
engine = pyttsx3.init()
engine.setProperty("rate", 170)  # speaking speed
engine.setProperty("volume", 1.0)  # volume (0.0 to 1.0)

# Function: Speak response
def speak_text(text):
    engine.say(text)
    engine.runAndWait()

# Function: Recognize voice input
def get_voice_input():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        st.write("🎤 Listening... Speak now")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
    try:
        text = recognizer.recognize_google(audio)
        return text
    except sr.UnknownValueError:
        return "Sorry, I could not understand your voice."
    except sr.RequestError:
        return "Speech recognition service error."

# Function: Get finance-related response from OpenAI
def get_finance_response(prompt):
    response = client.chat.completions.create(
        model="gpt-4o-mini",  # lightweight + finance reasoning
        messages=[
            {"role": "system", "content": "You are a helpful finance assistant. Answer only finance-related queries clearly."},
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content

# Streamlit UI
st.title("💰 Finance Chatbot with Voice & Text")
st.write("Ask me about investments, savings, stock markets, crypto, or personal finance!")

# Input options
option = st.radio("Choose input method:", ["Text", "Voice"])

if option == "Text":
    user_input = st.text_input("💬 Type your finance question:")
    if st.button("Send"):
        if user_input:
            response = get_finance_response(user_input)
            st.write("🤖 Chatbot:", response)
            speak_text(response)

elif option == "Voice":
    if st.button("🎙️ Speak"):
        voice_text = get_voice_input()
        st.write("🗣️ You said:", voice_text)
        if voice_text and "Sorry" not in voice_text:
            response = get_finance_response(voice_text)
            st.write("🤖 Chatbot:", response)
            speak_text(response)
