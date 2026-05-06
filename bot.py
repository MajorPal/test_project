import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Настройка логирования
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text('Привет! Я твой первый бот!')

if __name__ == '__main__':
    application = Application.builder().token("YOUR_TOKEN").build()
    
    application.add_handler(CommandHandler("start", start))
    
    application.run_polling()
