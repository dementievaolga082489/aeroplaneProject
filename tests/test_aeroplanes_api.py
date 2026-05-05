from unittest.mock import Mock, patch


@patch("src.aeroplanes_api.get")
def test_get_country_coordinates_success(mock_get, country, api_instance):
    """Тест успешного получения координат страны"""
    # Подготовка
    mock_response = Mock()
    mock_response.json.return_value = country
    mock_get.return_value = mock_response

    # Выполнение
    result = api_instance.get_country_coordinates("Russian Federation")

    # Проверки
    assert result == ["55.0", "60.0", "30.0", "35.0"]
    mock_get.assert_called_once()

    # Проверка параметров запроса
    call_args = mock_get.call_args
    assert call_args[1]["params"]["country"] == "Russian Federation"
    assert call_args[1]["params"]["format"] == "json"
    assert call_args[1]["params"]["limit"] == 1
    assert call_args[1]["headers"]["User-Agent"] == "test-app/1.0"


@patch("src.aeroplanes_api.AeroplanesAPI.get_country_coordinates")
@patch("src.aeroplanes_api.get")
def test_get_aeroplanes_success(mock_get, mock_get_coordinates, api_instance, aeroplanes_api):
    """Тест успешного получения самолетов"""
    # Подготовка
    mock_coordinates = ["55.0", "60.0", "30.0", "35.0"]
    mock_get_coordinates.return_value = mock_coordinates

    mock_response = Mock()
    expected_data = aeroplanes_api
    mock_response.json.return_value = expected_data
    mock_get.return_value = mock_response

    # Выполнение
    result = api_instance.get_aeroplanes("Russian Federation")

    # Проверки
    assert result == expected_data
    assert api_instance.aeroplanes == expected_data

    # Проверка параметров запроса
    mock_get_coordinates.assert_called_once_with("Russian Federation")
    call_args = mock_get.call_args
    assert call_args[1]["params"]["lamin"] == "55.0"
    assert call_args[1]["params"]["lamax"] == "60.0"
    assert call_args[1]["params"]["lomin"] == "30.0"
    assert call_args[1]["params"]["lomax"] == "35.0"
