import os

class Config:
    API_ID = int(os.getenv("API_ID"))
    API_HASH = os.getenv("API_HASH")
    BOT_TOKEN = os.getenv("BOT_TOKEN")
    AUTH_USERS = os.getenv("AUTH_USERS", "1209809834")  # 👈 यह जोड़ना जरूरी है
