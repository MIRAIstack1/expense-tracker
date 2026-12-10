# запуск программы, расходы хранятся в памяти пока она работает
from expenses import add_expense
from stats import total_sum, sum_by_category
from ui import show_menu, read_expense, print_expenses, print_stats


def main():
    expenses = []
    while True:
        choice = show_menu()
        if choice == "1":
            amount, category, note = read_expense()
            try:
                add_expense(expenses, amount, category, note)
                print("Расход добавлен")
            except ValueError as err:
                print(err)
        elif choice == "2":
            print_expenses(expenses)
        elif choice == "3":
            try:
                print_stats(total_sum(expenses), sum_by_category(expenses))
            except NotImplementedError:
                print("Статистика пока не готова")
        elif choice == "0":
            break
        else:
            print("Нет такого пункта")


if __name__ == "__main__":
    main()
