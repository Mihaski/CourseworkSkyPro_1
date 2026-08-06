import pandas as pd

from src.utils import setup_logger

LOG_FILE_NAME = "utils"
MODULE_NAME = "utils"

logger_reports = setup_logger(MODULE_NAME, LOG_FILE_NAME)


def get_transactions_from_xlsx(excel_file: str) -> list[dict]:
    """Returns a list of transactions from an xlsx file."""
    logger_reports.info(f"Вызов функции get_transactions_from_exls с аргументом: {excel_file}")

    # внимание s
    transactions: list[dict] = []
    try:
        # only xlsx
        excel_data = pd.read_excel(excel_file, engine="openpyxl")

        # Проверка на пустой DataFrame
        if excel_data.empty:
            logger_reports.warning(f"Файл {excel_file} пуст или не содержит данных")
            return transactions

        for index, row in excel_data.iterrows():
            # Внимание нет s
            transaction: dict = {}
            for column in excel_data.columns:
                value = row[column]
                # Проверяем, не является ли значение NaN (пустым)
                if pd.isna(value):
                    transaction[column] = None
                else:
                    transaction[column] = value
            transactions.append(transaction)

    except FileNotFoundError:
        logger_reports.error(f"Ошибка файл не найден: вызов с параметром {excel_file}")
        return transactions
    except Exception as e:
        logger_reports.error(f"Общая категория исключения {e}: вызов с параметром {excel_file}")
        return transactions
    logger_reports.info(f"Успешно загружено {len(transactions)} транзакций из {excel_file}")

    return transactions

