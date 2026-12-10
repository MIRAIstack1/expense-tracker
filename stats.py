# модуль статистики: общая сумма и сумма по категориям


def total_sum(expenses):
    # складываем суммы всех расходов, если список пустой то будет 0
    total = 0.0
    for e in expenses:
        total += e["amount"]
    return total


def sum_by_category(expenses):
    # словарь {категория: сумма}
    result = {}
    for e in expenses:
        category = e["category"]
        if category not in result:
            result[category] = 0.0
        result[category] += e["amount"]
    return result
