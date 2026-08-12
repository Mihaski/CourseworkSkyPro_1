import os

import requests
from dotenv import load_dotenv

from src.utils import setup_logger

LOG_FILE_NAME = "api_currency_stoks"
MODULE_NAME = "api_currency_stoks"

logger_api = setup_logger(MODULE_NAME, LOG_FILE_NAME)


def get_currency_rates(from_currency: str, to_currency: str) -> dict:
    """Возвращает текущий курс валюты из API"""

    logger_api.info(f"Вызов функции get_currency_rates с аргументом: {from_currency}, {to_currency}")

    url = "https://api.frankfurter.dev/v2/rates"

    params = {
        "base": from_currency,
        "quotes": to_currency,
    }

    response = requests.get(url, params=params).json()

    logger_api.info(f"Успешно получен текущий курс из {from_currency}, {to_currency} = {response[0]["rate"]}")
    return {
        "from_currency": from_currency,
        "to_currency": to_currency,
        "rate": response[0]["rate"],
    }


# Для первой загрузки в переменные среды os
load_dotenv()
# Получаем API ключ из переменных окружения
API_KEY = os.getenv("EXCHANGE_RATES_DATA_API_KEY")


def get_stock_price(stock: str) -> dict:
    """Возвращает текущую цену акции."""
    logger_api.info(f"Вызов функции get_stock_price с аргументом: {stock}")

    url = "https://www.alphavantage.co/query"

    params = {
        "function": "GLOBAL_QUOTE",
        "symbol": stock,
        "apikey": API_KEY,
    }

    response = requests.get(url, params=params)
    data = response.json()

    logger_api.info(f"Успешно получена информация про акцию {stock}: {data}")
    return {
        "stock": data["Global Quote"]["01. symbol"],
        "price": float(data["Global Quote"]["05. price"]),
    }
