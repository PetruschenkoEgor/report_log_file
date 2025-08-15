from statistics import mean, StatisticsError

from commands.base_command import BaseCommand


class ReportCommand(BaseCommand):
    """Команда для создания отчета о log-файле(список эндпоинтов, количество запросов по каждому эндпоинту и среднее время ответа)."""
    def __init__(self):
        self.endpoint_stat = {}
        self.url = []
        self.report = []

    def get_stat_response(self, data: list[dict[str, int]]) -> None:
        """Получаем уникальные эндпоинты и список запросов(время) по каждому."""
        for row in data:
            try:
                url = row.get("url")
                response_time = row.get("response_time")
                if url not in self.endpoint_stat:
                    self.endpoint_stat[url] = []

                self.endpoint_stat[url].append(response_time)
                if url not in self.url:
                    self.url.append(url)
            except (ValueError, TypeError):
                continue

    def execute(self) -> list[dict[str, int]]:
        """Вычисляем данные для отчета(количество запросов по каждому эндпоинту и среднее время ответа)."""
        for url in self.url:
            try:
                list_response_time = self.endpoint_stat.get(url)
                quantity_requests = len(list_response_time)
                avg_time_response = round(mean(list_response_time), 3)
                dict_report = dict(handler=url, total=quantity_requests, avg_response_time=avg_time_response)
                self.report.append(dict_report)
            except StatisticsError as e:
                self.report.append({
                    "handler": url,
                    "total": quantity_requests,
                    "avg_response_time": None,
                    "error": str(e)
                })
        return self.report
