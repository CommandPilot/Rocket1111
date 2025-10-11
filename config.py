from pyrogram import Client

api_id = int(input("Enter API_ID: "))
api_hash = input("Enter API_HASH: ")
bot_token = input("Enter BOT_TOKEN: ")

app = Client("StarkBot", api_id=api_id, api_hash=api_hash, bot_token=bot_token)
app.start()
print("✅ New session created successfully!")
app.stop()

