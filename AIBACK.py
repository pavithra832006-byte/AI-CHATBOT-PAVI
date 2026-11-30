import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def get_ai_response(prompt, history=None):

    try:
        chat_history = []

        if history:
            for message in history:
                role = (
                    "user"
                    if message["role"] == "user"
                    else "model"
                )

                chat_history.append({
                    "role": role,
                    "parts": [{"text": message["content"]}]
                })

        chat = client.chats.create(
            model="gemini-3.8-flash",
            history=chat_history
        )

        response = chat.send_message(prompt)

        return response.text

    except Exception as e:
        return f"AI connection error: {e}"