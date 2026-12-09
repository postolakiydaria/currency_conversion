#!/usr/bin/env python3


class Currency:
    """
    Класс, представляющий валюту.
    """
    def __init__(self, code, name, rate):
        """
        Конструктор класса Currency.
        :param code: Трехбуквенный код валюты
        :param name: Полное название валюты.
        :param rate: Текущий курс валюты по отношению к рублю.
        """
        self._code = code
        self._name = name
        self._rate = rate

    @property
    def code(self):
        """
        Возвращает код валюты.
        :return: Код валюты.
        """
        return self._code

    @property
    def name(self):
        """
        Возвращает название валюты.
        :return: Название валюты.
        """
        return self._name

    @property
    def rate(self):
        """
        Возвращает текущий курс валюты.
        :return: Курс валюты.
        """
        return self._rate

    @rate.setter
    def rate(self, new_rate):
        """
        Обновляет курс валюты с проверкой на отрицательное значение.
        :param new_rate: Новый курс.
        :raises ValueError: Если новый курс меньше или равен нулю.
        """
        if new_rate <= 0:
            raise ValueError("Курс валюты должен быть больше нуля!")
        self._rate = new_rate

    def __str__(self):
        """
        Возвращает строковое представление валюты для красивого вывода.
        :return: Строка с информацией о валюте.
        """
        return f"{self._code} ({self._name}): {self._rate} руб."

if __name__ == '__main__':
    pass
