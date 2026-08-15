from datetime import datetime
from functools import wraps
from typing import Optional

import pandas as pd

from src.utils import setup_logger

LOG_FILE_NAME = "reports"
MODULE_NAME = "reports"

logger_reports = setup_logger(MODULE_NAME, LOG_FILE_NAME)


def spending_by_category(transactions: pd.DataFrame, category: str, date: Optional[str] = None) -> pd.DataFrame:
    """Функция принимает на вход:
    датафрейм с транзакциями,
    название категории,
    опциональную дату.
    Если дата не передана, то берется текущая дата.
    Функция возвращает траты по заданной категории за последние три месяца (от переданной даты)."""
    logger_reports.info(f"Вызов функции spending_by_category с аргументом: {transactions}, {category}, {date}")

    # решаем проблему преобразования типов
    transactions = transactions.copy()
    transactions["Дата операции"] = pd.to_datetime(
        transactions["Дата операции"],
        dayfirst=True,
        errors="coerce"
    )

    # Если дата не передана — используем текущую дату
    if date is None:
        end_date = pd.Timestamp(datetime.now())
    else:
        end_date = pd.to_datetime(date, dayfirst=True)

    # Дата, начиная с которой берём операции
    start_date = end_date - pd.DateOffset(months=3)

    # Фильтруем по категории и диапазону дат
    result = transactions[
        (transactions["Категория"] == category)
        & (transactions["Дата операции"] >= start_date)
        & (transactions["Дата операции"] <= end_date)
        ]

    return result


def get_transactions_from_xlsx(excel_file: str) -> pd.DataFrame:
    """Возвращает DataFrame с транзакциями из xlsx-файла."""

    logger_reports.info(f"Вызов функции get_transactions_from_exls с аргументом: {excel_file}")
    try:
        dataframe = pd.read_excel(excel_file, engine="openpyxl")

        if dataframe.empty:
            logger_reports.warning(f"Файл {excel_file} пуст или не содержит данных")

        logger_reports.info(f"Успешно загружено {len(dataframe)} транзакций из {excel_file}")

        return dataframe

    except FileNotFoundError:
        logger_reports.error(f"Ошибка: файл не найден: {excel_file}")
        return pd.DataFrame()

    except Exception as e:
        logger_reports.error(f"Ошибка {e}: вызов с параметром {excel_file}")
        return pd.DataFrame()


def save_report_default(func):
    """Декоратор для сохранения результата отчета в файл."""

    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)

        with open("report.txt", "w", encoding="utf-8") as file:
            file.write(str(result))

        return result

    return wrapper


def save_report_filename(filename="report.txt"):
    """Декоратор для сохранения результата отчета в заданный файл."""

    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            result = func(*args, **kwargs)

            with open(filename, "w", encoding="utf-8") as file:
                file.write(str(result))

            return result

        return wrapper

    return decorator
