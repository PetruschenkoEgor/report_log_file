import json

import pytest

from models.log_data import load_log_data


@pytest.fixture
def valid_json_file(tmp_path):
    """Создаем временный файл с валидными JSON-данными."""
    file_path = tmp_path / "valid.json"
    data = [
        {
            "@timestamp": "2025-06-22T13:50:32+00:00",
            "status": 200,
            "url": "/test1",
            "request_method": "GET",
            "response_time": 0.024,
            "http_user_agent": "...",
        },
        {
            "@timestamp": "2025-06-22T12:57:32+00:00",
            "status": 200,
            "url": "/test2",
            "request_method": "GET",
            "response_time": 0.041,
            "http_user_agent": "...",
        },
    ]
    with open(file_path, "w", encoding="utf-8") as f:
        for item in data:
            f.write(json.dumps(item) + "\n")
    return file_path


@pytest.fixture
def invalid_json_file(tmp_path):
    """Создаем временный файл с невалидными JSON-данными."""
    file_path = tmp_path / "invalid.json"
    with open(file_path, "w", encoding="utf-8") as f:
        f.write("not a json\n")
        f.write('{"incomplete": ')
    return file_path


@pytest.fixture
def empty_file(tmp_path):
    """Создаем пустой временный файл."""
    file_path = tmp_path / "empty.json"
    open(file_path, "w", encoding="utf-8").close()
    return file_path


def test_load_valid_file(valid_json_file):
    """Тест загрузки валидного файла."""
    result = load_log_data(str(valid_json_file))
    assert len(result) == 2
    assert result[0]["url"] == "/test1"
    assert result[1]["response_time"] == 0.041


def test_file_not_found():
    """Тест обработки отсутствующего файла."""
    with pytest.raises(FileNotFoundError):
        load_log_data("nonexistent_file.json")


def test_invalid_json_file(invalid_json_file, capsys):
    """Тест обработки невалидного JSON."""
    result = load_log_data(str(invalid_json_file))

    assert result == []


def test_empty_file(empty_file):
    """Тест обработки пустого файла."""
    result = load_log_data(str(empty_file))
    assert result == []


def test_file_with_one_invalid_line(tmp_path, capsys):
    """Тест файла с одной валидной и одной невалидной строкой."""
    file_path = tmp_path / "mixed.json"
    with open(file_path, "w", encoding="utf-8") as f:
        f.write('{"valid": true}\n')
        f.write("invalid\n")

    result = load_log_data(str(file_path))

    assert len(result) == 1
    assert result[0]["valid"] is True
