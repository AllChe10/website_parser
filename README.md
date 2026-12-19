# Books to Scrape — парсер каталога и UI-тесты

[![Tests](https://github.com/AllChe10/website_parser/actions/workflows/tests.yml/badge.svg)](https://github.com/AllChe10/website_parser/actions/workflows/tests.yml)

Учебный Python-проект: парсер открытого демонстрационного каталога [Books to Scrape](https://books.toscrape.com/) и UI-проверки того же сайта в браузере.

## Возможности

- Загружает страницы каталога с помощью `requests`.
- Разбирает HTML через `BeautifulSoup`.
- Собирает название книги, цену, рейтинг от 1 до 5 и ссылку на книгу.
- Переходит по страницам каталога с ограничением количества страниц.
- Повторяет запрос до трёх раз при сетевой ошибке.
- Сохраняет результаты в `result.csv`.
- Проверяет парсинг, загрузку страниц и обработку ошибок с помощью `pytest` — 23 теста.
- Проверяет каталог в браузере через Playwright — 7 тестов: заголовок страницы, переход в Travel, состав Travel, карточку товара, следующую страницу и параметризованную проверку первого товара на главной и второй странице. Классы страниц вынесены в `ui/pages/pages.py` (Page Object).
- Запускает тесты в GitHub Actions при push и pull request: job `test` для парсера и job `ui` для Playwright. Trace и скриншоты упавших UI-тестов сохраняются артефактом.

## Технологии

- Python
- requests
- Beautiful Soup 4
- csv из стандартной библиотеки
- pytest
- Playwright (`pytest-playwright`)
- GitHub Actions

## Установка

```powershell
git clone https://github.com/AllChe10/website_parser.git
Set-Location .\website_parser
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m playwright install chromium
```

## Запуск парсера

```powershell
.\.venv\Scripts\python.exe main.py
```

По умолчанию парсер обрабатывает до четырёх страниц. Результат сохраняется в `result.csv` в текущей папке.

## Запуск тестов

Тесты парсера:

```powershell
.\.venv\Scripts\python.exe -m pytest -v test_parser.py
```

UI-тесты Playwright (по умолчанию браузер без окна; с окном добавляется `--headed`):

```powershell
.\.venv\Scripts\python.exe -m pytest -v ui
.\.venv\Scripts\python.exe -m pytest -v ui --headed
```

Все тесты вместе:

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

В `pytest.ini` для Playwright включены trace и скриншоты только для упавших тестов, файлы складываются в `artifacts\<папка теста>\`. Открыть trace:

```powershell
.\.venv\Scripts\python.exe -m playwright show-trace artifacts\<папка теста>\trace.zip
```

## CI

Workflow `.github/workflows/tests.yml` запускается на push и pull request и содержит две job:

- `test` — 23 теста парсера;
- `ui` — установка Chromium с системными зависимостями и 7 UI-тестов Playwright; при падении trace и скриншоты загружаются артефактом `playwright-artifacts`.

Зелёный прогон артефакт не создаёт: файлы сохраняются только для упавших UI-тестов.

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
├── ui/
│   ├── conftest.py
│   ├── pages/
│   │   └── pages.py
│   └── test_books.py
├── .gitignore
├── main.py
├── pytest.ini
├── requirements.txt
├── test_parser.py
└── README.md
```

Проект использует демонстрационный сайт Books to Scrape, предназначенный для практики парсинга. Файл `result.csv` и папка `artifacts/` создаются при запуске и не хранятся в репозитории.
