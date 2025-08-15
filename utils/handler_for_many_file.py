from models.log_data import load_log_data


def processing_many_files(files: str) -> list[dict[str, int]]:
    """Обрабатывает несколько файлов."""
    result = []
    if files:
        list_file = files.split(",")
        for file in list_file:
            file_json = load_log_data(file)
            result.extend(file_json)
        return result
