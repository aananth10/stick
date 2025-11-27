import google.generativeai as genai
import os
import json
from dotenv import load_dotenv

# Load API key
ENV_PATH = os.path.join(os.path.dirname(__file__), ".env")
load_dotenv(ENV_PATH)

API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise ValueError("GEMINI_API_KEY missing in .env")

genai.configure(api_key=API_KEY)

def generate_notes_and_relationships(text: str):
    """
    Generates structured sticky notes and relationships using Gemini.
    """

    prompt = f"""
You are an AI that generates sticky notes for a whiteboard.

Return ONLY valid JSON using this format:

{{
  "notes": [
    {{
      "id": "n1",
      "title": "Short title",
      "content": "Description",
      "color": "#FFEB3B",
      "x": 100,
      "y": 150
    }}
  ],
  "relationships": [
    {{
      "fromId": "n1",
      "toId": "n2",
      "type": "RELATES_TO",
      "label": "why connected"
    }}
  ]
}}

Generate notes from this description:
{text}
"""

    model = genai.GenerativeModel("gemini-pro")
    response = model.generate_content(prompt)

    raw = response.text.strip()

    try:
        return json.loads(raw)
    except Exception:
        print("\n⚠ Gemini returned invalid JSON:\n", raw, "\n")
        raise ValueError("Invalid JSON from LLM")
