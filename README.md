# Telegram Bot

Простой Telegram-бот на Python с командами /start, /help и /echo.

## Установка

1. Клонируйте репозиторий.
2. Создайте виртуальное окружение:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/macOS
   venv\Scripts\activate     # Windows
   ```
3. Установите зависимости:
   ```bash
   pip install -r requirements.txt
   ```
4. Создайте файл .env на основе .env.example и укажите токен бота:
   ```env
   BOT_TOKEN=your_bot_token_here
   ```
5. Запустите бота:
   ```bash
   python bot.py
   ```

## Команды

- /start — приветствие
- /help — справка
- /echo <текст> — повтор текста

## Структура проекта

- bot.py — основной код бота
- requirements.txt — зависимости
- .env.example — пример переменных окружения
