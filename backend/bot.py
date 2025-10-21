import os
import logging
import aiohttp
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from dotenv import load_dotenv

# Загружаем переменные окружения
load_dotenv()

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик команды /start"""
    user = update.effective_user
    welcome_text = f"""
👋 Привет, {user.first_name}!

📝 Я бот для управления заметками. Вот что я умею:

/create_note - Создать новую заметку
/my_notes - Посмотреть мои заметки  
/share_note - Поделиться заметкой
/join_note - Присоединиться к заметке

Начни с /create_note чтобы создать первую заметку!
    """
    await update.message.reply_text(welcome_text)

async def create_note(update: Update, context: ContextTypes.DEFAULT_TYPE, note_data: dict):
    """Создание заметки"""
    await update.message.reply_text(
        "📝 Введите заголовок заметки:",
        reply_markup=ReplyKeyboardMarkup([['Отмена']], one_time_keyboard=True)
    )
    context.user_data['awaiting_title'] = True

    async with aiohttp.ClientSession() as session:
        async with session.post(
            "http://localhost:8000/api/notes/telegram",
            json=note_data
        ) as response:
            return await response.json()

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработка входящих сообщений"""
    text = update.message.text
    user_data = context.user_data

    if user_data.get('awaiting_title'):
        user_data['title'] = text
        user_data['awaiting_title'] = False
        user_data['awaiting_content'] = True
        await update.message.reply_text("📄 Теперь введите содержание заметки:")
    
    elif user_data.get('awaiting_content'):
        user_data['content'] = text
        user_data['awaiting_content'] = False
        
        # Здесь будет вызов API твоего бекенда
        try:
            # TODO: Интеграция с твоим API
            note_data = {
                'title': user_data['title'],
                'content': user_data['content'],
                'telegram_username': update.effective_user.username
            }
            
            await update.message.reply_text(
                f"✅ Заметка создана!\n\n"
                f"📌 {user_data['title']}\n"
                f"📄 {user_data['content']}\n\n"
                f"Теперь можете поделиться ей через /share_note"
            )
            
        except Exception as e:
            await update.message.reply_text("❌ Ошибка при создании заметки")
        
        # Очищаем данные
        user_data.clear()

async def my_notes(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Показать заметки пользователя"""
    # TODO: Интеграция с API
    await update.message.reply_text("📋 Ваши заметки:\n\n1. Тестовая заметка\n2. Еще одна")

def main():
    """Запуск бота"""
    if not TOKEN:
        raise ValueError("TELEGRAM_BOT_TOKEN не установлен в .env")
    
    application = Application.builder().token(TOKEN).build()
    
    # Добавляем обработчики
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("create_note", create_note))
    application.add_handler(CommandHandler("my_notes", my_notes))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    print("🤖 Бот запущен...")
    application.run_polling()

if __name__ == "__main__":
    main()