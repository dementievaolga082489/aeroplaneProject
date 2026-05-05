from src.aeroplane import Aeroplane


def test_aeroplane_init(plane1):
    """Тестирование инициализации"""
    assert plane1.callsign == "SU123"
    assert plane1.country == "Russian Federation"
    assert plane1.velocity == 250
    assert plane1.baro_altitude == 10000


def test_cast_to_object_list_valid_data(api_data):
    """Тест преобразования корректных данных API"""

    result = Aeroplane.cast_to_object_list(api_data)

    assert result[0].callsign == "SWR438A"
    assert result[0].country == "Switzerland"
    assert result[0].velocity == 189.7
    assert result[0].baro_altitude == 4267.2


def test_comparison_operators(plane1, plane2):
    """Тест операторов сравнения"""
    same_altitude = Aeroplane("XX999", "France", 200, 10000)

    # Равенство
    assert plane1 == same_altitude
    assert plane1 != plane2

    # Меньше
    assert plane2 < plane1  # 8500 < 10000

    # Больше
    assert plane1 > plane2  # 10000 > 8500

    # Меньше или равно
    assert plane2 <= plane1
    assert plane1 <= same_altitude

    # Больше или равно
    assert plane1 >= plane2
    assert plane1 >= same_altitude


def test_str_method(plane1):
    """Тест строкового представления"""
    expected = "Aeroplane: SU123 (Russian Federation) | Скорость: 250 м/с | Высота: 10000 м"
    assert str(plane1) == expected


def test_repr_method(plane1):
    """Тест представления для отладки"""
    expected = "Aeroplane(callsign='SU123', country='Russian Federation', velocity=250, baro_altitude=10000)"
    assert repr(plane1) == expected


def test_to_dict(plane1):
    """Тест преобразования в словарь"""
    expected = {
        "callsign": "SU123",
        "country": "Russian Federation",
        "velocity": 250,
        "baro_altitude": 10000,
    }
    assert plane1.to_dict() == expected


def test_all_aeroplanes_list(plane1, plane2):
    """Тест добавления самолетов в общий список"""

    assert len(Aeroplane.all_aeroplanes) == 2
    assert plane1 in Aeroplane.all_aeroplanes
    assert plane2 in Aeroplane.all_aeroplanes


def test_comparison_with_non_aeroplane_returns_not_implemented(plane2):
    """Тест: сравнение с объектом не-Aeroplane возвращает NotImplemented"""

    # Проверяем, что сравнение с другими типами не вызывает ошибку
    # и возвращает NotImplemented (через __eq__, __lt__, и т.д.)
    result_eq = plane2.__eq__(1)
    assert result_eq == NotImplemented

    result_lt = plane2.__lt__(1)
    assert result_lt == NotImplemented

    result_le = plane2.__le__(1)
    assert result_le == NotImplemented

    result_gt = plane2.__gt__(1)
    assert result_gt == NotImplemented

    result_ge = plane2.__ge__(1)
    assert result_ge == NotImplemented
