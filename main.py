from datetime import date
import threading
import time

import telebot
from telebot import types
from apscheduler.schedulers.background import BackgroundScheduler
from zoneinfo import ZoneInfo

from app.config import *
from app.messages import (
    generate_message,
    miss_message,
    TEMPLATES_BRIDE,
    TEMPLATES_GROOM
)

bot = telebot.TeleBot(BOT_TOKEN)

def days_left():
    return (MEETING_DATE - date.today()).days

def daily_send():
    d = days_left()
    bot.send_message(
        BRIDE_ID,
        generate_message(d, BRIDE_NAME, TEMPLATES_BRIDE)
    )
    bot.send_message(
        GROOM_ID,
        generate_message(d, GROOM_NAME, TEMPLATES_GROOM)
    )

def main_keyboard():
    kb = types.InlineKeyboardMarkup()
    kb.add(types.InlineKeyboardButton(
        "💌 Сколько осталось до встречи?",
        callback_data="days"
    ))
    kb.add(types.InlineKeyboardButton(
        "❤️ Я скучаю",
        callback_data="miss"
    ))
    return kb

@bot.message_handler(commands=["start", "status"])
def status(message):
    d = days_left()
    if message.chat.id == BRIDE_ID:
        text = generate_message(d, BRIDE_NAME, TEMPLATES_BRIDE)
    else:
        text = generate_message(d, GROOM_NAME, TEMPLATES_GROOM)

    bot.send_message(message.chat.id, text, reply_markup=main_keyboard())

@bot.callback_query_handler(func=lambda call: call.data == "days")
def callback_days(call):
    d = days_left()
    if call.message.chat.id == BRIDE_ID:
        text = generate_message(d, BRIDE_NAME, TEMPLATES_BRIDE)
    else:
        text = generate_message(d, GROOM_NAME, TEMPLATES_GROOM)

    bot.send_message(call.message.chat.id, text, reply_markup=main_keyboard())
    bot.answer_callback_query(call.id)

@bot.callback_query_handler(func=lambda call: call.data == "miss")
def callback_miss(call):
    if call.message.chat.id == BRIDE_ID:
        text = miss_message(BRIDE_NAME)
    else:
        text = miss_message(GROOM_NAME)

    bot.send_message(call.message.chat.id, text)
    bot.answer_callback_query(call.id)

def scheduler_thread():
    sched = BackgroundScheduler(timezone=ZoneInfo("UTC"))
    sched.add_job(
        daily_send,
        "cron",
        hour=SEND_HOUR,
        minute=SEND_MINUTE
    )
    sched.start()
    while True:
        time.sleep(60)

if __name__ == "__main__":
    threading.Thread(target=scheduler_thread, daemon=True).start()
    bot.infinity_polling()
