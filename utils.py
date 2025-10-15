import os
from dotenv import load_dotenv

load_dotenv()

WAZZUP_API_TOKEN = os.getenv("WAZZUP_API_TOKEN")
WAZZUP_CHANNEL_ID = os.getenv("WAZZUP_CHANNEL_ID")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

API_URL = os.getenv("API_URL")
MEDIA_URL = os.getenv("MEDIA_URL")
ID_INSTANCE = os.getenv("ID_INSTANCE")
API_TOKEN_INSTANCE = os.getenv("API_TOKEN_INSTANCE")
