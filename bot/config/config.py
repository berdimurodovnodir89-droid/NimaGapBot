import os
from dotenv import load_dotenv

# .env faylini loyiha ildizidan qidiradi
load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")