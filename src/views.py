from datetime import datetime


def get_greeting(date: str) -> str:
    date_time = datetime.strptime(date, "%Y-%m-%d %H:%M:%S")

    hour = date_time.hour

    if 5 <= hour < 12:
        return "Доброе утро"
    elif 12 <= hour < 18:
        return "Добрый день"
    elif 18 <= hour < 24:
        return "Добрый вечер"
    else:
        return "Доброй ночи"