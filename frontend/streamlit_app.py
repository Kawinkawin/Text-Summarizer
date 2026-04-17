import streamlit as st
import requests

st.set_page_config(page_title="Text Summarizer", page_icon="✍️", layout="centered")

st.title("📝 Text Summarizer App")
st.write("Paste a long article or text below, and get a summarized version!")

# Input text
user_input = st.text_area("Enter your text here:", height=250)

if st.button("Summarize"):
    if user_input.strip():
        try:
            response = requests.post(
                "http://127.0.0.1:5000/summarize",
                json={"text": user_input}
            )
            if response.status_code == 200:
                result = response.json()
                st.subheader("🔹 Summary:")
                st.success(result["summary"])
            else:
                st.error("Error: " + response.text)
        except Exception as e:
            st.error(f"Backend not running: {e}")
    else:
        st.warning("⚠️ Please enter some text first.")
