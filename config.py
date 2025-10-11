import os

class Config:
    api_id = int(os.getenv("API_ID"))
    api_hash = os.getenv("API_HASH")
    bot_token = os.getenv("BOT_TOKEN")

    # 👇 add this line
    AUTH_USERS = os.getenv("AUTH_USERS", "1209809834")
    


