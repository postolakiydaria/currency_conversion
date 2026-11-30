#!/bin/bash

cd "$(dirname "$0")/.." || exit

echo "1. Показ текущих курсов"
python3 bin/project.py rates

echo ""
echo "2. Конвертация 100 USD в EUR"
python3 bin/project.py convert 100 USD EUR

echo ""
echo "3. Обновление курса USD на 95.0"
python3 bin/project.py update USD 95.0

echo ""
echo "4. Добавление новой валюты CHF"
python3 bin/project.py add CHF Франк 105.0

echo ""
echo "5. Проверка ошибки (несуществующая валюта)"
python3 bin/project.py convert 100 USD XXX
