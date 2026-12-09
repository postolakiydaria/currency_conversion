#!/usr/bin/env python3 


import argparse
import importlib.util
import site
from pathlib import Path

for sp in site.getsitepackages() + [site.getusersitepackages]:
    pkg_init = Path(sp) / "currency_conversion" / "__init__.py"
    if pkg_init.exists():
        spec = importlib.util.spec_from_file_location("currency_conversion", pkg_init, submodule_search_locations=[str(pkg_init.parent)],)
        currency_conversion = importlib.util.module_from_spec(spec)
        importlib.util.sys.modules["currency_conversion"] = currency_conversion
        spec.loader.exec_module(currency_conversion)
        break

if __name__ == '__main__':

    exchange = currency_conversion.ExchangeRate()
    converter = currency_conversion.Converter(exchange)

    parser = argparse.ArgumentParser(prog="currency-converter",
                                     description="Утилита для конвертации валют и управления курсами.",
                                     epilog="Спасибо за использование!")

    subparsers = parser.add_subparsers(dest="command", help="Доступные команды")
    subparsers.add_parser("rates", help="Показать текущие курсы всех валют")

    parser_update = subparsers.add_parser("update", help="Обновить курс валюты")
    parser_update.add_argument("code", type=str, help="Код валюты (например, USD)")
    parser_update.add_argument("rate", type=float, help="Новый курс")

    parser_convert = subparsers.add_parser("convert", help="Конвертировать сумму")
    parser_convert.add_argument("amount", type=float, help="Сумма для конвертации")
    parser_convert.add_argument("from_code", type=str, help="Код исходной валюты")
    parser_convert.add_argument("to_code", type=str, help="Код целевой валюты")

    parser_add = subparsers.add_parser("add", help="Добавить новую валюту")
    parser_add.add_argument("code", type=str, help="Код новой валюты")
    parser_add.add_argument("name", type=str, help="Название новой валюты")
    parser_add.add_argument("rate", type=float, help="Начальный курс")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
    else:
        try:
            if args.command == "rates":
                exchange.show_all_rates()
            elif args.command == "update":
                exchange.update_rate(args.code.upper(), args.rate)
                print(f"Курс {args.code.upper()} успешно обновлен на {args.rate}")
            elif args.command == "add":
                exchange.add_currency(args.code.upper(), args.name, args.rate)
                print(f"Валюта {args.code.upper()} успешно добавлена!")
            elif args.command == "convert":
                result = converter.convert(args.from_code.upper(), args.to_code.upper(), args.amount)

                print("\nРЕЗУЛЬТАТ КОНВЕРТАЦИИ")
                print(f"Вы конвертируете: {result['original_amount']} {result['from_code']}")
                print(f"Сумма в рублях: {result['amount_in_rub']:.2f} RUB")
                print(f"Комиссия (2%): {result['commission_in_rub']:.2f} RUB")
                print(f"Вы получаете: {result['final_amount']:.2f} {result['to_code']}")

        except (ValueError, KeyError) as e:
            print(f"Ошибка: {e}")
