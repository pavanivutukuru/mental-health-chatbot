from google import genai
from backend.config import GEMINI_API_KEY
from backend.prompts import SYSTEM_PROMPT

client = genai.Client(api_key=GEMINI_API_KEY)

def generate_response(history, user_input):

    messages = SYSTEM_PROMPT + "\n"

    for msg in history:
        messages += f"{msg['role']}: {msg['content']}\n"

    messages += f"user: {user_input}"

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages
    )

    return response.text