import os
from dotenv import load_dotenv

load_dotenv()

# For openAI API calls
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Speech recognition language (Google STT in SpeechRecognition)
LANGUAGE = "en-US"

# Assistant model
MODEL_NAME = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

TEMPERATURE = 0.7

if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY not found. Put it in a .env file.")
