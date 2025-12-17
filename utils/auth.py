"""
Утилиты для авторизации пользователей
"""
from telegram import Update
from config import Config


def is_user_allowed(update: Update) -> bool:
    """
    Проверяет, разрешен ли доступ пользователю.
    
    Ограничение по user_id ОТКЛЮЧЕНО — доступ разрешён всем пользователям.
    
    Args:
        update: Объект Update из Telegram
        
    Returns:
        True если пользователь имеет доступ, False иначе
    """
    # Если когда‑нибудь нужно вернуть ограничение, можно снова
    # использовать Config.ALLOWED_USER_IDS. Сейчас доступ открыт для всех.
    return True


async def check_access(update: Update) -> bool:
    """
    Проверяет доступ и отправляет сообщение, если доступ запрещен
    
    Args:
        update: Объект Update из Telegram
        
    Returns:
        True если доступ разрешен, False иначе
    """
    # Так как ограничение по user_id отключено, просто всегда разрешаем доступ
    return True



