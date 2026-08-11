import json
from datetime import datetime

import pandas as pd

from api_currency_stoks import get_stock_price, get_currency_rates
from src.utils import setup_logger

LOG_FILE_NAME = "views"
MODULE_NAME = "views"

logger_views = setup_logger(MODULE_NAME, LOG_FILE_NAME)


def main_page(date: str, data: pd.DataFrame) -> str:
    """Формирует JSON-ответ для главной страницы."""

    logger_views.info(
        f"Вызов функции main_page с аргументом: {date}"
    )

    current_date = datetime.strptime(
        date,
        "%Y-%m-%d %H:%M:%S"
    )

    data = data.copy()

    data["Дата операции"] = pd.to_datetime(
        data["Дата операции"],
        dayfirst=True
    )

    start_date = current_date.replace(
        day=1,
        hour=0,
        minute=0,
        second=0
    )

    data = data[
        (data["Дата операции"] >= start_date)
        & (data["Дата операции"] <= current_date)
        ]

    with open(
            "user_settings.json",
            "r",
            encoding="utf-8"
    ) as file:
        settings = json.load(file)

    result = {
        "greeting": get_greeting(date),
        "cards": get_cards_info(data),
        "top_transactions": get_top_transactions(data),
        "currency_rates": get_currency_rates_info(
            settings["user_currencies"]
        ),
        "stock_prices": get_stocks_info(
            settings["user_stocks"]
        ),
    }

    logger_views.info(
        "Успешно сформирован JSON для главной страницы"
    )

    return json.dumps(
        result,
        ensure_ascii=False
    )


def get_stocks_info(stocks: list[str]) -> list[dict]:
    """Возвращает цены акций."""

    result = []

    for stock in stocks:
        result.append(
            get_stock_price(stock)
        )

    return result


def get_currency_rates_info(currencies: list[str]) -> list[dict]:
    """Возвращает курсы валют."""

    result = []

    for currency in currencies:
        rate = get_currency_rates("RUB", currency)

        result.append(
            {
                "currency": currency,
                "rate": rate["rate"],
            }
        )

    return result


def get_top_transactions(data: pd.DataFrame) -> list[dict]:
    """Возвращает топ-5 транзакций по сумме платежа."""

    top_transactions = data.sort_values(
        "Сумма платежа",
        ascending=False
    ).head(5)

    result = []

    for _, transaction in top_transactions.iterrows():
        result.append(
            {
                "date": pd.to_datetime(
                    transaction["Дата операции"]
                ).strftime("%d.%m.%Y"),
                "amount": transaction["Сумма платежа"],
                "category": transaction["Категория"],
                "description": transaction["Описание"],
            }
        )

    return result


def get_greeting(date: str) -> str:
    """предоставляет приветствие"""
    logger_views.info(f"Вызов функции get_greeting с аргументом: {date}")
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


def get_cards_info(data: pd.DataFrame) -> list[dict]:
    """Возвращает информацию о расходах по каждой карте."""
    logger_views.info(f"Вызов функции get_cards_info с аргументом: {data}")
    result = []

    for card in data["Номер карты"].dropna().unique():
        card_data = data[data["Номер карты"] == card]

        total_spent = card_data["Сумма операции"].sum()

        result.append(
            {
                "last_digits": card[-4:],
                "total_spent": round(abs(total_spent), 2),
                "cashback": round(abs(total_spent) / 100, 2),
            }
        )

    logger_views.info(f"Успешно отработана функция get_cards_info результат: {result}")
    return result
