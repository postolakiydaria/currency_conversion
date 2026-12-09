#!/usr/bin/env python3


try:
    from .constants import COMMISSION_RATE
except ImportError:
    from constants import COMMISSION_RATE

class Converter:
    """
    Класс-калькулятор для конвертации валют с учетом комиссии.
    """
    def __init__(self, exchange_rate):
        """
            Конструктор класса Converter.
            :param exchange_rate: Объект класса ExchangeRate, откуда берутся курсы.
            """
        self._exchange_rate = exchange_rate
        self._commission_rate = COMMISSION_RATE

    def calculate_commission(self, amount_in_rub):
        """
        Рассчитывает размер комиссии в рублях.
        :param amount_in_rub: Сумма в рублях до вычета комиссии.
        :return: Размер комиссии в рублях.
        """
        return amount_in_rub * self._commission_rate

    def convert(self, from_code, to_code, amount):
        """
        Конвертирует сумму из одной валюты в другую с учетом комиссии.
        Логика: переводим исходную валюту в рубли, вычитаем комиссию, переводим рубли в целевую валюту.
        :param from_code: Код исходной валюты (например, "USD").
        :param to_code: Код целевой валюты (например, "EUR").
        :param amount: Сумма для конвертации.
        :return: Словарь с результатами (итоговая сумма, комиссия, сумма без комиссии).
        :raises ValueError: Если сумма отрицательная.
        """
        if amount <= 0:
            raise ValueError("Сумма для конвертации должна быть больше нуля!")
        from_currency = self._exchange_rate.get_currency(from_code)
        to_currency = self._exchange_rate.get_currency(to_code)
        amount_in_rub = amount * from_currency.rate # Переводим исходную сумму в рубли
        commission_in_rub = self.calculate_commission(amount_in_rub)  # Считаем комиссию
        amount_after_commission_rub = amount_in_rub - commission_in_rub  # Вычитаем комиссию
        final_amount = amount_after_commission_rub / to_currency.rate     # Переводим рубли в целевую валюту
        return {"from_code": from_code,
                "to_code": to_code,
                "original_amount": amount,
                "amount_in_rub": amount_in_rub,
                "commission_in_rub": commission_in_rub,
                "final_amount": final_amount}

if __name__ == '__main__':
    pass
