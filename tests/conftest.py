import os

import pytest

from src.aeroplane import Aeroplane
from src.aeroplanes_api import AeroplanesAPI
from src.json_saver import JSONSaver


@pytest.fixture(autouse=True)
def clean_aeroplanes_list():
    """Очищает список перед каждым тестом"""
    Aeroplane.all_aeroplanes.clear()
    yield


@pytest.fixture
def plane1():
    return Aeroplane("SU123", "Russian Federation", 250, 10000)


@pytest.fixture
def plane2():
    return Aeroplane("BA456", "UK", 230, 8500)


@pytest.fixture
def plane3():
    return [Aeroplane("SU123", "Russian Federation", 250, 10000), Aeroplane("BA456", "UK", 230, 8500)]


@pytest.fixture
def api_data():
    return {
        "time": 1766142246,
        "states": [
            [
                "4b1812",
                "SWR438A ",
                "Switzerland",
                1766166618,
                1766166618,
                -0.0168,
                51.0888,
                4267.2,
                False,
                189.7,
                129.39,
                14.63,
                None,
                4282.44,
                "2061",
                False,
                0,
            ]
        ],
    }


@pytest.fixture
def api_instance():
    """Фикстура для создания экземпляра API"""
    return AeroplanesAPI()


@pytest.fixture
def country():
    return [{"boundingbox": ["55.0", "60.0", "30.0", "35.0"], "country": "Russian Federation"}]


@pytest.fixture
def aeroplanes_api():
    return {
        "time": 1234567890,
        "states": [
            ["abc123", "Russian Federation", 55.5, 32.5, 10000, 800, 250, "1234"],
            ["def456", "Russian Federation", 56.0, 33.0, 11000, 750, 260, "5678"],
        ],
    }


@pytest.fixture
def plane_dict():
    return {"callsign": "AFL123", "country": "Russian Federation", "velocity": 850.5, "baro_altitude": 10500.0}


@pytest.fixture
def planes_dict_list():
    return [
        {"callsign": "AFL123", "country": "Russian Federation", "velocity": 850, "baro_altitude": 10000},
        {"callsign": "DLH456", "country": "Germany", "velocity": 820, "baro_altitude": 11000},
        {"callsign": "AFR789", "country": "France", "velocity": 880, "baro_altitude": 9500},
    ]


@pytest.fixture
def sample_planes():
    """Фикстура с тестовыми самолетами"""
    return [
        Aeroplane(baro_altitude=5000, callsign="PLN1"),
        Aeroplane(baro_altitude=8000, callsign="PLN2"),
        Aeroplane(baro_altitude=10000, callsign="PLN3"),
        Aeroplane(baro_altitude=12000, callsign="PLN4"),
        Aeroplane(baro_altitude=15000, callsign="PLN5"),
    ]


@pytest.fixture
def temp_file():
    """Фикстура для временного файла"""
    temp_path = "test_aeroplanes_temp.json"
    yield temp_path
    # Очистка после тестов
    if os.path.exists(temp_path):
        os.unlink(temp_path)


@pytest.fixture
def saver(temp_file):
    """Фикстура для экземпляра JSONSaver с временным файлом"""
    return JSONSaver(filename=temp_file)
