import json
import pandas as pd
from src.utils import setup_logger

LOG_FILE_NAME = "services"
MODULE_NAME = "services"

logger_services = setup_logger(MODULE_NAME, LOG_FILE_NAME)


def analyze_categories_cashback(data, year, month) -> str:
    """Сервис позволяет проанализировать, какие категории cashback'а были наиболее выгодными.
    Возвращает json"""
    logger_services.info(f"Вызов функции analyze_categories_cashback с аргументом: {data}, {year}, {month}")

    data["Дата операции"] = pd.to_datetime(data["Дата операции"],
                                           dayfirst=True)

    data = data[(data["Дата операции"].dt.year == year)
                & (data["Дата операции"].dt.month == month)]

    result = data.groupby("Категория")["Кэшбэк"].sum()

    logger_services.info(f"Успешно отработана функция analyze_categories_cashback сформирован\
                           json: {json.dumps(result.to_dict(), ensure_ascii=False)}")

    return json.dumps(result.to_dict(), ensure_ascii=False)
