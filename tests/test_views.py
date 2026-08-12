import json
from unittest.mock import patch

import pandas as pd

from src.views import (get_cards_info, get_currency_rates_info, get_greeting, get_stocks_info, get_top_transactions,
                       main_page)


def test_get_greeting():
    assert get_greeting("2021-12-20 08:00:00") == "Доброе утро"
    assert get_greeting("2021-12-20 13:00:00") == "Добрый день"
    assert get_greeting("2021-12-20 19:00:00") == "Добрый вечер"
    assert get_greeting("2021-12-20 02:00:00") == "Доброй ночи"


def test_get_cards_info():
    data = pd.DataFrame(
        {
            "Номер карты": [
                "*7197",
                "*7197",
                "*5091",
            ],
            "Сумма операции": [
                -100.00,
                -200.00,
                -500.00,
            ],
        }
    )

    result = get_cards_info(data)

    assert result == [
        {
            "last_digits": "7197",
            "total_spent": 300.00,
            "cashback": 3.00,
        },
        {
            "last_digits": "5091",
            "total_spent": 500.00,
            "cashback": 5.00,
        },
    ]


def test_get_top_transactions():
    data = pd.DataFrame(
        {
            "Дата операции": [
                "21.12.2021",
                "20.12.2021",
                "19.12.2021",
                "18.12.2021",
                "17.12.2021",
                "16.12.2021",
            ],
            "Сумма платежа": [
                1000.00,
                900.00,
                800.00,
                700.00,
                600.00,
                500.00,
            ],
            "Категория": [
                "Переводы",
                "Супермаркеты",
                "Различные товары",
                "ЖКХ",
                "Бонусы",
                "Такси",
            ],
            "Описание": [
                "Перевод",
                "Лента",
                "Ozon.ru",
                "ЖКУ",
                "Кешбэк",
                "Яндекс Такси",
            ],
        }
    )

    result = get_top_transactions(data)

    assert len(result) == 5

    assert result[0] == {
        "date": "21.12.2021",
        "amount": 1000.00,
        "category": "Переводы",
        "description": "Перевод",
    }

    assert result[4] == {
        "date": "17.12.2021",
        "amount": 600.00,
        "category": "Бонусы",
        "description": "Кешбэк",
    }


@patch("src.views.get_currency_rates")
def test_get_currency_rates_info(mock_get_currency_rates):
    mock_get_currency_rates.side_effect = [
        {
            "from_currency": "RUB",
            "to_currency": "USD",
            "rate": 73.21,
        },
        {
            "from_currency": "RUB",
            "to_currency": "EUR",
            "rate": 87.08,
        },
    ]

    result = get_currency_rates_info(["USD", "EUR"])

    assert result == [
        {
            "currency": "USD",
            "rate": 73.21,
        },
        {
            "currency": "EUR",
            "rate": 87.08,
        },
    ]

    assert mock_get_currency_rates.call_count == 2


@patch("src.views.get_stock_price")
def test_get_stocks_info(mock_get_stock_price):
    mock_get_stock_price.side_effect = [
        {
            "stock": "AAPL",
            "price": 150.12,
        },
        {
            "stock": "AMZN",
            "price": 3173.18,
        },
    ]

    result = get_stocks_info(["AAPL", "AMZN"])

    assert result == [
        {
            "stock": "AAPL",
            "price": 150.12,
        },
        {
            "stock": "AMZN",
            "price": 3173.18,
        },
    ]

    assert mock_get_stock_price.call_count == 2


@patch("src.views.get_stocks_info")
@patch("src.views.get_currency_rates_info")
@patch("src.views.get_top_transactions")
@patch("src.views.get_cards_info")
@patch("src.views.get_greeting")
def test_main_page(
    mock_get_greeting,
    mock_get_cards_info,
    mock_get_top_transactions,
    mock_get_currency_rates_info,
    mock_get_stocks_info,
    tmp_path,
    monkeypatch,
):
    data = pd.DataFrame(
        {
            "Дата операции": [
                "20.12.2021",
                "21.12.2021",
            ],
            "Номер карты": [
                "*7197",
                "*5091",
            ],
            "Сумма операции": [
                -100.00,
                -200.00,
            ],
            "Сумма платежа": [
                -100.00,
                -200.00,
            ],
            "Категория": [
                "Супермаркеты",
                "Ozon",
            ],
            "Описание": [
                "Лента",
                "Ozon.ru",
            ],
        }
    )

    settings = {
        "user_currencies": ["USD", "EUR"],
        "user_stocks": ["AAPL", "AMZN"],
    }

    settings_file = tmp_path / "user_settings.json"

    settings_file.write_text(
        json.dumps(settings),
        encoding="utf-8",
    )

    monkeypatch.chdir(tmp_path)

    mock_get_greeting.return_value = "Добрый день"

    mock_get_cards_info.return_value = [
        {
            "last_digits": "7197",
            "total_spent": 100.00,
            "cashback": 1.00,
        }
    ]

    mock_get_top_transactions.return_value = [
        {
            "date": "20.12.2021",
            "amount": -100.00,
            "category": "Супермаркеты",
            "description": "Лента",
        }
    ]

    mock_get_currency_rates_info.return_value = [
        {
            "currency": "USD",
            "rate": 73.21,
        }
    ]

    mock_get_stocks_info.return_value = [
        {
            "stock": "AAPL",
            "price": 150.12,
        }
    ]

    result = main_page(
        "2021-12-21 15:00:00",
        data,
    )

    result = json.loads(result)

    assert result == {
        "greeting": "Добрый день",
        "cards": [
            {
                "last_digits": "7197",
                "total_spent": 100.00,
                "cashback": 1.00,
            }
        ],
        "top_transactions": [
            {
                "date": "20.12.2021",
                "amount": -100.00,
                "category": "Супермаркеты",
                "description": "Лента",
            }
        ],
        "currency_rates": [
            {
                "currency": "USD",
                "rate": 73.21,
            }
        ],
        "stock_prices": [
            {
                "stock": "AAPL",
                "price": 150.12,
            }
        ],
    }
