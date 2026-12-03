#!/bin/bash

echo "1. Показ текущих курсов"
python bin/conversion.py rates

echo ""
echo "2. Конвертация 100 USD в EUR"
python bin/conversion.py convert 100 USD EUR

echo ""
echo "3. Обновление курса USD на 95.0"
python bin/conversion.py update USD 95.0

echo ""
echo "4. Добавление новой валюты CHF"
python bin/conversion.py add CHF Франк 105.0

echo ""
echo "5. Проверка ошибки (несуществующая валюта)"
python bin/conversion.py convert 100 USD XXX
