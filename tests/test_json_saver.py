import json
import os

from src.json_saver import JSONSaver


def test_init_with_custom_filename(temp_file):
    """Тест инициализации с пользовательским именем файла"""
    saver = JSONSaver(filename=temp_file)
    assert saver.filename == temp_file
    assert os.path.exists(temp_file)


def test_ensure_file_creates_new_file(temp_file):
    """Тест создания файла если он не существует"""
    # Удаляем файл если существует
    if os.path.exists(temp_file):
        os.unlink(temp_file)

    assert not os.path.exists(temp_file)

    saver = JSONSaver(filename=temp_file)

    assert os.path.exists(temp_file)
    with open(temp_file, "r", encoding="utf-8") as f:
        data = json.load(f)
    assert data == []


def test_load_data_from_valid_file(saver, planes_dict_list):
    """Тест загрузки данных из корректного файла"""
    # Сохраняем данные
    with open(saver.filename, "w", encoding="utf-8") as f:
        json.dump(planes_dict_list, f, ensure_ascii=False, indent=4)

    data = saver._load_data()

    assert data == planes_dict_list


def test_save_data_valid(saver, planes_dict_list):
    """Тест сохранения корректных данных"""
    saver._save_data(planes_dict_list)

    with open(saver.filename, "r", encoding="utf-8") as f:
        loaded_data = json.load(f)

    assert loaded_data == planes_dict_list
    assert isinstance(loaded_data, list)


def test_add_multiple_aeroplanes(saver, plane3):
    """Тест добавления нескольких самолетов"""
    saver.add_aeroplanes(plane3)

    data = saver._load_data()
    assert data[0]["callsign"] == "SU123"
    assert data[1]["callsign"] == "BA456"


def test_clear_all(saver, plane1, plane2):
    """Тест очистки всего JSON файла"""
    # Сначала добавляем несколько самолетов
    saver.add_aeroplanes([plane1, plane2])

    # Проверяем, что данные добавились
    data_before = saver._load_data()
    assert len(data_before) == 2

    # Очищаем все данные
    saver.clear_all()

    # Проверяем, что файл пустой
    data_after = saver._load_data()
    assert len(data_after) == 0
    assert data_after == []


def test_get_aeroplanes_by_country_case_insensitive(saver, plane1, plane2):
    """Тест поиска по стране (регистронезависимый)"""
    saver.add_aeroplanes([plane1, plane2])

    result = saver.get_aeroplanes(country="russian federation")

    assert len(result) == 1
    assert result[0]["callsign"] == "SU123"
    assert result[0]["country"] == "Russian Federation"
