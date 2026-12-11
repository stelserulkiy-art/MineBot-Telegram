import os
from fastapi import FastAPI

app = FastAPI(title="MineBot Telegram API")

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = os.getenv("ADMIN_ID")

@app.get("/")
async def home():
    return {
        "status": "online",
        "name": "MineBot Telegram API"
    }

@app.get("/health")
async def health():
    return {"ok": True}

@app.get("/api/status")
async def bot_status():
    return {
        "bot": "MineBot",
        "status": "waiting",
        "game_bot": "unknown"
    }
