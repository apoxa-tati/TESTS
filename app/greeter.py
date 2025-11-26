# file: greeter.py
from datetime import datetime


def greeting(now: datetime | None = None) -> str:
    now = now or datetime.now()
    h = now.hour
    if 5 <= h < 12:
        return "Доброе утро"
    if 12 <= h < 18:
        return "Добрый день"
    return "Добрый вечер"
