# VPd03. Авторизация и ключи

Консольное приложение на Python для получения текущей погоды через OpenWeather API.

## Что делает приложение

1. Получает название города или локации из аргументов командной строки или через `input()`.
2. Через OpenWeather Geocoding API определяет координаты найденной локации.
3. Через OpenWeather Current Weather API получает текущую погоду по координатам.
4. Выводит температуру, ощущаемую температуру, описание погоды, влажность и скорость ветра.
5. Обрабатывает ошибки понятными сообщениями без технического traceback.

## Безопасность API-ключа

Реальный API-ключ хранится в локальном файле `.env`:

```env
API_KEY=your_openweather_api_key_here
```

Файл `.env` добавлен в `.gitignore`, поэтому он не должен попадать в GitHub.
В репозитории оставлен только пример `.env.example`.

## Установка и запуск

Создать и активировать виртуальное окружение:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Установить зависимости:

```powershell
pip install -r requirements.txt
```

Создать файл `.env` на основе `.env.example` и добавить свой ключ OpenWeather:

```powershell
Copy-Item .env.example .env
notepad .env
```

Запуск с аргументом:

```powershell
python .\weather_app.py Москва
python .\weather_app.py Новое Бутово
```

Запуск с вводом города после старта:

```powershell
python .\weather_app.py
```

## Пример результата

```text
Запрос пользователя: Новое Бутово
Найденная локация OpenWeather: Жилой комплекс «Новое Бутово», Moscow, RU

Текущая погода:
Температура: 18.4 °C
Ощущается как: 18.5 °C
Описание: пасмурно
Влажность: 82%
Ветер: 6.23 м/с
```

## Файлы проекта

```text
Vpd03/
├── weather_app.py
├── requirements.txt
├── .gitignore
├── .env.example
├── README.md
└── screenshots/
    └── 06_weather_app_terminal_tests.png
```

## Скриншот работы

Скриншот проверки приложения лежит в папке `screenshots`.
