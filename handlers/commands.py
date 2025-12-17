"""
Обработчики команд бота
"""
from telegram import Update
from telegram.ext import ContextTypes, ConversationHandler

from utils.auth import check_access
from handlers.constants import WAITING_TERMINAL_ID


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """
    Обработчик команды /start
    
    Args:
        update: Объект Update из Telegram
        context: Контекст бота
        
    Returns:
        Состояние разговора или ConversationHandler.END
    """
    # Проверяем доступ
    if not await check_access(update):
        return ConversationHandler.END
    
    await update.message.reply_text(
        "👋 Привет! Я бот для генерации QR-кодов.\n\n"
        "Пожалуйста, введите 8-значный TERMINAL_ID (только цифры):"
    )
    return WAITING_TERMINAL_ID


async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """
    Обработчик команды /cancel
    
    Args:
        update: Объект Update из Telegram
        context: Контекст бота
        
    Returns:
        ConversationHandler.END
    """
    # Проверяем доступ
    if not await check_access(update):
        return ConversationHandler.END
    
    await update.message.reply_text(
        "❌ Операция отменена.\n\n"
        "Используйте /start для начала работы."
    )
    return ConversationHandler.END



