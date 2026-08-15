# This is a sample Python script.
import pandas as pd

from src.reports import get_transactions_from_xlsx, spending_by_category
from src.services import analyze_categories_cashback
from src.views import main_page


# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.
def views_menu():
    """Меню веб-страниц."""

    print("\nВеб-страницы:")
    print("1. Главная страница")
    print("0. Назад")

    choice = input("Выберите действие: ")

    if choice == "1":
        date = input(
            "Введите дату и время "
            "(YYYY-MM-DD HH:MM:SS): "
        )

        data = get_transactions_from_xlsx(
            "data/operations.xlsx"
        )

        result = main_page(date, data)

        print("\nРезультат:")
        print(result)

    elif choice == "0":
        return

    else:
        print("Некорректный пункт меню.")


def services_menu():
    """Меню сервисов."""

    print("\nСервисы:")
    print("1. Анализ кешбэка по категориям")
    print("0. Назад")

    choice = input("Выберите действие: ")

    if choice == "1":
        year = int(input("Введите год: "))
        month = int(input("Введите месяц: "))

        data = get_transactions_from_xlsx(
            "data/operations.xlsx"
        )

        result = analyze_categories_cashback(
            data,
            year,
            month,
        )

        print("\nКешбэк по категориям:")
        print(result)

    elif choice == "0":
        return

    else:
        print("Некорректный пункт меню.")


def reports_menu():
    """Меню отчетов."""

    print("\nОтчеты:")
    print("1. Траты по категории за последние 3 месяца")
    print("0. Назад")

    choice = input("Выберите действие: ")

    if choice == "1":
        category = input("Введите категорию: ")
        date = input(
            "Введите конечную дату "
            "(ДД.ММ.ГГГГ): "
        )

        data = get_transactions_from_xlsx(
            "data/operations.xlsx"
        )

        data["Дата операции"] = pd.to_datetime(
            data["Дата операции"],
            dayfirst=True,
        )

        result = spending_by_category(
            data,
            category,
            date,
        )

        print("\nОтчет:")
        print(result.to_string(index=False))

    elif choice == "0":
        return

    else:
        print("Некорректный пункт меню.")


def main():
    """ точка входа, функция консольный хуман интерфейс"""

    while True:
        print("\nПрограмма анализа банковских транзакций")
        print("1. Веб-страницы")
        print("2. Сервисы")
        print("3. Отчеты")
        print("0. Выход")

        choice = input("Выберите пункт: ")

        if choice == "1":
            # Веб-страница
            date = input(
                "Введите дату и время "
                "(YYYY-MM-DD HH:MM:SS): "
            )

            data = get_transactions_from_xlsx(
                "data/operations.xlsx"
            )

            result = main_page(date, data)
            print("\nРезультат:")
            print(result)

        elif choice == "2":
            # Сервис
            year = int(input("Введите год: "))
            month = int(input("Введите месяц: "))

            data = get_transactions_from_xlsx(
                "data/operations.xlsx"
            )

            result = analyze_categories_cashback(
                data,
                year,
                month,
            )

            print("\nРезультат:")
            print(result)

        elif choice == "3":
            # Отчет
            category = input("Введите категорию: ")
            date = input(
                "Введите дату "
                "(ДД.ММ.ГГГГ): "
            )

            data = get_transactions_from_xlsx(
                "data/operations.xlsx"
            )

            result = spending_by_category(
                data,
                category,
                date,
            )

            print("\nРезультат:")
            print(result)

        elif choice == "0":
            print("Программа завершена.")
            break

        else:
            print("Некорректный пункт меню. Попробуйте еще раз.")


# Press the green button in the gutter to run the script.
if __name__ == "__main__":
    main()

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
