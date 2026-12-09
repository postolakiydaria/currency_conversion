#!/usr/bin/env python3


import json
from pathlib import Path
try:
    from .constants import INITIAL_CURRENCIES
    from .currency import Currency
except ImportError:
    from constants import INITIAL_CURRENCIES
    from currency import Currency 

class ExchangeRate:
    """
    Класс для управления базой валют и их курсов.
    """
    def __init__(self):
        """
        Конструктор класса ExchangeRate, инициализирующий хранилище данных и загружающий курсы.
        """
        self._data_file = Path.home() / ".currency_conversion_data.json"
        self._currencies = {}
        self._load_data()

    def _load_data(self):
        """
        Загружает данные из JSON-файла. Если файла нет, берет константы.
        """
        try:
            with open(self._data_file, "r", encoding="utf-8") as file:
                data = json.load(file)
                for item in data:
                    self._currencies[item["code"]] = Currency(item["code"], item["name"], item["rate"])
        except FileNotFoundError:
            for item in INITIAL_CURRENCIES:
                self._currencies[item["code"]] = Currency(item["code"], item["name"], item["rate"])
            self._save_data()

    def _save_data(self):
        """
        Сохраняет текущие данные в JSON-файл.
        """
        data = []
        for currency in self._currencies.values():
            data.append({"code": currency.code, "name": currency.name, "rate": currency.rate})
        with open(self._data_file, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)

    def add_currency(self, code, name, rate):
        """
        Добавляет новую валюту в базу.
        :param code: Код новой валюты.
        :param name: Название новой валюты.
        :param rate: Курс новой валюты.
        :raises ValueError: Если валюта с таким кодом уже существует.
        """
        if code in self._currencies:
            raise ValueError(f"Валюта с кодом {code} уже существует в базе!")
        new_currency = Currency(code, name, rate)
        self._currencies[code] = new_currency
        self._save_data()

    def update_rate(self, code, new_rate):
        """
        Обновляет курс существующей валюты.
        :param code: Код валюты для обновления.
        :param new_rate: Новый курс.
        :raises KeyError: Если валюта с таким кодом не найдена.
        """
        if code not in self._currencies:
            raise KeyError(f"Валюта с кодом {code} не найдена!")
        self._currencies[code].rate = new_rate
        self._save_data()

    def get_currency(self, code):
        """
        Возвращает объект валюты по ее коду.
        :param code: Код валюты.
        :return: Объект Currency.
        :rtype: Currency
        :raises KeyError: Если валюта не найдена.
        """
        if code not in self._currencies:
            raise KeyError(f"Валюта с кодом {code} не найдена!")
        return self._currencies[code]

    def show_all_rates(self):
        """
        Выводит на экран список всех доступных валют и их курсов.
        """
        print("\nТЕКУЩИЕ КУРСЫ ВАЛЮТ")
        for currency in self._currencies.values():
            print(currency)

if __name__ == '__main__':
    pass
