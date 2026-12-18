### Структура проекта

```text
project/
├── README.md
├── report.md
├── requirements.txt
├── src/
│   ├── __init__.py
│   └── service.py
└── tests/
    └── test_service.py
```

### Требования

- Python 3.10 или новее;
- pytest 8.3.3;
- `unittest.mock` — входит в стандартную библиотеку Python.

### Установка зависимостей

Откройте терминал в корневой папке проекта и выполните:

```bash
python -m pip install -r requirements.txt
```

### Запуск тестов

```bash
python -m pytest -v
```