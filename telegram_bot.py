import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

TOKEN = "5670428050:AAGZd3NyPGYq-_bPxhIyH1q6F6Iia70Ap3g"  # Remember to get a new token!

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    await update.message.reply_text(
        f'مرحباً {user.first_name}! 👋\n\n'
        'يمكنك التواصل معنا من خلال هذا البوت.\n\n'
        f'Hello {user.first_name}! You can contact us using this bot.'
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📋 الأوامر المتاحة:\n"
        "/start - بدء المحادثة\n"
        "/help - المساعدة"
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "شكراً لرسالتك! 🙏\n"
        "سنرد عليك قريباً.\n\n"
        "Thank you for your message!\n"
        "We'll reply soon."
    )

def main():
    application = Application.builder().token(TOKEN).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    logger.info("Bot is starting...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()