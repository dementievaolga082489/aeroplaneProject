import json
import os
from typing import Any, Dict, List

from src.abstract_file import AbstractFile
from src.aeroplane import Aeroplane


class JSONSaver(AbstractFile):
    """Класс для сохранения информации о самолетах в JSON-файл"""

    def __init__(self, filename: str = "aeroplanes.json") -> None:
        self.filename = filename
        self._ensure_file_exists()

    def _ensure_file_exists(self) -> None:
        """Создает файл, если он не существует"""
        if not os.path.exists(self.filename):
            with open(self.filename, "w", encoding="utf-8") as f:
                json.dump([], f)

    def _load_data(self) -> List[Dict[str, Any]]:
        """Загружает данные из JSON файла"""
        try:
            with open(self.filename, "r", encoding="utf-8") as f:
                return json.load(f)
        except FileNotFoundError:
            return []

    def _save_data(self, data: List[Dict[str, Any]]) -> None:
        """Сохраняет данные в JSON файл"""
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

    def add_aeroplanes(self, aeroplanes: List[Aeroplane]) -> None:
        """Добавление нескольких самолетов одной операцией в хранилище"""
        data = self._load_data()

        for aeroplane in aeroplanes:
            aeroplane_dict = aeroplane.to_dict()
            data.append(aeroplane_dict)

        # Сохраняем
        self._save_data(data)

    def get_aeroplanes(self, **criteria: Any) -> List[Dict[str, Any]]:
        """Получение данных из хранилища по критериям"""
        data = self._load_data()

        if not criteria:
            return data

        filtered_data = []
        for item in data:
            for key, value in criteria.items():
                if key == "country":
                    if item.get(key, "").lower() != value.lower():
                        break
                else:
                    if item.get(key) != value:
                        break
            else:
                filtered_data.append(item)

        return filtered_data

    def clear_all(self) -> None:
        """Очищает весь JSON файл"""
        self._save_data([])
