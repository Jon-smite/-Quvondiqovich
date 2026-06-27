import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise RuntimeError("BOT_TOKEN не найден в переменных окружения. Пожалуйста, убедитесь, что вы создали файл .env и добавили туда BOT_TOKEN.")

async def start_bot(Update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = Update.effective_user
    await context.bot.send_message(chat_id=Update.effective_chat.id, text=f"Привет, {user.first_name}! Я ваш бот. Чем могу помочь? если есть вопросы, напиши /help для списка команд")


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "/start — приветствие\n/help — справка\n/echo <текст> — бот повторит текст (пример)"
    )

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if context.args:
        await update.message.reply_text(" ".join(context.args))
    else:
        await update.message.reply_text("Пошли текст после /echo")

def main():
    application = ApplicationBuilder().token(TOKEN).build()

    application.add_handler(CommandHandler("start", start_bot))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("echo", echo))

    print("Бот запущен...")
    application.run_polling()

if __name__ == "__main__":
    main()
