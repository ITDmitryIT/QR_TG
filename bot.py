"""
Основной файл для запуска Telegram бота генерации QR-кодов
"""
import logging
import sys
from telegram import Update
from telegram.error import Conflict, TelegramError
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    filters,
    ConversationHandler
)

from config import Config
from handlers.commands import start, cancel
from handlers.messages import handle_terminal_id
from handlers.constants import WAITING_TERMINAL_ID

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)


def create_application() -> Application:
    """
    Создает и настраивает приложение бота
    
    Returns:
        Настроенное приложение Application
    """
    # Создаем приложение
    application = Application.builder().token(Config.BOT_TOKEN).build()
    
    # Создаем ConversationHandler для управления состояниями
    conv_handler = ConversationHandler(
        entry_points=[CommandHandler("start", start)],
        states={
            WAITING_TERMINAL_ID: [
                MessageHandler(
                    filters.TEXT & ~filters.COMMAND,
                    handle_terminal_id
                )
            ],
        },
        fallbacks=[CommandHandler("cancel", cancel)],
    )
    
    # Добавляем обработчик
    application.add_handler(conv_handler)
    
    # Добавляем обработчик ошибок
    async def error_handler(update: object, context: object) -> None:
        """Обработчик ошибок"""
        error = context.error
        
        # Если это конфликт, останавливаем бота
        if isinstance(error, Conflict):
            logger.error(
                "\n" + "="*70 + "\n"
                "ОШИБКА: Обнаружен конфликт во время работы!\n"
                "Другой экземпляр бота уже запущен или установлен webhook.\n\n"
                "РЕШЕНИЕ:\n"
                "1. Закройте все другие окна/процессы с запущенным bot.py\n"
                "2. Проверьте запущенные процессы: tasklist | findstr python\n"
                "3. Если используете webhook, удалите его через @BotFather\n"
                "4. Подождите 10-20 секунд и перезапустите бота\n"
                f"\nДетали ошибки: {error}\n"
                "="*70
            )
            # Останавливаем приложение
            if hasattr(application, 'running') and application.running:
                await application.stop()
            raise SystemExit(1)
        else:
            # Логируем другие ошибки, но не останавливаем бота
            logger.error(f"Ошибка при обработке update: {error}", exc_info=error)
    
    application.add_error_handler(error_handler)
    
    return application


def main():
    """Основная функция запуска бота"""
    try:
        logger.info("Запуск бота...")
        logger.info(f"Разрешенные user_id: {Config.ALLOWED_USER_IDS}")
        
        # Создаем приложение
        application = create_application()
        
        # Запускаем бота
        logger.info("Бот успешно запущен и ожидает сообщений...")
        logger.info("Для остановки нажмите Ctrl+C")
        application.run_polling(
            allowed_updates=Update.ALL_TYPES,
            drop_pending_updates=True
        )
        
    except Conflict as e:
        logger.error(
            "\n" + "="*70 + "\n"
            "ОШИБКА: Конфликт обнаружен во время работы!\n"
            "Другой экземпляр бота уже запущен или установлен webhook.\n\n"
            "РЕШЕНИЕ:\n"
            "1. Закройте все другие окна/процессы с запущенным bot.py\n"
            "2. Проверьте запущенные процессы: tasklist | findstr python\n"
            "3. Если используете webhook, удалите его через @BotFather\n"
            "4. Подождите 10-20 секунд и попробуйте снова\n"
            f"\nДетали ошибки: {e}\n"
            "="*70
        )
        sys.exit(1)
    except KeyboardInterrupt:
        logger.info("\nБот остановлен пользователем")
    except TelegramError as e:
        logger.error(f"Ошибка Telegram API: {e}")
        sys.exit(1)
    except Exception as e:
        logger.error(f"Критическая ошибка: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()

