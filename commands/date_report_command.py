from statistics import mean

from commands.base_command import BaseCommand
from exceptions import InvalidDateError
from utils.validator import validate_date


class DateReportCommand(BaseCommand):
    """Команда для создания отчета о log-файле(список эндпоинтов,
    количество запросов по каждому эндпоинту и среднее время ответа)
    за определенную дату."""

    def __init__(self):
        self.endpoint_stat = {}
        self.url = []
        self.report = []

    def get_stat_response_for_date(self, data: list[dict[str, int]], date: str) -> None:
        """Получаем уникальные эндпоинты и список запросов(время) по каждому за определенную дату."""
        try:
            validate_date(date)
            for row in data:
                if row.get("@timestamp")[0:10] == date:
                    url = row.get("url")
                    response_time = row.get("response_time")
                    if url not in self.endpoint_stat:
                        self.endpoint_stat[url] = []

                    self.endpoint_stat[url].append(response_time)
                    if url not in self.url:
                        self.url.append(url)
        except ValueError as e:
            raise InvalidDateError(f"Некорректная дата: {date}") from e

    def execute(self) -> list[dict[str, int]]:
        """Вычисляем данные для отчета(количество запросов по каждому эндпоинту и среднее время ответа)."""
        for url in self.url:
            try:
                list_response_time = self.endpoint_stat.get(url)
                quantity_requests = len(list_response_time)
                avg_time_response = round(mean(list_response_time), 3)
                dict_report = dict(handler=url, total=quantity_requests, avg_response_time=avg_time_response)
                self.report.append(dict_report)
            except (ValueError, TypeError):
                continue
        return self.report
