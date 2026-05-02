from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional


class AbstractAPI(ABC):
    """Абстрактный класс для работы с API сервисов"""

    @abstractmethod
    def get_country_coordinates(self, country: str) -> Optional[List[str]]:
        """
        Подключение к API Nominatim и получение географических координат страны

        Args:
            country: Название страны (на английском)

        Returns:
            Список координат [южная, северная, западная, восточная] или None при ошибке
        """
        pass

    @abstractmethod
    def get_aeroplanes(self, country: str) -> Optional[Dict[str, Any]]:
        """
        Получение и обработка данных о самолетах в воздушном пространстве страны

        Args:
            country: Название страны

        Returns:
            Словарь с обработанными данными о самолетах или None при ошибке
        """
        pass
