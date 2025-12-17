"""
Утилиты для генерации QR-кодов
"""
import json
import io
from typing import Dict
import qrcode
from qrcode.constants import ERROR_CORRECT_L, ERROR_CORRECT_M, ERROR_CORRECT_Q, ERROR_CORRECT_H

from config import Config


class QRCodeGenerator:
    """Класс для генерации QR-кодов"""
    
    ERROR_CORRECTION_MAP = {
        'L': ERROR_CORRECT_L,
        'M': ERROR_CORRECT_M,
        'Q': ERROR_CORRECT_Q,
        'H': ERROR_CORRECT_H,
    }
    
    @staticmethod
    def _get_error_correction() -> int:
        """Получает константу коррекции ошибок из конфига"""
        return QRCodeGenerator.ERROR_CORRECTION_MAP.get(
            Config.QR_CODE_ERROR_CORRECTION.upper(),
            ERROR_CORRECT_L
        )
    
    @staticmethod
    def _create_dream_status_data(terminal_id: str) -> Dict:
        """
        Создает структуру данных DREAM_STATUS
        
        Args:
            terminal_id: 8-значный TERMINAL_ID
            
        Returns:
            Словарь с данными DREAM_STATUS
        """
        return {
            "DREAM_STATUS": {
                "MODEL": Config.DREAM_MODEL,
                "STYPE": Config.DREAM_STYPE,
                "RESULT": Config.DREAM_RESULT,
                "TERMINAL_ID": terminal_id
            }
        }
    
    @staticmethod
    def generate(terminal_id: str) -> io.BytesIO:
        """
        Генерирует QR-код с данными DREAM_STATUS
        
        Args:
            terminal_id: 8-значный TERMINAL_ID
            
        Returns:
            BytesIO объект с изображением QR-кода
            
        Raises:
            ValueError: если terminal_id некорректен
        """
        if not terminal_id.isdigit() or len(terminal_id) != Config.TERMINAL_ID_LENGTH:
            raise ValueError(
                f"TERMINAL_ID должен состоять из {Config.TERMINAL_ID_LENGTH} цифр"
            )
        
        # Формируем JSON данные
        data = QRCodeGenerator._create_dream_status_data(terminal_id)
        
        # Конвертируем в JSON строку (компактный формат без пробелов)
        json_string = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
        
        # Проверяем, что JSON содержит полные данные
        if terminal_id not in json_string or "DREAM_STATUS" not in json_string:
            raise ValueError("Ошибка при формировании JSON данных")
        
        # ВАЖНО: Убеждаемся, что записываем полный JSON, а не только terminal_id
        # json_string должен содержать: {"DREAM_STATUS":{"MODEL":"KOZEN p10bio","STYPE":"","RESULT":"SUCCESS","TERMINAL_ID":"12345678"}}
        
        # Создаем QR-код
        # Используем fit=True для автоматического выбора версии, достаточной для данных
        qr = qrcode.QRCode(
            version=None,  # Автоматический выбор версии
            error_correction=QRCodeGenerator._get_error_correction(),
            box_size=Config.QR_CODE_BOX_SIZE,
            border=Config.QR_CODE_BORDER,
        )
        # ВАЖНО: Записываем полный JSON-объект в QR-код
        qr.add_data(json_string)
        qr.make(fit=True)
        
        # Создаем изображение
        img = qr.make_image(
            fill_color=Config.QR_CODE_FILL_COLOR,
            back_color=Config.QR_CODE_BACK_COLOR
        )
        
        # Сохраняем в BytesIO
        bio = io.BytesIO()
        img.save(bio, format='PNG')
        bio.seek(0)
        
        return bio

