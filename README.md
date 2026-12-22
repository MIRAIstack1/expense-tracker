# expense-tracker

Консольное приложение для учета личных расходов на Python (учебный проект по дисциплине ПРПО).

Можно добавить расход (сумма, категория, комментарий), посмотреть список всех расходов и общую статистику с разбивкой по категориям. Расходы хранятся только в памяти пока программа запущена.

## Команда

Группа 2ИИ1.25:
- **Попов Максим** — бэклог и доска Trello, требования и архитектура, каркас и модули `main.py`, `ui.py`, `stats.py`, настройка GitHub Actions CI и ведение репозитория.
- **Кант Артем** — модуль `expenses.py`, модульные тесты `pytest`, участие в код-ревью и ретроспективе, подготовка документации и презентации.

## Документация и доска задач

- Доска задач (Trello): https://trello.com/b/p1fL5CBl
- Бэклог продукта: [docs/backlog.md](docs/backlog.md)
- Требования и user stories: [docs/requirements.md](docs/requirements.md)
- Архитектура и трассируемость: [docs/architecture.md](docs/architecture.md)
- Ретроспектива: [docs/retro.md](docs/retro.md)

## Структура репозитория

```
expense-tracker/
  main.py                  # запуск программы и консольное меню
  ui.py                    # ввод и вывод в консоли
  expenses.py              # добавление расходов и список категорий
  stats.py                 # общая сумма и сумма по категориям
  requirements.txt         # зависимости для тестов и линтера (pytest, flake8)
  .flake8                  # настройки проверки стиля
  .github/workflows/ci.yml # автоматический запуск flake8 и pytest в GitHub Actions
  tests/
    test_expenses.py       # юнит-тесты для expenses.py
    test_stats.py          # юнит-тесты для stats.py
  docs/
    backlog.md             # бэклог продукта и статусы задач
    requirements.md        # user stories, INVEST и ограничения
    architecture.md        # схема модулей, интерфейсы и трассируемость
    retro.md               # ретроспектива проекта
```

## Запуск приложения

Для работы приложения сторонние библиотеки не нужны, достаточно Python 3:

```bash
python main.py
```

## Тесты и проверка стиля

Установить инструменты для разработки:

```bash
pip install -r requirements.txt
```

Запустить тесты:

```bash
pytest
```

Запустить проверку стиля кода:

```bash
flake8 main.py ui.py expenses.py stats.py tests
```

В репозитории настроен CI (GitHub Actions), который автоматически запускает `flake8` и `pytest` на каждый push и pull request.
