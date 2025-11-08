import telebot
from telebot import types
import os

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "@Alamgir1ali")
EASYPAY_NUMBER = os.getenv("EASYPAY_NUMBER", "03450730557 (Mohammad Alamgir)")

bot = telebot.TeleBot(BOT_TOKEN)

plans = {
    "Rs.50 Plan": "Earn Rs.5 daily",
    "Rs.100 Plan": "Earn Rs.15 daily",
    "Rs.200 Plan": "Earn Rs.40 daily"
}

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("💰 Plans", "💳 Deposit", "💸 Withdraw", "👥 Refer")
    bot.send_message(message.chat.id,
        f"👋 Welcome {message.from_user.first_name}!\n\nSelect an option below:",
        reply_markup=markup)

@bot.message_handler(func=lambda m: m.text == "💰 Plans")
def show_plans(message):
    text = "📋 *Available Plans:*\n\n"
    for p, d in plans.items():
        text += f"💠 {p} → {d}\n"
    bot.send_message(message.chat.id, text, parse_mode="Markdown")

@bot.message_handler(func=lambda m: m.text == "💳 Deposit")
def deposit(message):
    bot.send_message(message.chat.id,
        f"💵 Send payment via Easypaisa to:\n`{EASYPAY_NUMBER}`\n\n"
        f"After payment, send screenshot to {ADMIN_USERNAME}.",
        parse_mode="Markdown")

@bot.message_handler(func=lambda m: m.text == "💸 Withdraw")
def withdraw(message):
    bot.send_message(message.chat.id,
        f"💸 Withdraw manually via JazzCash.\nSend your number & amount to {ADMIN_USERNAME}.",
        parse_mode="Markdown")

@bot.message_handler(func=lambda m: m.text == "👥 Refer")
def refer(message):
    link = f"https://t.me/{bot.get_me().username}?start={message.from_user.id}"
    bot.send_message(message.chat.id,
        f"👥 *Referral Program:*\n\nInvite friends using this link:\n{link}\n\nEarn when they deposit!",
        parse_mode="Markdown")

print("🤖 Bot running...")
bot.polling()
# --- keep alive server for Render ---
from flask import Flask
import threading

app = Flask('')

@app.route('/')
def home():
    return "Bot is running!"

def run():
    app.run(host='0.0.0.0', port=8080)

threading.Thread(target=run).start()
# ------------------------------------
