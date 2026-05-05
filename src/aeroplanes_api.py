from typing import Any, Dict, Optional

from requests import get

from src.abstract_api import AbstractAPI


class AeroplanesAPI(AbstractAPI):
    """Класс реализующий работу с API"""

    def __init__(self) -> None:
        self.openstreetmap_url = "https://nominatim.openstreetmap.org/search"
        self.opensky_url = "https://opensky-network.org/api/states/all?"
        self.aeroplanes = None

    def get_country_coordinates(self, country: str) -> list:
        """Получить координаты ограничивающей рамки для указанной страны."""
        # Заголовки с user-agent - обязательный параметр при запросе к nominatim.openstreetmap
        headers_nominatim = {
            "User-Agent": "test-app/1.0",
        }

        # Параметры: формат возвращаемых данных и максимальная длина списка стран в ответе
        params_nominatim = {
            "country": country,
            "format": "json",
            "limit": 1,
        }

        response = get(url=self.openstreetmap_url, params=params_nominatim, headers=headers_nominatim)
        data = response.json()

        # Получаем координаты ограничивающей рамки из ответа
        geo_coordinates = data[0].get("boundingbox")
        return geo_coordinates

    def get_aeroplanes(self, country: str) -> Optional[Dict[str, Any]]:
        """Получить самолёты для указанной страны."""
        # Сначала получаем координаты страны
        geo_coordinates = self.get_country_coordinates(country)

        # Параметры для фильтрации самолетов по их географическим координатам
        params = {
            "lamin": geo_coordinates[0],
            "lamax": geo_coordinates[1],
            "lomin": geo_coordinates[2],
            "lomax": geo_coordinates[3],
        }

        response = get(url=self.opensky_url, params=params)

        self.aeroplanes = response.json()
        return self.aeroplanes
