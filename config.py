"""
Конфигурационный модуль для управления настройками бота
"""
import os
from typing import List
from dotenv import load_dotenv

# Загружаем переменные окружения
load_dotenv()


class Config:
    """Класс для хранения конфигурации бота"""
    
    # Токен бота
    BOT_TOKEN: str = os.getenv('BOT_TOKEN', '')
    
    # Разрешенные user_id (можно указать несколько через запятую)
    ALLOWED_USER_IDS: List[int] = []
    
    # Настройки QR-кода
    QR_CODE_VERSION: int = 1
    QR_CODE_ERROR_CORRECTION: str = 'L'  # L, M, Q, H
    QR_CODE_BOX_SIZE: int = 10
    QR_CODE_BORDER: int = 4
    QR_CODE_FILL_COLOR: str = "black"
    QR_CODE_BACK_COLOR: str = "white"
    
    # Настройки данных DREAM_STATUS
    DREAM_MODEL: str = "KOZEN p10bio"
    DREAM_STYPE: str = ""
    DREAM_RESULT: str = "SUCCESS"
    
    # Длина TERMINAL_ID
    TERMINAL_ID_LENGTH: int = 8
    
    @classmethod
    def load_allowed_users(cls) -> None:
        """Загружает список разрешенных user_id из переменных окружения"""
        allowed_users_str = os.getenv('ALLOWED_USER_IDS', '')
        if allowed_users_str:
            try:
                cls.ALLOWED_USER_IDS = [
                    int(uid.strip()) 
                    for uid in allowed_users_str.split(',') 
                    if uid.strip().isdigit()
                ]
            except ValueError:
                cls.ALLOWED_USER_IDS = []
    
    @classmethod
    def validate(cls) -> None:
        """Проверяет корректность конфигурации"""
        if not cls.BOT_TOKEN:
            raise ValueError(
                "BOT_TOKEN не найден в переменных окружения. "
                "Создайте файл .env и добавьте BOT_TOKEN=your_token"
            )
        
        cls.load_allowed_users()
        
        if not cls.ALLOWED_USER_IDS:
            raise ValueError(
                "ALLOWED_USER_IDS не указан в переменных окружения. "
                "Добавьте ALLOWED_USER_IDS=user_id1,user_id2 в файл .env"
            )


# Инициализируем конфигурацию при импорте
Config.validate()



