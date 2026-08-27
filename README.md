# Yandex Scooter Autotest

Финальный проект курса «Инженер по тестированию расширенный», 46-я когорта.
Автор: Сергей Остапчук.

## Состав проекта

- `task_1_courier_orders.sql` — SQL-запрос задания 1 (логины курьеров и количество заказов в статусе «В доставке»);
- `task_2_order_statuses.sql` — SQL-запрос задания 2 (трекеры заказов и их статусы);
- `tests/` — автотесты API сервиса аренды самокатов;
- `Скрин.png` — скриншот результата запуска тестов.

## Требования

- Python 3.10+;
- библиотеки `requests` и `pytest` (см. `requirements.txt`).

## Подготовка к запуску

1. Клонируй репозиторий: `git clone https://github.com/ostap086-code/yandex-scooter-final.git`
2. Установи зависимости: `pip install -r requirements.txt`

## Запуск тестов

Из корня проекта выполни в терминале: `pytest tests -v` (или `py -m pytest tests -v`)

## Структура проекта

- `tests/config.py` — константы (адрес сервера);
- `tests/data.py` — тестовые данные;
- `tests/api_client.py` — технические методы для работы с API;
- `tests/test_order_api.py` — тесты.