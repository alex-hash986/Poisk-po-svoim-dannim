import os
from dotenv import load_dotenv

# Сначала загружаем ключи!
load_dotenv()

from telegram.ext import ApplicationBuilder, MessageHandler, filters
from bot.handlers import handle_document, handle_text

if __name__ == "__main__":
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    if not token:
        print("ОШИБКА: TELEGRAM_BOT_TOKEN не найден в .env")
        exit()

    app = ApplicationBuilder().token(token).build()
    
    # Хендлеры
    app.add_handler(MessageHandler(filters.Document.ALL, handle_document))
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_text))
    
    print("--- Бот запущен и готов к работе ---")
    app.run_polling()