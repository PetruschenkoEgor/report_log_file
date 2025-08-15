import json


def load_log_data(file_path: str) -> list[dict[str, int]]:
    """Загружает данные log-файла."""
    with open(file_path, "r", encoding="utf-8") as file:
        return [json.loads(data) for data in file]


if __name__ == "__main__":
    print(load_log_data("../example2.log"))
