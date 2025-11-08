import os
from fastapi import FastAPI, Request
from telegram import Update
from telegram.ext import Application

app = FastAPI()

BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    @app.get("/")
    def home():
        return {"error": "BOT_TOKEN not configured"}
else:
    application = Application.builder().token(BOT_TOKEN).build()

    @app.get("/")
    def home():
        return {"status": "bot running"}

    @app.post("/")
    async def webhook(request: Request):
        data = await request.json()
        update = Update.de_json(data, application.bot)
        await application.initialize()
        await application.process_update(update)
        return {"ok": True}
