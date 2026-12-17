# Проверка бронирований аудиторий

Проверяет пересечения интервалов в минутах от полуночи за один день. Смежные занятия допустимы.

Из каталога проекта в Python 3.12 выполните

```sh
python rooms.py
python rooms.py --sample -o input.json
python rooms.py input.json --describe
python rooms.py input.json --json
python rooms.py input.json -o report.csv
```

Без аргументов используется встроенный пример. На вход принимаются массив JSON или CSV с заголовками в UTF-8. Флаг `--find` ищет подстроку в отчёте, `--limit` ограничивает число строк. Выходной файл должен быть новым.

[Документ ревью](REVIEW.md)
