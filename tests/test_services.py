import json

import pandas as pd

from src.services import analyze_categories_cashback


def test_analyze_categories_cashback():
    data = pd.DataFrame(
        {
            "Дата операции": [
                "31.12.2021 16:44:00",
                "31.12.2021 16:42:04",
                "31.12.2021 16:39:04",
                "30.11.2021 15:00:00",
            ],
            "Категория": [
                "Супермаркеты",
                "Супермаркеты",
                "Различные товары",
                "Супермаркеты",
            ],
            "Кэшбэк": [
                3.00,
                1.00,
                5.00,
                10.00,
            ],
        }
    )

    result = analyze_categories_cashback(data, 2021, 12)

    result = json.loads(result)

    assert result == {
        "Супермаркеты": 4.0,
        "Различные товары": 5.0,
    }


def test_analyze_categories_cashback_empty():
    data = pd.DataFrame(
        {
            "Дата операции": [
                "31.12.2021 16:44:00",
            ],
            "Категория": [
                "Супермаркеты",
            ],
            "Кэшбэк": [
                3.00,
            ],
        }
    )

    result = analyze_categories_cashback(data, 2022, 1)

    result = json.loads(result)

    assert result == {}


def test_analyze_categories_cashback_sum():
    data = pd.DataFrame(
        {
            "Дата операции": [
                "01.12.2021 10:00:00",
                "02.12.2021 10:00:00",
                "03.12.2021 10:00:00",
                "04.12.2021 10:00:00",
            ],
            "Категория": [
                "Супермаркеты",
                "Супермаркеты",
                "Супермаркеты",
                "Ozon",
            ],
            "Кэшбэк": [
                3.00,
                2.00,
                5.00,
                10.00,
            ],
        }
    )

    result = analyze_categories_cashback(data, 2021, 12)

    result = json.loads(result)

    assert result["Супермаркеты"] == 10.0
    assert result["Ozon"] == 10.0
