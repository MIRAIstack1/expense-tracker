# Архитектура - Приложение для учета личных расходов

Проект: консольное приложение для учета личных расходов на Python (группа 2ИИ1.25).

## 1. Схема модулей

```
               пользователь (консоль)
                        |
                 ввод / вывод
                        |
          +----------------------------+
          |          main.py           |
          |  main(): expenses = []     |
          |  меню в цикле              |
          +----------------------------+
           |             |            |
           v             v            v
   +-------------+ +--------------+ +-------------+
   |   ui.py     | | expenses.py  | |  stats.py   |
   | меню, ввод, | | список       | | общая сумма,|
   | вывод       | | расходов     | | по          |
   |             | | в памяти     | | категориям  |
   +-------------+ +--------------+ +-------------+
                          ^                ^
                          |                |
                +-------------------+ +-------------------+
                | tests/            | | tests/            |
                | test_expenses.py  | | test_stats.py     |
                +-------------------+ +-------------------+
```

Связи:
- main.py вызывает ui.py чтобы показать меню и прочитать ввод
- main.py передает введенные данные в expenses.py и получает новый расход
- main.py отдает список расходов в stats.py и получает суммы
- main.py отдает список или суммы в ui.py для вывода на экран
- ui.py, expenses.py и stats.py друг друга не импортируют
- tests/test_expenses.py проверяет expenses.py, tests/test_stats.py проверяет stats.py

## 2. Модули

| Модуль | За что отвечает | Получает | Отдает |
|---|---|---|---|
| main.py | запуск, хранит список expenses в памяти, цикл меню | - | вызывает остальные модули |
| ui.py | все что связано с консолью: меню, ввод, вывод | ввод пользователя | строки, числа, текст на экран |
| expenses.py | расходы: создание, добавление в список, категории | список, сумма, категория, комментарий | словарь расхода, список категорий |
| stats.py | простая статистика по расходам | список расходов | числа и словарь |
| tests/test_expenses.py | юнит-тесты pytest для expenses.py | тестовые данные | результат проверок |
| tests/test_stats.py | юнит-тесты pytest для stats.py | тестовые данные | результат проверок |

Один расход - это словарь `{"amount": сумма, "category": категория, "note": комментарий}`. Все расходы лежат в обычном списке `expenses`, он создается в `main()` и живет пока программа работает.

Почему выбрано такое разбиение: у каждого модуля одна задача (высокая связность), а между модулями передаются простые структуры данных - список и словари (низкая связанность). Модули `expenses.py` и `stats.py` не зависят от консольного ввода, поэтому их легко покрыть автотестами в `tests/`.

## 3. Интерфейсы модулей

| Модуль | Функция | Вход | Выход | Ошибки |
|---|---|---|---|---|
| expenses | add_expense(expenses, amount, category, note) | list, float, str, str | dict (добавленный расход) | сумма <= 0 - ValueError |
| expenses | get_categories(expenses) | list | list[str] без повторов | - |
| stats | total_sum(expenses) | list | float (0 если пусто) | - |
| stats | sum_by_category(expenses) | list | dict {категория: сумма} | - |
| ui | show_menu() | - | str (выбранный пункт) | - |
| ui | read_expense() | - (ввод с клавиатуры) | tuple (amount, category, note) | не число или пустая категория - сообщение и повторный ввод |
| ui | print_expenses(expenses) | list | None, печатает список | - |
| ui | print_stats(total, by_category) | float, dict | None, печатает статистику | - |
| main | main() | - | None, работает пока не выбрали выход | неверный пункт - сообщение |

Сигнатуры:

```python
# expenses.py
def add_expense(expenses, amount, category, note): ...   # list, float, str, str -> dict
def get_categories(expenses): ...                        # list -> list[str]

# stats.py
def total_sum(expenses): ...                             # list -> float
def sum_by_category(expenses): ...                       # list -> dict

# ui.py
def show_menu(): ...                                     # -> str
def read_expense(): ...                                  # -> (amount, category, note)
def print_expenses(expenses): ...                        # list -> None
def print_stats(total, by_category): ...                 # float, dict -> None

# main.py
def main(): ...                                          # expenses = [] и цикл меню
```

## 4. Трассируемость

| Требование | Кратко | Модуль | Функция | Тесты |
|---|---|---|---|---|
| US-1 | Добавление расхода | ui, expenses | read_expense(), add_expense(...) | tests/test_expenses.py |
| US-2 | Просмотр списка | ui | print_expenses(expenses) | ручная проверка в консоли |
| US-3 | Категории | expenses, ui | add_expense(..., category, ...), get_categories(expenses), read_expense() | tests/test_expenses.py |
| US-4 | Простая статистика | stats, ui | total_sum(expenses), sum_by_category(expenses), print_stats(...) | tests/test_stats.py |
| US-5 | Меню и выход | ui, main | show_menu(), main() | ручная проверка в консоли |
| О-1 | Python, консоль | main | main() (python main.py) | CI (GitHub Actions) |
| О-2 | Хранение в памяти | main, expenses | expenses = [] в main(), add_expense(...) | tests/test_expenses.py |
| О-3 | Понятные ошибки | ui, expenses, main | read_expense(), add_expense (ValueError), main() | tests/test_expenses.py |

Каждое требование покрыто модулем и функцией, лишних функций без требований нет.
