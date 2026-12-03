#!/bin/bash

echo "1. Показ текущих курсов"
conversion.py rates

echo ""
echo "2. Конвертация 100 USD в EUR"
conversion.py convert 100 USD EUR

echo ""
echo "3. Обновление курса USD на 95.0"
conversion.py update USD 95.0

echo ""
echo "4. Добавление новой валюты CHF"
conversion.py add CHF Франк 105.0

echo ""
echo "5. Проверка ошибки (несуществующая валюта)"
conversion.py convert 100 USD XXX
