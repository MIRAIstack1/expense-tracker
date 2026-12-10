# модуль расходов, все расходы лежат в списке словарей


def add_expense(expenses, amount, category, note):
    # сумма должна быть больше нуля
    if amount <= 0:
        raise ValueError("Сумма должна быть больше нуля")
    expense = {"amount": amount, "category": category, "note": note}
    expenses.append(expense)
    return expense


def get_categories(expenses):
    # категории без повторов
    result = []
    for e in expenses:
        if e["category"] not in result:
            result.append(e["category"])
    return result
