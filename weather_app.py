"""Консольное приложение для получения текущей погоды через OpenWeather API.

Ключ API хранится в локальном файле .env и не попадает в код.
"""

import os
import sys
from typing import Any

import requests
from dotenv import load_dotenv


load_dotenv()

API_KEY = os.getenv("API_KEY")

GEOCODING_URL = "https://api.openweathermap.org/geo/1.0/direct"
WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"


class WeatherAppError(Exception):
    """Понятная ошибка приложения без вывода технического traceback."""


def check_api_key() -> str:
    """Проверяет, что ключ OpenWeather есть в переменных окружения."""
    if not API_KEY:
        raise WeatherAppError(
            "API_KEY не найден. Создай файл .env и добавь туда API_KEY=твой_ключ"
        )

    return API_KEY


def format_location(location: dict[str, Any]) -> str:
    """Формирует понятное название локации из ответа OpenWeather."""
    local_names = location.get("local_names") or {}

    if isinstance(local_names, dict):
        name = local_names.get("ru") or location.get("name", "Без названия")
    else:
        name = location.get("name", "Без названия")

    state = location.get("state")
    country = location.get("country")

    parts = [name]

    if state:
        parts.append(state)

    if country:
        parts.append(country)

    return ", ".join(parts)


def get_coordinates(city: str) -> tuple[float, float, str]:
    """Получает координаты локации через OpenWeather Geocoding API."""
    api_key = check_api_key()

    params = {
        "q": city,
        "limit": 1,
        "appid": api_key,
        "lang": "ru",
    }

    try:
        response = requests.get(GEOCODING_URL, params=params, timeout=10)
    except requests.RequestException as error:
        raise WeatherAppError(
            "Не удалось подключиться к OpenWeather Geocoding API"
        ) from error

    if response.status_code == 401:
        raise WeatherAppError("OpenWeather отклонил API-ключ. Проверь ключ в файле .env")

    if response.status_code != 200:
        raise WeatherAppError(
            f"Ошибка геокодинга. Код ответа сервера: {response.status_code}"
        )

    data: list[dict[str, Any]] = response.json()

    if not data:
        raise WeatherAppError(f"Локация '{city}' не найдена")

    location = data[0]

    latitude = location.get("lat")
    longitude = location.get("lon")

    if latitude is None or longitude is None:
        raise WeatherAppError("OpenWeather вернул ответ без координат")

    found_location = format_location(location)

    return float(latitude), float(longitude), found_location


def get_weather_by_coordinates(lat: float, lon: float) -> dict[str, Any]:
    """Получает текущую погоду по координатам через OpenWeather Current Weather API."""
    api_key = check_api_key()

    params = {
        "lat": lat,
        "lon": lon,
        "appid": api_key,
        "units": "metric",
        "lang": "ru",
    }

    try:
        response = requests.get(WEATHER_URL, params=params, timeout=10)
    except requests.RequestException as error:
        raise WeatherAppError(
            "Не удалось подключиться к OpenWeather Weather API"
        ) from error

    if response.status_code == 401:
        raise WeatherAppError("OpenWeather отклонил API-ключ. Проверь ключ в файле .env")

    if response.status_code != 200:
        raise WeatherAppError(
            f"Ошибка получения погоды. Код ответа сервера: {response.status_code}"
        )

    return response.json()


def print_weather(user_query: str, found_location: str, weather: dict[str, Any]) -> None:
    """Печатает погоду в удобном для пользователя виде."""
    try:
        temperature = weather["main"]["temp"]
        feels_like = weather["main"]["feels_like"]
        humidity = weather["main"]["humidity"]
        wind_speed = weather["wind"]["speed"]
        description = weather["weather"][0]["description"]
    except (KeyError, IndexError, TypeError) as error:
        raise WeatherAppError("В ответе API нет ожидаемых данных о погоде") from error

    print()
    print(f"Запрос пользователя: {user_query}")
    print(f"Найденная локация OpenWeather: {found_location}")
    print()
    print("Текущая погода:")
    print(f"Температура: {temperature:.1f} °C")
    print(f"Ощущается как: {feels_like:.1f} °C")
    print(f"Описание: {description}")
    print(f"Влажность: {humidity}%")
    print(f"Ветер: {wind_speed} м/с")


def get_city_from_user() -> str:
    """Получает город из аргументов командной строки или через input()."""
    if len(sys.argv) > 1:
        return " ".join(sys.argv[1:]).strip()

    return input("Введите город: ").strip()


def main() -> None:
    """Основная функция приложения."""
    try:
        city = get_city_from_user()

        if not city:
            raise WeatherAppError("Название города или локации не может быть пустым")

        lat, lon, found_location = get_coordinates(city)
        weather = get_weather_by_coordinates(lat, lon)

        print_weather(city, found_location, weather)

    except WeatherAppError as error:
        print(f"Ошибка: {error}")

    except KeyboardInterrupt:
        print("\nРабота программы прервана пользователем")

    except EOFError:
        print("\nВвод был завершён без названия города")


if __name__ == "__main__":
    main()
