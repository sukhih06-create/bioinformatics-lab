# REVC — Reverse Complement

**Источник:** http://rosalind.info/problems/revc/

## Условие (своими словами)

Дана ДНК-строка в FASTA-формате (строка `>` + последовательность). Вернуть обратный комплемент: перевернуть строку и заменить каждый нуклеотид на комплементарный (A↔T, C↔G).

## Пример

```
Input:  AAAACCCGGT
Output: ACCGGGTTTT
```

## Решение

`revc.py`, запуск: `python revc.py data/sample.txt` (или FASTA-файл).

## Тесты

`test_revc.py`: эталонный пример Rosalind + инволютивность (rc(rc(s)) = s) + корректность комплементов по всем нуклеотидам.
