
import os
import streamlit as st
from groq import Groq

# EASY SETTINGS: Change these whenever you want
APP_TITLE = "My AI Assistant"
MODEL = "openai/gpt-oss-20b"

# Page settings
st.set_page_config(
    page_title=APP_TITLE,
    page_icon="🤖"
)

st.title(APP_TITLE)
st.write("Your simple AI assistant. Choose a task and enter your text.")

# Choose what the AI should do
task = st.selectbox(
    "Choose a task:",
    ["Summarize", "Translate", "Write"]
)

# Text box
user_text = st.text_area(
    "Enter your text:",
    height=180,
    placeholder="Type or paste your text here..."
)

# Go button
if st.button("Go"):
    if not user_text.strip():
        st.warning("Please enter some text first.")

    else:
        # Get the secret API key
        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            st.error(
                "The AI key is missing. Please add GROQ_API_KEY "
                "in your Render settings."
            )

        else:
            # Give the AI its instructions
            prompts = {
                "Summarize": (
                    "Summarize the following text in simple English. "
                    "Keep the important points."
                ),
                "Translate": (
                    "Translate the following text into Hindi. "
                    "Keep the meaning clear and natural."
                ),
                "Write": (
                    "Write a short, clear and professional email or "
                    "message based on the following text."
                )
            }

            with st.spinner("AI is thinking..."):
                try:
                    client = Groq(api_key=api_key)

                    response = client.chat.completions.create(
                        model=MODEL,
                        messages=[
                            {
                                "role": "system",
                                "content": prompts[task]
                            },
                            {
                                "role": "user",
                                "content": user_text
                            }
                        ],
                        temperature=0.7
                    )

                    answer = response.choices[0].message.content

                    st.subheader("AI Answer")
                    st.write(answer)

                except Exception:
                    st.error(
                        "Sorry, something went wrong. "
                        "Please try again in a moment."
                    )
