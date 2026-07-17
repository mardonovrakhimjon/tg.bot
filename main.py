import time
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters
from settings import settings

from handlers import start, echo_text, echo_photo, main_menu, products_menu, echo_sticker, products_menu

def main():
    updater = Updater(token=settings.TOKEN, use_context=True)
    dispatcher = updater.dispatcher

    dispatcher.add_handler(CommandHandler("start", start))
    
    dispatcher.add_handler(MessageHandler(Filters.regex("^Bosh Sahifa$"), main_menu))
    
    dispatcher.add_handler(MessageHandler(Filters.regex("^Mahsulotlar$"), products_menu))

    dispatcher.add_handler(MessageHandler(Filters.regex("^⬅️ Ortga$"), start))
    
    dispatcher.add_handler(MessageHandler(Filters.text & ~Filters.command, echo_text))
    dispatcher.add_handler(MessageHandler(Filters.photo, echo_photo))
    dispatcher.add_handler(MessageHandler(Filters.sticker, echo_sticker))




    print("Bot muvaffaqiyatli ishga tushdi...")
    updater.start_polling()
    updater.idle()
    time.sleep(1)

if __name__ == '__main__':
    main()
