# BUG-001. Главная страница загружает jQuery по HTTP (Mixed Content) — браузер блокирует скрипт

- Дата: 2026-12-08
- Страница: https://books.toscrape.com/

## Окружение

Google Chrome 158.0.8127.108 (официальная сборка, 64 бит, cohort: Stable), Windows 10, страница открыта по HTTPS.

## Предусловия

Доступен сайт https://books.toscrape.com/. DevTools закрыты.

## Шаги воспроизведения

1. Открыть DevTools → Network.
2. Перезагрузить страницу (Ctrl+R) — журнал должен заполниться при открытой панели.
3. Найти строку `jquery.min.js` с адресом `http://ajax.googleapis.com/...` (подсвечена красным).
4. Кликнуть по ней → Headers → General: проверить Status и Remote Address.
5. Перейти в Console: проверить сообщение о Mixed Content.

## Фактический результат

У запроса `http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js` статус `blocked:mixed-content`, HTTP-статуса и Remote Address нет — запрос не дошёл до сети.

В Console: `Mixed Content: The page at 'https://books.toscrape.com/' was loaded over HTTPS, but requested an insecure script 'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js'. This request has been blocked; the content must be served over HTTPS.`

Страница работает: срабатывает фолбэк — локальная копия `static/oscar/js/jquery/jquery-1.9.1.min.js` загружается со статусом 200, `typeof $` возвращает `'function'`.

## Ожидаемый результат

jQuery загружается по HTTPS и не блокируется; в Console нет сообщения о Mixed Content.

## Критичность и приоритет

Критичность Low, приоритет Low.

Пользователь дефект не замечает: при недоступности основной ссылки jQuery подхватывается из локальной копии, функциональность сохранена. Риски: при недоступности локального файла скрипт не загрузится совсем; сама небезопасная ссылка `http://` — замечание по безопасности.
