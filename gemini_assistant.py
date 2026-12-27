import streamlit as st
import time
from google import genai
from google.genai import errors


def ask_gemini(question, language):
    client = genai.Client(
        api_key=st.secrets["GEMINI_API_KEY"]
    )

    language_instruction = (
        "Answer in Afaan Oromoo."
        if language == "Afaan Oromoo"
        else "أجب باللغة العربية."
    )

    prompt = f"""
You are NUURUL-YAQIIN ISLAMIC AI,
an educational assistant specializing in Islamic knowledge.

{language_instruction}

Rules:
- Give clear, respectful and educational answers.
- Use the Quran and authentic Hadith carefully.
- Never invent Quran verses or Hadith.
- Do not invent scholarly quotations or references.
- Mention differences of scholarly opinion when relevant.
- If uncertain, say so honestly.
- Do not issue definitive personal fatwas.
- Explain difficult Islamic concepts simply.

Student question:
{question}
"""

    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt,
                config={"max_output_tokens": 1024}
            )
            return response.text or "Deebiin hin argamne."

        except errors.APIError as e:
            if e.code == 503 and attempt < 2:
                time.sleep(3 * (attempt + 1))
                continue
            raise

    return "Yeroo ammaa deebii argachuun hin danda'amne."
