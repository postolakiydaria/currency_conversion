#!/bin/bash

cd "$(dirname "$0")/.." || exit

echo "1. Показ текущих курсов"
currency_conversion.py rates

echo ""
echo "2. Конвертация 100 USD в EUR"
currency_conversion.py convert 100 USD EUR

echo ""
echo "3. Обновление курса USD на 95.0"
currency_conversion.py update USD 95.0

echo ""
echo "4. Добавление новой валюты CHF"
currency_conversion.py add CHF Франк 105.0

echo ""
echo "5. Проверка ошибки (несуществующая валюта)"
currency_conversion.py convert 100 USD XXX
