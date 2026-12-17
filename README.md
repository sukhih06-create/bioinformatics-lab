# bioinformatics-lab

Репозиторий практики к учебному плану (`../bioinformatika/plan-q1.md`): задачи Rosalind и мини-проекты. Принцип: **каждая задача = одна папка + один коммит с тестами**.

## Правила

1. Каждая задача Rosalind — папка `problems/rosalind/<ID>/` (ID — код задачи, например `REVC`): условие в `README.md`, решение в `<id>.py`, тесты в `test_<id>.py`, примеры вход/ответ в `data/`.
2. Рабочий цикл задачи:
   - скопировать `problems/rosalind/_template/` → `<ID>/`;
   - переписать условие своими словами + вставить пример из Rosalind;
   - решить (`<id>.py`), дописать тесты: эталонный пример + свой тест свойства/крайнего случая;
   - `pytest problems/rosalind/<ID> -q` — зелёно;
   - коммит: `<ID>: passed (sample + <что ещё проверено>)`;
   - строка в `problems/rosalind/TRACKER.md`.
3. Сырые загрузки (геномы, SRA, PDB) — в `data/raw/` (в git не попадает), скачивания помечать в README задачи (URL, дата).
4. Мини-проекты (П1–П5 из плана) — папки `projects/<имя>/` со своим README в стиле мини-статьи: зачем → данные → метод → результат/что сломалось.

## Окружение

```bash
# один из вариантов менеджера: miniconda или micromamba
conda env create -f environment.yml
conda activate bio
pytest -q
```

Без conda подойдёт любой Python ≥ 3.11 с `numpy pandas biopython jupyter pytest`.

## Структура

```
bioinformatics-lab/
├── environment.yml          # conda-окружение bio
├── pytest.ini               # pytest ищет тесты в problems/
├── problems/rosalind/
│   ├── _template/           # шаблон новой задачи
│   ├── TRACKER.md           # таблица прогресса
│   └── REVC/                # пример готовой задачи
├── projects/                # мини-проекты (пока пусто)
└── data/raw/                # загрузки (gitignore)
```

## Проверка, что всё живое

```bash
pytest -q                          # тесты REVC должны пройти
python problems/rosalind/REVC/revc.py   # напечатает ACCGGGTTTT
```
