from abc import ABC, abstractmethod
from typing import Any, Dict, List

from src.aeroplane import Aeroplane


class AbstractFile(ABC):
    """Абстрактный класс для работы с хранилищем данных о самолетах"""

    @abstractmethod
    def add_aeroplanes(self, aeroplane: List[Aeroplane]) -> None:
        """Добавление информации о самолете в хранилище"""
        pass

    @abstractmethod
    def get_aeroplanes(self, **criteria) -> List[Dict[str, Any]]:
        """Получение данных из хранилища по критериям"""
        pass

    @abstractmethod
    def clear_all(self):
        """Удаление информации о самолетах"""
        pass
