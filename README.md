# OSINT SYSTEM — Lite

Готовый русскоязычный адаптивный сайт в графитовой теме.

## Возможности
- Telegram: проверка формата username и ссылка на публичный профиль.
- VK: распознавание публичной ссылки.
- Телефон: проверка международного формата, кода страны и региона нумерации.
- Web Search: подготовка поискового запроса и переход в Google / DuckDuckGo.

Сервис не раскрывает скрытые номера, не устанавливает владельцев аккаунтов/номеров,
не ищет домашние адреса и не обходит настройки приватности.

## Запуск на Windows
1. Установи Python 3.10+ с https://www.python.org/downloads/
2. Открой терминал в папке проекта.
3. Выполни:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app:app --reload
```

Открой http://127.0.0.1:8000

## Запуск на macOS / Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app:app --reload
```

Открой http://127.0.0.1:8000

## Публикация
Для публикации используй хостинг, поддерживающий Python/FastAPI.
Build command: `pip install -r requirements.txt`
Start command: `uvicorn app:app --host 0.0.0.0 --port $PORT`

Перед публичным запуском добавь HTTPS, rate limiting, мониторинг и политику конфиденциальности.
