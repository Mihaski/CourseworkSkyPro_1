import pandas as pd

from src.reports import get_transactions_from_xlsx, save_report_default, save_report_filename, spending_by_category


def test_spending_by_category():
    data = pd.DataFrame(
        {
            "Дата операции": pd.to_datetime(
                [
                    "2021-12-20",
                    "2021-11-20",
                    "2021-10-20",
                    "2021-08-20",
                ]
            ),
            "Категория": [
                "Супермаркеты",
                "Супермаркеты",
                "Супермаркеты",
                "Супермаркеты",
            ],
            "Сумма операции": [
                -100.00,
                -200.00,
                -300.00,
                -400.00,
            ],
        }
    )

    result = spending_by_category(
        data,
        "Супермаркеты",
        "2021-12-20",
    )

    assert len(result) == 3
    assert result["Сумма операции"].tolist() == [
        -100.00,
        -200.00,
        -300.00,
    ]


def test_spending_by_category_only_category():
    data = pd.DataFrame(
        {
            "Дата операции": pd.to_datetime(
                [
                    "2021-12-20",
                    "2021-12-20",
                ]
            ),
            "Категория": [
                "Супермаркеты",
                "Ozon",
            ],
            "Сумма операции": [
                -100.00,
                -500.00,
            ],
        }
    )

    result = spending_by_category(
        data,
        "Супермаркеты",
        "2021-12-20",
    )

    assert len(result) == 1
    assert result.iloc[0]["Категория"] == "Супермаркеты"


def test_get_transactions_from_xlsx(tmp_path):
    data = pd.DataFrame(
        {
            "Дата операции": [
                "20.12.2021",
                "21.12.2021",
            ],
            "Категория": [
                "Супермаркеты",
                "Ozon",
            ],
            "Сумма операции": [
                -100.00,
                -200.00,
            ],
        }
    )

    file_path = tmp_path / "transactions.xlsx"

    data.to_excel(
        file_path,
        index=False,
    )

    result = get_transactions_from_xlsx(str(file_path))

    assert not result.empty
    assert len(result) == 2
    assert list(result.columns) == list(data.columns)


def test_get_transactions_from_xlsx_file_not_found():
    result = get_transactions_from_xlsx("file_that_does_not_exist.xlsx")

    assert result.empty


def test_save_report_default(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    @save_report_default
    def test_function():
        return "Тестовый отчёт"

    result = test_function()

    assert result == "Тестовый отчёт"

    report_file = tmp_path / "report.txt"

    assert report_file.exists()
    assert report_file.read_text(encoding="utf-8") == "Тестовый отчёт"


def test_save_report_filename(tmp_path):
    report_file = tmp_path / "my_report.txt"

    @save_report_filename(str(report_file))
    def test_function():
        return "Мой отчёт"

    result = test_function()

    assert result == "Мой отчёт"
    assert report_file.exists()
    assert report_file.read_text(encoding="utf-8") == "Мой отчёт"
