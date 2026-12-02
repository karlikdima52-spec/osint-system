from pathlib import Path
import re
import phonenumbers
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

BASE = Path(__file__).resolve().parent
app = FastAPI(title="OSINT SYSTEM", version="1.1.0")
app.mount("/static", StaticFiles(directory=BASE / "static"), name="static")

class Lookup(BaseModel):
    value: str

@app.get("/")
def index():
    return FileResponse(BASE / "static" / "index.html")

@app.get("/api/health")
def health():
    return {"status": "ok", "app": "OSINT SYSTEM"}

@app.post("/api/telegram")
def telegram(data: Lookup):
    value = data.value.strip()
    value = re.sub(r"^https?://(?:www\\.)?t\\.me/", "", value, flags=re.I)
    value = value.lstrip("@").rstrip("/")
    if not re.fullmatch(r"[A-Za-z0-9_]{5,32}", value):
        return {"ok": False, "title": "Некорректный username",
                "details": ["Допустимы латинские буквы, цифры и подчёркивание; длина — 5–32 символа."]}
    return {"ok": True, "title": "Username распознан",
            "details": [f"Публичная ссылка: https://t.me/{value}",
                        "Проверен формат имени. Это не подтверждает существование аккаунта или личность его владельца.",
                        "Telegram не раскрывает скрытый номер телефона через username."],
            "links": [{"label": "Открыть публичный профиль", "url": f"https://t.me/{value}"}]}

@app.post("/api/vk")
def vk(data: Lookup):
    value = data.value.strip()
    match = re.fullmatch(r"(?:https?://)?(?:www\\.)?vk\\.com/([A-Za-z0-9_.]+)/*", value, re.I)
    if not match:
        return {"ok": False, "title": "Некорректная ссылка VK",
                "details": ["Используй адрес вида https://vk.com/username."]}
    url = f"https://vk.com/{match.group(1)}"
    return {"ok": True, "title": "Ссылка VK распознана",
            "details": [f"Публичный адрес: {url}",
                        "Проверен только формат ссылки. Закрытые сведения и настройки приватности не обходятся."],
            "links": [{"label": "Открыть публичную страницу", "url": url}]}

@app.post("/api/phone")
def phone(data: Lookup):
    value = data.value.strip()
    try:
        number = phonenumbers.parse(value, None)
    except phonenumbers.NumberParseException:
        return {"ok": False, "title": "Не удалось распознать номер",
                "details": ["Введи номер с международным кодом, например +31612345678."]}
    if not phonenumbers.is_possible_number(number):
        return {"ok": False, "title": "Неверная длина номера",
                "details": ["Проверь код страны и количество цифр."]}
    if not phonenumbers.is_valid_number(number):
        return {"ok": False, "title": "Номер не прошёл проверку",
                "details": ["Номер распознан, но не соответствует известным диапазонам нумерации."]}
    return {"ok": True, "title": "Формат номера корректен",
            "details": [
                "Номер: " + phonenumbers.format_number(number, phonenumbers.PhoneNumberFormat.INTERNATIONAL),
                "Код страны: +" + str(number.country_code),
                "Регион нумерации: " + (phonenumbers.region_code_for_number(number) or "Не определён"),
                "Проверка не устанавливает владельца, адрес, местоположение или активность номера."
            ]}

@app.post("/api/web-search")
def web_search(data: Lookup):
    query = data.value.strip()
    if not query or len(query) > 160:
        return {"ok": False, "title": "Проверь запрос",
                "details": ["Запрос должен содержать от 1 до 160 символов."]}
    from urllib.parse import quote_plus
    q = quote_plus(query)
    return {"ok": True, "title": "Запрос подготовлен",
            "details": ["Открой поисковик и самостоятельно оцени найденные публичные страницы.",
                        "Не вводи чужие конфиденциальные данные и учитывай, что совпадения могут относиться к разным людям."],
            "links": [
                {"label": "Искать в Google", "url": f"https://www.google.com/search?q={q}"},
                {"label": "Искать в DuckDuckGo", "url": f"https://duckduckgo.com/?q={q}"}
            ]}