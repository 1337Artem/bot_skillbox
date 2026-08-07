import telebot
from .config import TELEGRAM_BOT_TOKEN
from .handlers import start, habits

bot = telebot.TeleBot(TELEGRAM_BOT_TOKEN)

start.register(bot)
habits.register(bot)

if __name__ == "__main__":
    bot.infinity_polling()