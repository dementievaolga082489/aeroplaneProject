# Программа, которая собирает данные о самолетах на территории тех стран, которые вы выберете.

## Описание:

## Установка:

+ Установите на свой компьютер GitHub.
+ Клонируйте репозиторий с GitHub  с помощью веб-URL.
```
 
```


## Использование:

В текущем виде, программа запускается в модуле main.py:



## Примеры использования функций:

+ Модуль abstract_api

**Создан класс AbstractAPI(ABC)** 

Абстрактный класс для работы с API сервисов

**@abstractmethod**
**def get_country_coordinates(self, country: str) -> Optional[List[str]]**

Подключение к API Nominatim и получение географических координат страны

Args:
      country: Название страны (на английском)

Returns:
         Список координат [южная, северная, западная, восточная] или None при ошибке
        
**@abstractmethod**
**def get_aeroplanes(self, country: str) -> Optional[Dict[str, Any]]**
        
Получение и обработка данных о самолетах в воздушном пространстве страны

Args:
       country: Название страны

Returns:
        Словарь с обработанными данными о самолетах или None при ошибке
        
    
+ Модуль abstract_file

**Создан класс AbstractFile(ABC)**

Абстрактный класс для работы с хранилищем данных о самолетах

**@abstractmethod**
**def add_aeroplanes(self, aeroplane: List[Aeroplane]) -> None**

Добавление информации о самолете в хранилище 

**@abstractmethod**
**def get_aeroplanes(self, **criteria) -> List[Dict[str, Any]]**

Получение данных из хранилища по критериям

**@abstractmethod**
**def clear_all(self)**

Удаление информации о самолетах
        

+ Модуль aeroplane

**Создан класс Aeroplane**
Класс для работы с информацией о самолетах

**def __init__(
        self, callsign: str = None, country: str = None, velocity: float = None, baro_altitude: float = None
    ) -> None**
Инициализация класса

**@classmethod**
**def cast_to_object_list(cls, country_aeroplanes: Dict[str, Any]) -> List["Aeroplane"]**
        
Преобразование ответа API в список объектов Aeroplane
Args:
      country_aeroplanes: данные от API OpenSky (словарь с ключом 'states')
Returns:
        Список объектов Aeroplane


+ Модуль aeroplanes_api

**Создан касс AeroplanesAPI(AbstractAPI)**
Класс реализующий работу с API, наследуется от AbstractAPI

**def __init__(self) -> None**
Инициализация

**def get_country_coordinates(self, country: str) -> list**
Получить координаты ограничивающей рамки для указанной страны.

**def get_aeroplanes(self, country: str) -> Optional[Dict[str, Any]]**
Получить самолёты для указанной страны.

+ Модуль functions

**def get_aeroplanes_by_altitude(aeroplanes: List[Aeroplane], altitude_range: str) -> List[Aeroplane]**
Фильтрация по диапазону высот

**def sort_aeroplanes(aeroplanes: List[Aeroplane]) -> List[Aeroplane]**
Сортировка по высоте

**def get_top_aeroplanes(aeroplanes: List[Aeroplane], top_n: int) -> List[Aeroplane]**
Получение топ N

**def print_aeroplanes(aeroplanes: List[Aeroplane]) -> None**
Вывод самолетов


+ Модуль json_saver

**Создан JSONSaver(AbstractFile)**
Класс для сохранения информации о самолетах в JSON-файл, наследуется от класса AbstractFile

**def __init__(self, filename: str = "aeroplanes.json") -> None**
Инициализация

**def _ensure_file_exists(self) -> None**
Создает файл, если он не существует

**def _load_data(self) -> List[Dict[str, Any]]**
Загружает данные из JSON файла

**def _save_data(self, data: List[Dict[str, Any]]) -> None**
Сохраняет данные в JSON файл

**def add_aeroplanes(self, aeroplanes: List[Aeroplane]) -> None**
Добавление нескольких самолетов одной операцией в хранилище

**def get_aeroplanes(self, criteria: Any) -> List[Dict[str, Any]]**
Получение данных из хранилища по критериям

## Разработка:

+ находится в стадии разработки. 


## Тестирование:
  

Тесты созданы в пакете tests с использованием библиотеки pytest.
В тестах используются фикстуры. 
  
**Запуск тестов:**
```bash
pytest

```

**Запустить тесты с выводом покрытия в терминал**
```bash
pytest --cov=src --cov-report=term-missing

```


