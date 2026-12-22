import pytest
from expenses import add_expense, get_categories


def test_add_expense():
    expenses = []
    item = add_expense(expenses, 150, "еда", "обед")
    assert len(expenses) == 1
    assert item == {"amount": 150, "category": "еда", "note": "обед"}
    assert expenses[0]["amount"] == 150
    assert expenses[0]["category"] == "еда"
    assert expenses[0]["note"] == "обед"


def test_add_expense_invalid_amount():
    # сумма 0 или меньше нуля должна вызывать ошибку
    expenses = []
    with pytest.raises(ValueError):
        add_expense(expenses, 0, "еда", "ноль")
    with pytest.raises(ValueError):
        add_expense(expenses, -50, "транспорт", "минус")
    assert expenses == []


def test_get_categories():
    # категории должны вернуться без повторов
    expenses = [
        {"amount": 100, "category": "еда", "note": "обед"},
        {"amount": 200, "category": "транспорт", "note": "такси"},
        {"amount": 80, "category": "еда", "note": "кофе"},
    ]
    assert get_categories(expenses) == ["еда", "транспорт"]


def test_get_categories_empty():
    # граничный случай: пустой список расходов
    assert get_categories([]) == []
