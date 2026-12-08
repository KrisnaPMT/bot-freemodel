import os, threading, requests
from flask import Flask
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN")
FM_KEY = os.environ.get("FM_KEY")
MODEL = "deepseek-v4.1-flash-1017"

app_web = Flask(__name__)
@app_web.route('/')
def home():
    return "Bot FreeModel jalan!"

def tanya_fm(prompt):
    url = "https://freemodel.in/v1/chat/completions"
    headers = {"Authorization": f"Bearer {FM_KEY}", "Content-Type": "application/json"}
    data = {"model": MODEL, "messages": [{"role": "system", "content": "Kamu adalah bot Telegram serbaguna, jawab singkat, santai, bahasa Indonesia gaul."}, {"role": "user", "content": prompt}], "max_tokens": 1000}
    r = requests.post(url, headers=headers, json=data, timeout=120)
    return r.json()["choices"][0]["message"]["content"]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Halo! Bot FreeModel jalan 24 jam! Coba /ai halo")

async def ai(update, context):
    q = " ".join(context.args)
    if not q: return await update.message.reply_text("Caranya: /ai kenapa langit biru?")
    await update.message.reply_text("Mikiiir dulu...")
    await update.message.reply_text(tanya_fm(q))

async def auto_chat(update, context):
    await update.message.reply_text(tanya_fm(update.message.text))

def run_bot():
    app = Application.builder().token(TELEGRAM_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("ai", ai))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, auto_chat))
    print("Bot jalan...")
    app.run_polling()

if __name__ == "__main__":
    threading.Thread(target=run_bot).start()
    port = int(os.environ.get("PORT", 10000))
    app_web.run(host="0.0.0.0", port=port)
