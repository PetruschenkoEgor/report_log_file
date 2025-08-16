import json
import os


def load_log_data(file_path: str) -> list[dict]:
    """Загружает данные log-файла."""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Файл {file_path} не найден")

    result = []
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                try:
                    data = json.loads(line)
                    result.append(data)
                except json.JSONDecodeError as e:
                    print(f"Ошибка в строке: {line.strip()}. {e}")
    except Exception as e:
        print(f"Ошибка при чтении файла: {e}")

    return result
