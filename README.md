# Books to Scrape — парсер каталога книг

[![Tests](https://github.com/AllChe10/website_parser/actions/workflows/tests.yml/badge.svg)](https://github.com/AllChe10/website_parser/actions/workflows/tests.yml)

Учебный Python-проект для сбора данных из открытого демонстрационного каталога [Books to Scrape](https://books.toscrape.com/).

## Возможности

- Загружает страницы каталога с помощью `requests`.
- Разбирает HTML через `BeautifulSoup`.
- Собирает название книги, цену, рейтинг от 1 до 5 и ссылку на книгу.
- Переходит по страницам каталога с ограничением количества страниц.
- Повторяет запрос до трёх раз при сетевой ошибке.
- Сохраняет результаты в `result.csv`.
- Проверяет парсинг, загрузку страниц и обработку ошибок с помощью `pytest`.
- Запускает тесты в GitHub Actions при push и pull request.

## Технологии

- Python
- requests
- Beautiful Soup 4
- csv из стандартной библиотеки
- pytest
- GitHub Actions

## Установка

```powershell
git clone https://github.com/AllChe10/website_parser.git
Set-Location .\website_parser
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Запуск парсера

```powershell
.\.venv\Scripts\python.exe main.py
```

По умолчанию парсер обрабатывает до четырёх страниц. Результат сохраняется в `result.csv` в текущей папке.

## Запуск тестов

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

## Ручное тестирование

Каталог проверялся вручную через DevTools: Network и Console. Проверки собраны в чек-лист [`checklists/catalogue.md`](checklists/catalogue.md). Найденные в самом сайте дефекты записаны в [`bugs/`](bugs/README.md) в формате баг-репортов — сейчас их два: `BUG-001` (jQuery загружается по HTTP и блокируется браузером как Mixed Content) и `BUG-002` (кнопка «Add to basket» не добавляет товар, а перезагружает страницу).

Те же дефекты заведены в учебном трекере YouTrack: [`BTS-2`](https://allche.youtrack.cloud/issue/BTS-2) — кнопка «Add to basket» и [`BTS-3`](https://allche.youtrack.cloud/issue/BTS-3) — Mixed Content с jQuery. Проект [открыт для чтения без учётной записи](https://allche.youtrack.cloud/projects/BTS).

## Структура проекта

```text
website_parser/
├── .github/
│   └── workflows/
│       └── tests.yml
├── bugs/
│   ├── README.md
│   ├── BUG-001-mixed-content-jquery.md
│   └── BUG-002-add-to-basket-button.md
├── checklists/
│   ├── README.md
│   └── catalogue.md
├── .gitignore
├── main.py
├── requirements.txt
├── test_parser.py
└── README.md
```

Проект использует демонстрационный сайт Books to Scrape, предназначенный для практики парсинга. Файл `result.csv` создаётся при запуске и не хранится в репозитории.
