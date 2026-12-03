# Currency Conversion

Консольная утилита на Python для конвертации валют, управления курсами и расчета комиссии. Проект оформлен как устанавливаемый пакет и использует CLI (интерфейс командной строки) на базе библиотеки argparse.

## Requirements:

- Python (версия 3.6 и выше)
- Встроенные библиотеки: argparse, json

## Installation:

Для установки пакета выполните команду в корневой папке проекта:

pip install .

## Usage

Чтобы запустить программу и посмотреть доступные команды, используйте:

currency_conversion.py --help

Основные команды программы:

Показать текущие курсы всех валют:
currency_conversion.py rates

Конвертировать сумму:
currency_conversion.py convert <сумма> <код_из> <код_в>
(Пример: currency_conversion.py convert 100 USD EUR)

Обновить курс валюты:
currency_conversion.py update <код_валюты> <новый_курс>
(Пример: currency_conversion.py update USD 95.0)

Добавить новую валюту:
currency_conversion.py add <код_валюты> <название> <курс>
(Пример: currency_conversion.py add CHF Франк 105.0)

## Author

Постолакий Дарья