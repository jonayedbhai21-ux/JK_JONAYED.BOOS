import os
import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
from gtts import gTTS

TELEGRAM_BOT_TOKEN = os.getenv("8912072493:AAHzCrytSI-HwWZ2F4N6VUJf93PJ6dA97p8")
GEMINI_API_KEY = os.getenv("AQ.Ab8RN6KO2v03ji4ecivoQ_Yz1IMYUE3MK4zzVtmtcvF5AMTf1w")

def ask_ai(text):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={GEMINI_API_KEY}"

    data = {
        "contents": [{
            "parts": [{"text": text}]
        }]
    }

    res = requests.post(url, json=data)

    try:
        return res.json()["candidates"][0]["content"]["parts"][0]["text"]
    except:
        return "AI error হয়েছে!"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🤖 Bot ready!")

async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    reply = ask_ai(user_text)

    tts = gTTS(reply)
    file = "reply.mp3"
    tts.save(file)

    await update.message.reply_text(reply)
    await update.message.reply_voice(voice=open(file, "rb"))

async def handle_voice(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🎤 Voice received!")

    user_text = "voice message"

    reply = ask_ai(user_text)

    tts = gTTS(reply)
    file = "reply.mp3"
    tts.save(file)

    await update.message.reply_voice(voice=open(file, "rb"))

def main():
    app = ApplicationBuilder().token(TELEGRAM_BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))
    app.add_handler(MessageHandler(filters.VOICE, handle_voice))

    print("Bot running...")
    app.run_polling()

if __name__ == "__main__":
    main()
