# Telegram QR Code Bot

Telegram бот для генерации QR-кодов с данными DREAM_STATUS.

## Установка

1. Установите зависимости:
```bash
pip install -r requirements.txt
```

2. Создайте файл `.env` и заполните его:
```env
BOT_TOKEN=your_telegram_bot_token_here
ALLOWED_USER_IDS=123456789,987654321
```

   - **BOT_TOKEN**: Получите токен у [@BotFather](https://t.me/BotFather) в Telegram
   - **ALLOWED_USER_IDS**: Список разрешенных user_id через запятую (без пробелов)
     - Чтобы узнать свой user_id, напишите боту [@userinfobot](https://t.me/userinfobot)

3. Запустите бота:
```bash
python bot.py
```

## Использование

1. Запустите бота в Telegram
2. Отправьте команду `/start`
3. Введите 8-значный TERMINAL_ID
4. Бот сгенерирует и отправит QR-код

## Структура проекта

```
QR_TG/
├── bot.py                 # Основной файл запуска бота
├── config.py              # Конфигурация и настройки
├── requirements.txt        # Зависимости проекта
├── .env                   # Переменные окружения (не в репозитории)
├── handlers/              # Обработчики команд и сообщений
│   ├── __init__.py
│   ├── commands.py        # Обработчики команд (/start, /cancel)
│   ├── messages.py        # Обработчики текстовых сообщений
│   └── constants.py       # Константы состояний
└── utils/                 # Утилиты
    ├── __init__.py
    ├── qr_generator.py    # Генерация QR-кодов
    └── auth.py            # Авторизация пользователей
```

## Особенности

- ✅ Модульная структура кода
- ✅ Авторизация по user_id
- ✅ Валидация входных данных
- ✅ Обработка ошибок
- ✅ Логирование
- ✅ Настраиваемая конфигурация

## Команды

- `/start` - Начать работу с ботом
- `/cancel` - Отменить текущую операцию

## Деплой на сервер (Ubuntu 22.04)

### 1. Загрузка проекта на GitHub (делаете на своем ПК, Windows)

1. Создайте новый репозиторий на GitHub (например, `QR_TG`)
2. В терминале / PowerShell:
   ```bash
   cd C:\Users\borodacham\Desktop\QR_TG
   git remote add origin https://github.com/ВАШ_ЛОГИН/ИМЯ_РЕПОЗИТОРИЯ.git
   git push -u origin main
   ```

### 2. Развёртывание на сервере Ubuntu 22.04

Подключитесь к серверу по SSH:

```bash
ssh user@SERVER_IP
```

Скачайте и запустите скрипт деплоя (после первого пуша на GitHub):

```bash
sudo apt update && sudo apt install -y git
git clone https://github.com/ВАШ_ЛОГИН/ИМЯ_РЕПОЗИТОРИЯ.git
cd ИМЯ_РЕПОЗИТОРИЯ
sudo REPO_URL="https://github.com/ВАШ_ЛОГИН/ИМЯ_РЕПОЗИТОРИЯ.git" bash deploy.sh
```

Скрипт сделает:

- установит `python3`, `python3-venv`, `python3-pip`, `git`
- создаст папку `/opt/qr_tg_bot` и положит туда проект
- создаст виртуальное окружение и установит зависимости
- создаст (или скопирует) `.env` (нужно будет отредактировать)
- создаст и запустит systemd-сервис `qr_tg_bot.service`

### 3. Настройка `.env` на сервере

```bash
sudo nano /opt/qr_tg_bot/.env
```

Пример:

```env
BOT_TOKEN=ваш_токен_от_BotFather
ALLOWED_USER_IDS=409340064,426133758
```

Сохраните файл и перезапустите сервис:

```bash
sudo systemctl restart qr_tg_bot.service
```

### 4. Управление ботом на сервере

```bash
sudo systemctl status qr_tg_bot.service   # статус
sudo systemctl restart qr_tg_bot.service  # перезапуск
sudo systemctl stop qr_tg_bot.service     # остановка
sudo systemctl disable qr_tg_bot.service  # отключить автозапуск
```


