from src.aeroplane import Aeroplane
from src.aeroplanes_api import AeroplanesAPI
from src.functions import (dict_list_to_aeroplane_list, get_aeroplanes_by_altitude, get_top_aeroplanes,
                           print_aeroplanes, sort_aeroplanes)
from src.json_saver import JSONSaver


def user_interaction() -> None:
    api = AeroplanesAPI()
    country = input("Введите название страны: ")
    aeroplanes_data = api.get_aeroplanes(country)

    if aeroplanes_data and "states" in aeroplanes_data:
        print(f"Количество самолетов на территории {country} - {len(aeroplanes_data.get('states', []))} ")
    else:
        print(f"Не удалось получить данные о самолетах для {country}")
        return
    # Преобразование набора данных в список объектов
    aeroplanes = Aeroplane.cast_to_object_list(aeroplanes_data)

    # Сохраняем в JSON
    json_saver = JSONSaver()
    json_saver.clear_all()
    json_saver.add_aeroplanes(aeroplanes)
    # Теперь можно загрузить данные из JSON с фильтрацией
    filter_input = input("Введите названия стран для фильтрации самолетов по стране их регистрации: ")
    # Заменяем запятые на пробелы и разбиваем
    filter_words = filter_input.replace(",", " ").split()
    # ИСПОЛЬЗУЕМ get_aeroplanes ДЛЯ ФИЛЬТРАЦИИ
    if filter_words:
        filtered_data = []
        for country_filter in filter_words:
            # Используем метод get_aeroplanes для фильтрации по стране
            planes_from_json = json_saver.get_aeroplanes(country=country_filter)
            filtered_data.extend(planes_from_json)
    else:
        filtered_data = json_saver.get_aeroplanes()

    # Преобразуем словари обратно в объекты Aeroplane
    filtered_aeroplanes = dict_list_to_aeroplane_list(filtered_data)
    # Применяем остальные фильтры
    altitude_range = input("Введите диапазон высот полета: ")
    ranged_aeroplanes = get_aeroplanes_by_altitude(filtered_aeroplanes, altitude_range)
    sorted_aeroplanes = sort_aeroplanes(ranged_aeroplanes)
    top_n = int(input("Введите количество самолетов для вывода по высоте их полета: "))
    top_aeroplanes = get_top_aeroplanes(sorted_aeroplanes, top_n)

    print_aeroplanes(top_aeroplanes)


if __name__ == "__main__":
    user_interaction()
