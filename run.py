from telegram.ext import Updater, CommandHandler, MessageHandler, Filters
from bot.config.config import BOT_TOKEN
from bot.handlers import start_command, echo_message, contact_handler

def main():
    if not BOT_TOKEN:
        print("XATO: Token topilmadi!")
        return

    updater = Updater(BOT_TOKEN, use_context=True)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start_command))
    dp.add_handler(MessageHandler(Filters.contact, contact_handler))
    dp.add_handler(MessageHandler(Filters.text & ~Filters.command, echo_message))

    print("Bot ishga tushdi...")
    updater.start_polling()
    updater.idle()

if __name__ == '__main__':
    main()