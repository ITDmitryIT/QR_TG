"""
Утилиты для авторизации пользователей
"""
from telegram import Update
from config import Config


def is_user_allowed(update: Update) -> bool:
    """
    Проверяет, разрешен ли доступ пользователю
    
    Args:
        update: Объект Update из Telegram
        
    Returns:
        True если пользователь имеет доступ, False иначе
    """
    if not update.effective_user:
        return False
    
    user_id = update.effective_user.id
    return user_id in Config.ALLOWED_USER_IDS


async def check_access(update: Update) -> bool:
    """
    Проверяет доступ и отправляет сообщение, если доступ запрещен
    
    Args:
        update: Объект Update из Telegram
        
    Returns:
        True если доступ разрешен, False иначе
    """
    if not is_user_allowed(update):
        user_id = update.effective_user.id if update.effective_user else "неизвестен"
        await update.message.reply_text(
            f"❌ Доступ запрещен.\n\n"
            f"Ваш user_id: {user_id}\n"
            f"Обратитесь к администратору для получения доступа."
        )
        return False
    return True



