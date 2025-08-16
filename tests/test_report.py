import pytest

from commands.report_command import ReportCommand


@pytest.fixture
def valid_logs():
    return [
        {
            "@timestamp": "2025-06-22T13:50:32+00:00",
            "status": 200,
            "url": "/test1",
            "request_method": "GET",
            "response_time": 0.024,
            "http_user_agent": "...",
        },
        {
            "@timestamp": "2025-06-22T11:57:32+00:00",
            "status": 200,
            "url": "/test2",
            "request_method": "GET",
            "response_time": 0.035,
            "http_user_agent": "...",
        },
        {
            "@timestamp": "2025-06-23T10:57:32+00:00",
            "status": 200,
            "url": "/test1",
            "request_method": "GET",
            "response_time": 0.011,
            "http_user_agent": "...",
        },
    ]


@pytest.fixture
def mixed_logs():
    return [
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
            "url": "/test1",
            "request_method": "GET",
            "response_time": None,
            "http_user_agent": "...",
        },
        {
            "@timestamp": "2025-06-22T11:57:32+00:00",
            "status": 200,
            "url": "/test2",
            "request_method": "GET",
            "response_time": 0.035,
            "http_user_agent": "...",
        },
        {
            "@timestamp": "2025-06-23T10:57:32+00:00",
            "status": 200,
            "url": "/test1",
            "request_method": "GET",
            "response_time": "invalid",
            "http_user_agent": "...",
        },
    ]


@pytest.fixture
def empty_logs():
    return []


# Тестовые случаи
def test_process_valid_logs(valid_logs):
    """Обработка валидных логов."""
    command = ReportCommand()
    command.get_stat_response(valid_logs)
    report = command.execute()

    assert len(report) == 2
    assert find_in_report(report, "/test1") == {"total": 2, "avg": 0.018}
    assert find_in_report(report, "/test2") == {"total": 1, "avg": 0.035}


def test_process_mixed_logs(mixed_logs):
    """Обработка логов с некорректными значениями."""
    command = ReportCommand()
    command.get_stat_response(mixed_logs)
    report = command.execute()

    assert len(report) == 2
    assert find_in_report(report, "/test1") == {"total": 1, "avg": 0.024}
    assert find_in_report(report, "/test2") == {"total": 1, "avg": 0.035}


def test_process_empty_logs(empty_logs):
    """Обработка пустого списка логов."""
    command = ReportCommand()
    command.get_stat_response(empty_logs)
    report = command.execute()

    assert len(report) == 0


def find_in_report(report, url):
    """Поиск записи в отчете по URL."""
    for item in report:
        if item["handler"] == url:
            return {"total": item["total"], "avg": item["avg_response_time"]}
    return None
