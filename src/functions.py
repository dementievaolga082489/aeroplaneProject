from typing import List

from src.aeroplane import Aeroplane


def get_aeroplanes_by_altitude(aeroplanes: List[Aeroplane], altitude_range: str) -> List[Aeroplane]:
    """Фильтрация по диапазону высот"""
    if not altitude_range:
        return aeroplanes

    try:
        parts = altitude_range.replace("-", " ").split()
        if len(parts) == 2:
            min_alt, max_alt = float(parts[0]), float(parts[1])
            # Создаем временные объекты для сравнения
            min_plane = Aeroplane(baro_altitude=min_alt)
            max_plane = Aeroplane(baro_altitude=max_alt)
            return [a for a in aeroplanes if min_plane <= a <= max_plane]
    except (ValueError, AttributeError, TypeError) as e:
        print(f"Ошибка при фильтрации по высоте: {e}")
        pass
    return aeroplanes


def sort_aeroplanes(aeroplanes: List[Aeroplane]) -> List[Aeroplane]:
    """Сортировка по высоте"""
    return sorted(aeroplanes, reverse=True)


def get_top_aeroplanes(aeroplanes: List[Aeroplane], top_n: int) -> List[Aeroplane]:
    """Получение топ N"""
    return aeroplanes[:top_n]


def print_aeroplanes(aeroplanes: List[Aeroplane]) -> None:
    """Вывод самолетов"""
    if not aeroplanes:
        print("Самолеты не найдены")
        return

    print(f"\nНайдено самолетов: {len(aeroplanes)}")
    for i, plane in enumerate(aeroplanes, 1):
        print(f"{i}. {plane}")


def dict_to_aeroplane(plane_dict: dict) -> Aeroplane:
    """Преобразование словаря в объект Aeroplane"""

    return Aeroplane(
        callsign=plane_dict.get("callsign", "N/A"),
        country=plane_dict.get("country", "Unknown"),
        velocity=plane_dict.get("velocity", 0),
        baro_altitude=plane_dict.get("baro_altitude", 0),
    )


def dict_list_to_aeroplane_list(planes_dict_list: list) -> list:
    """Преобразование списка словарей в список объектов Aeroplane"""
    return [dict_to_aeroplane(plane_dict) for plane_dict in planes_dict_list]
