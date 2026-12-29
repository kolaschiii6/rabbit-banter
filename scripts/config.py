import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
TEWI_TELEGRAM_TOKEN = os.getenv("TEWI_TELEGRAM_TOKEN")
REISEN_TELEGRAM_TOKEN = os.getenv("REISEN_TELEGRAM_TOKEN")
CHANNEL_ID = os.getenv("CHANNEL_ID")
BOT_LOCALE = os.getenv("BOT_LOCALE", "en").strip() or "en"
