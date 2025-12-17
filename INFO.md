## Информационный файл по работе с ботом и сервером

### 1. Назначение бота

Бот генерирует QR‑код, который при сканировании возвращает JSON вида:

```json
{
  "DREAM_STATUS": {
    "MODEL": "KOZEN p10bio",
    "STYPE": "",
    "RESULT": "SUCCESS",
    "TERMINAL_ID": "12345678"
  }
}
```

`TERMINAL_ID` — это 8 цифр, которые вводит пользователь в боте.

---

### 2. Файлы проекта (кратко)

- `bot.py` — основной файл запуска Telegram‑бота.
- `config.py` — конфигурация (настройки QR‑кода и DREAM_STATUS).
- `handlers/` — обработчики команд и сообщений (`/start`, `/cancel`, ввод TERMINAL_ID).
- `utils/qr_generator.py` — генерация QR‑кода с нужным JSON.
- `utils/auth.py` — проверка доступа по `user_id`.
- `.env` — секретные данные (токен бота и список разрешённых пользователей, **не в репозитории**).
- `deploy.sh` — скрипт деплоя и запуска бота на сервере (Ubuntu 22.04+).
- `requirements.txt` — Python‑зависимости.

---

### 3. Запуск бота локально (на Windows / Linux)

1. Установить зависимости:

```bash
pip install -r requirements.txt
```

2. Создать файл `.env` рядом с `bot.py` (можно взять за основу `env.example.txt`):

```env
BOT_TOKEN=ваш_токен_от_BotFather
ALLOWED_USER_IDS=409340064,426133758
```

3. Запустить бота:

```bash
python bot.py
```

4. В Telegram:

- найти бота по имени, которое вы задали в @BotFather;
- отправить `/start`;
- ввести 8‑значный `TERMINAL_ID`;
- бот отправит QR‑код с JSON, где `TERMINAL_ID` = введённое значение.

---

### 4. Деплой на сервер Ubuntu 22.04

#### 4.1. Предварительные условия

- есть репозиторий на GitHub, например:  
  `https://github.com/ITDmitryIT/QR_TG.git`
- есть доступ по SSH к серверу Ubuntu 22.04.

#### 4.2. Первый деплой

На сервере:

```bash
ssh user@SERVER_IP

sudo apt update && sudo apt install -y git
git clone https://github.com/ITDmitryIT/QR_TG.git
cd QR_TG

sudo bash deploy.sh
```

Скрипт `deploy.sh` сделает:

- установит `python3`, `python3-venv`, `python3-pip`, `git`;
- склонирует или обновит репозиторий в `/opt/qr_tg_bot`;
- создаст виртуальное окружение `/opt/qr_tg_bot/venv`;
- установит зависимости из `requirements.txt`;
- создаст файл `.env`, если его нет;
- создаст systemd‑сервис `qr_tg_bot.service` и запустит бот.

#### 4.3. Настройка `.env` на сервере

После первого запуска ОБЯЗАТЕЛЬНО проверить `.env`:

```bash
sudo nano /opt/qr_tg_bot/.env
```

Пример:

```env
BOT_TOKEN=ваш_токен_от_BotFather
ALLOWED_USER_IDS=409340064,426133758
```

После изменения `.env` перезапустить сервис:

```bash
sudo systemctl restart qr_tg_bot.service
```

---

### 5. Управление ботом на сервере (systemd)

Имя сервиса: `qr_tg_bot.service`.

- **Проверить статус**:

```bash
sudo systemctl status qr_tg_bot.service
```

- **Перезапустить бота** (после обновления кода или `.env`):

```bash
sudo systemctl restart qr_tg_bot.service
```

- **Остановить бота**:

```bash
sudo systemctl stop qr_tg_bot.service
```

- **Включить автозапуск при старте сервера**:

```bash
sudo systemctl enable qr_tg_bot.service
```

- **Отключить автозапуск**:

```bash
sudo systemctl disable qr_tg_bot.service
```

- **Логи бота в реальном времени**:

```bash
sudo journalctl -u qr_tg_bot.service -f
```

---

### 6. Обновление бота на сервере

При изменении кода и пуше на GitHub:

Вариант 1 — через репозиторий в `/opt/qr_tg_bot`:

```bash
sudo su
cd /opt/qr_tg_bot
git pull
. venv/bin/activate
pip install -r requirements.txt
sudo systemctl restart qr_tg_bot.service
```

Вариант 2 — просто заново запустить `deploy.sh` из репозитория:

```bash
cd ~/QR_TG/QR_TG
sudo bash deploy.sh
```

Скрипт подтянет последние изменения и перезапустит сервис.

---

### 7. Частые проблемы и их решение

- **Бот не отвечает в Telegram**  
  1. Проверьте статус:
     ```bash
     sudo systemctl status qr_tg_bot.service
     ```
  2. Посмотрите логи:
     ```bash
     sudo journalctl -u qr_tg_bot.service -f
     ```
  3. Убедитесь, что в `.env` правильный `BOT_TOKEN` и ваш `user_id` есть в `ALLOWED_USER_IDS`.

- **Ошибка Conflict: terminated by other getUpdates request**  
  Означает, что где‑то запущен ещё один экземпляр бота или настроен webhook.
  - закройте все другие процессы `python bot.py`;
  - удалите webhook через @BotFather (`/deletewebhook`);
  - перезапустите сервис:
    ```bash
    sudo systemctl restart qr_tg_bot.service
    ```

- **Ошибка прав доступа / скрипт требует root**  
  Запускайте `deploy.sh` и команды systemd через `sudo`.

---

### 8. Минимальный чек‑лист при проблемах

1. `sudo systemctl status qr_tg_bot.service` — сервис запущен?
2. `sudo journalctl -u qr_tg_bot.service -f` — есть ли свежие ошибки?
3. `sudo nano /opt/qr_tg_bot/.env` — корректный ли `BOT_TOKEN` и `ALLOWED_USER_IDS`?
4. `git pull` в `/opt/qr_tg_bot` — обновлён ли код до последней версии?
5. `sudo systemctl restart qr_tg_bot.service` — после правок сервис перезапущен?


