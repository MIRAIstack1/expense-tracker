# все что связано с консолью: меню, ввод, вывод


def show_menu():
    print()
    print("1 - Добавить расход")
    print("2 - Список расходов")
    print("3 - Статистика")
    print("0 - Выход")
    return input("Выберите пункт: ")


def read_expense():
    # сумма вводится пока не введут число
    while True:
        text = input("Сумма: ").replace(",", ".")
        try:
            amount = float(text)
            break
        except ValueError:
            print("Сумма должна быть числом")
    # категория обычным текстом, пустую не берем
    while True:
        category = input("Категория: ").strip()
        if category != "":
            break
        print("Категория не может быть пустой")
    note = input("Комментарий: ")
    return amount, category, note


def print_expenses(expenses):
    if len(expenses) == 0:
        print("Расходов пока нет")
        return
    n = 1
    for e in expenses:
        print(n, e["amount"], e["category"], e["note"])
        n += 1


def print_stats(total, by_category):
    print("Общая сумма:", total)
    for category in by_category:
        print(category + ":", by_category[category])
