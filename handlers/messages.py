"""
Обработчики текстовых сообщений бота
"""
from telegram import Update
from telegram.ext import ContextTypes, ConversationHandler

from utils.auth import check_access
from utils.qr_generator import QRCodeGenerator
from handlers.constants import WAITING_TERMINAL_ID
from config import Config


async def handle_terminal_id(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """
    Обработчик ввода TERMINAL_ID
    
    Args:
        update: Объект Update из Telegram
        context: Контекст бота
        
    Returns:
        Состояние разговора
    """
    # Проверяем доступ
    if not await check_access(update):
        return ConversationHandler.END
    
    terminal_id = update.message.text.strip()
    
    # Валидация: проверяем, что это правильное количество цифр
    if not terminal_id.isdigit() or len(terminal_id) != Config.TERMINAL_ID_LENGTH:
        await update.message.reply_text(
            f"❌ Ошибка! TERMINAL_ID должен состоять из {Config.TERMINAL_ID_LENGTH} цифр.\n\n"
            "Пожалуйста, введите правильный TERMINAL_ID:"
        )
        return WAITING_TERMINAL_ID
    
    try:
        # Генерируем QR-код
        await update.message.reply_text("⏳ Генерирую QR-код...")
        
        # Генерируем QR-код с полным JSON
        qr_image = QRCodeGenerator.generate(terminal_id)
        
        # Отправляем QR-код
        await update.message.reply_photo(
            photo=qr_image,
            caption=(
                f"✅ QR-код успешно сгенерирован!\n\n"
                f"TERMINAL_ID: {terminal_id}"
            )
        )
        
        # Предлагаем сгенерировать еще один
        await update.message.reply_text(
            f"Для генерации нового QR-кода введите еще один TERMINAL_ID "
            f"({Config.TERMINAL_ID_LENGTH} цифр) или используйте /start:"
        )
        return WAITING_TERMINAL_ID
        
    except ValueError as e:
        await update.message.reply_text(
            f"❌ Ошибка валидации: {str(e)}\n\n"
            "Попробуйте еще раз, введя TERMINAL_ID:"
        )
        return WAITING_TERMINAL_ID
        
    except Exception as e:
        await update.message.reply_text(
            f"❌ Произошла ошибка при генерации QR-кода: {str(e)}\n\n"
            "Попробуйте еще раз, введя TERMINAL_ID:"
        )
        return WAITING_TERMINAL_ID

