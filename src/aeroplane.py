from typing import Any, Dict, List


class Aeroplane:
    """Класс для работы с информацией о самолетах"""

    # Список для хранения всех созданных самолетов
    all_aeroplanes: List["Aeroplane"] = []

    def __init__(
        self, callsign: str = None, country: str = None, velocity: float = None, baro_altitude: float = None
    ) -> None:
        self.callsign = callsign.strip() if callsign else "N/A"
        self.country = country if country else "Unknown"
        self.velocity = velocity if velocity is not None else 0
        self.baro_altitude = baro_altitude if baro_altitude is not None else 0

        # Добавляем текущий самолет в общий список
        Aeroplane.all_aeroplanes.append(self)

    @classmethod
    def cast_to_object_list(cls, country_aeroplanes: Dict[str, Any]) -> List["Aeroplane"]:
        """
        Преобразование ответа API в список объектов Aeroplane

        Args:
            country_aeroplanes: данные от API OpenSky (словарь с ключом 'states')

        Returns:
            Список объектов Aeroplane
        """
        # Очищаем предыдущий список
        cls.all_aeroplanes.clear()

        # Проверяем, что данные корректны
        if not country_aeroplanes or "states" not in country_aeroplanes:
            return []

        # Проходим по каждому самолету в ответе API
        for item in country_aeroplanes["states"]:
            # Извлекаем данные из ответа API
            callsign = item[1].strip() if item[1] else "N/A"
            country = item[2]
            velocity = item[9] if len(item) > 9 else None
            baro_altitude = item[7] if len(item) > 7 else None

            # Создаем объект Aeroplane (автоматически добавляется в all_aeroplanes)
            cls(callsign, country, velocity, baro_altitude)

        return cls.all_aeroplanes

    # ВСЕ МАГИЧЕСКИЕ МЕТОДЫ ДЛЯ ВЫСОТЫ
    def __eq__(self, other) -> bool:
        if not isinstance(other, Aeroplane):
            return NotImplemented
        return self.baro_altitude == other.baro_altitude

    def __lt__(self, other) -> bool:
        """Меньше по высоте"""
        if not isinstance(other, Aeroplane):
            return NotImplemented
        return self.baro_altitude < other.baro_altitude

    def __le__(self, other) -> bool:
        """Меньше или равно по высоте"""
        if not isinstance(other, Aeroplane):
            return NotImplemented
        return self.baro_altitude <= other.baro_altitude

    def __gt__(self, other) -> bool:
        """Больше по высоте"""
        if not isinstance(other, Aeroplane):
            return NotImplemented
        return self.baro_altitude > other.baro_altitude

    def __ge__(self, other) -> bool:
        """Больше или равно по высоте"""
        if not isinstance(other, Aeroplane):
            return NotImplemented
        return self.baro_altitude >= other.baro_altitude

    # Дополнительные методы
    def __str__(self) -> str:
        """Строковое представление самолета"""
        return (
            f"Aeroplane: {self.callsign} ({self.country}) | Скорость: "
            f"{self.velocity} м/с | Высота: {self.baro_altitude} м"
        )

    def __repr__(self) -> str:
        """Представление для отладки"""
        return (
            f"Aeroplane(callsign='{self.callsign}', country='{self.country}', "
            f"velocity={self.velocity}, baro_altitude={self.baro_altitude})"
        )

    def to_dict(self) -> Dict[str, Any]:
        """Преобразование в словарь"""
        return {
            "callsign": self.callsign,
            "country": self.country,
            "velocity": self.velocity,
            "baro_altitude": self.baro_altitude,
        }
