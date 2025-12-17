"""
Пакет обработчиков команд и сообщений бота
"""
from handlers.commands import start, cancel
from handlers.messages import handle_terminal_id

__all__ = ['start', 'cancel', 'handle_terminal_id']



