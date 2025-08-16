import pytest

from commands.date_report_command import DateReportCommand
from exceptions import InvalidDateError


def test_date_report_command_success():
    """Обработка логов за определенную дату."""
    test_data = [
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
            "response_time": 0.041,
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

    command = DateReportCommand()
    command.get_stat_response_for_date(test_data, "2025-06-22")
    result = command.execute()

    assert len(result) == 2
    assert {"handler": "/test1", "total": 2, "avg_response_time": 0.033} in result
    assert {"handler": "/test2", "total": 1, "avg_response_time": 0.035} in result


def test_date_report_command_invalid_date():
    """Некорректная дата."""
    command = DateReportCommand()
    with pytest.raises(InvalidDateError):
        command.get_stat_response_for_date([], "invalid-date")
