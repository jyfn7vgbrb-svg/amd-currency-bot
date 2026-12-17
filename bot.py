"""Telegram bot that shows the current AMD exchange rates for USD, EUR and RUB."""

import logging
import os
from pathlib import Path

from dotenv import load_dotenv
from telebot import TeleBot
from telebot.types import KeyboardButton, ReplyKeyboardMarkup

from rate_parser import CURRENCY_COLUMNS, RateParseError, get_rates

load_dotenv()
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

TOKEN = os.getenv("TOKEN")
if not TOKEN:
    raise SystemExit("TOKEN is not set. Copy .env.example to .env and add your bot token.")

BANNER = Path(__file__).parent / "assets" / "banner.png"
CURRENCIES = list(CURRENCY_COLUMNS)

bot = TeleBot(token=TOKEN)


def currency_keyboard():
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(*(KeyboardButton(code) for code in CURRENCIES))
    return markup


@bot.message_handler(commands=["start"])
def start_bot(message):
    if BANNER.exists():
        with BANNER.open("rb") as photo:
            bot.send_photo(message.chat.id, photo)
    bot.send_message(
        message.chat.id,
        "Բարի գալուստ։ Ընտրեք արժույթը 👇",
        reply_markup=currency_keyboard(),
    )


@bot.message_handler(func=lambda message: message.text in CURRENCIES)
def currency_handler(message):
    code = message.text
    try:
        rate = get_rates()[code]
    except RateParseError as ex:
        logging.warning("Could not fetch rates: %s", ex)
        bot.send_message(message.chat.id, "Կուրսը հիմա հասանելի չէ, փորձեք մի փոքր ուշ։")
        return

    bot.send_message(message.chat.id, f"Դուք ընտրեցիք {code}\nԿուրսը՝ {rate} ֏")


if __name__ == "__main__":
    logging.info("Bot started")
    bot.infinity_polling()
