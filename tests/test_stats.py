from stats import total_sum, sum_by_category

# расходы для проверки
EXPENSES = [
    {"amount": 100, "category": "еда", "note": "обед"},
    {"amount": 250, "category": "транспорт", "note": "проездной"},
    {"amount": 50, "category": "еда", "note": "кофе"},
]


def test_total_sum():
    # 100 + 250 + 50 = 400
    assert total_sum(EXPENSES) == 400


def test_sum_by_category():
    result = sum_by_category(EXPENSES)
    assert result == {"еда": 150, "транспорт": 250}
    # сумма по категориям равна общей сумме
    assert sum(result.values()) == total_sum(EXPENSES)


def test_total_sum_empty():
    # граничный случай: расходов нет, должен быть 0 а не ошибка
    assert total_sum([]) == 0


def test_sum_by_category_empty():
    # граничный случай: пустой список дает пустой словарь
    assert sum_by_category([]) == {}
