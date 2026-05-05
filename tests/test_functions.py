from unittest.mock import patch

from src.aeroplane import Aeroplane
from src.functions import (dict_list_to_aeroplane_list, dict_to_aeroplane, get_aeroplanes_by_altitude,
                           get_top_aeroplanes, sort_aeroplanes)


def test_dict_to_aeroplane_complete_data(plane_dict):
    """Тест преобразования полного словаря"""
    result = dict_to_aeroplane(plane_dict)

    assert isinstance(result, Aeroplane)
    assert result.callsign == "AFL123"
    assert result.country == "Russian Federation"
    assert result.velocity == 850.5
    assert result.baro_altitude == 10500.0


def test_dict_list_to_aeroplane_list_with_data(planes_dict_list):
    """Тест преобразования списка словарей"""

    result = dict_list_to_aeroplane_list(planes_dict_list)

    assert len(result) == 3
    assert all(isinstance(plane, Aeroplane) for plane in result)
    assert result[0].callsign == "AFL123"
    assert result[1].callsign == "DLH456"
    assert result[2].callsign == "AFR789"


def test_filter_with_valid_range(sample_planes):
    """Тест фильтрации по высоте"""
    result = get_aeroplanes_by_altitude(sample_planes, "8000-12000")

    assert len(result) == 3
    assert all(8000 <= plane.baro_altitude <= 12000 for plane in result)
    assert [p.baro_altitude for p in result] == [8000, 10000, 12000]


def test_filter_with_none_range(sample_planes):
    """Тест фильтрации с None"""
    result = get_aeroplanes_by_altitude(sample_planes, None)

    assert result == sample_planes


@patch("builtins.print")
def test_filter_with_error_handling(mock_print, sample_planes):
    """Тест обработки ошибок"""
    # Передаем некорректные данные которые вызовут ошибку
    result = get_aeroplanes_by_altitude(sample_planes, "abc-def")

    # Должна быть вызвана печать ошибки
    mock_print.assert_called_once()
    assert "Ошибка при фильтрации по высоте" in mock_print.call_args[0][0]
    # Должен вернуть исходный список
    assert result == sample_planes


def test_sort_aeroplanes(sample_planes):
    """Тест сортировки по убыванию"""

    result = sort_aeroplanes(sample_planes)

    # reverse=True означает сортировку по убыванию
    assert result[0].baro_altitude == 15000
    assert result[1].baro_altitude == 12000
    assert result[2].baro_altitude == 10000
    assert result[3].baro_altitude == 8000
    assert result[4].baro_altitude == 5000


def test_get_top_3(sample_planes):
    """Тест получения топ 3"""

    sorted_planes = sort_aeroplanes(sample_planes)
    result = get_top_aeroplanes(sorted_planes, 3)

    assert len(result) == 3
    assert result[0].baro_altitude == 15000
    assert result[1].baro_altitude == 12000
    assert result[2].baro_altitude == 10000
