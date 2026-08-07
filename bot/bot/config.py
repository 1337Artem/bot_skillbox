import os
from dotenv import load_dotenv

load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
BOT_API_URL = os.getenv("BOT_API_URL", "http://fastapi:8000")
BOT_TOKEN = os.getenv("BOT_TOKEN")