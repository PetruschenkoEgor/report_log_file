import json
import os


def load_log_data(file_path: str) -> list[dict[str, int]]:
    """Загружает данные log-файла."""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Файл {file_path} не найден")
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return [json.loads(data) for data in file]
    except (json.JSONDecodeError, ValueError) as e:
        print(f"Ошибка: {e}")
