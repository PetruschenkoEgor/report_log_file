import argparse

from tabulate import tabulate

from commands.date_report_command import DateReportCommand
from commands.report_command import ReportCommand
from utils.handler_for_many_file import processing_many_files


def main():
    parser = argparse.ArgumentParser(description="Report log file")
    parser.add_argument("--file", help="Путь до log файла")
    parser.add_argument("--report", nargs="?", const="default", help="Отчет по log файлу")
    parser.add_argument("--date", help="Отчет за определенную дату")

    args = parser.parse_args()

    # Загрузка данных
    log_data = processing_many_files(args.file)

    # Создание отчета, если указано
    if args.report:
        report = ReportCommand()
        report.get_stat_response(log_data)
        result = report.execute()
        print(tabulate(result, headers="keys", tablefmt="grid"))
    elif not args.report and not args.date:
        print(tabulate(log_data, headers="keys", tablefmt="grid"))

    # Создание отчета, за определенную дату(формат: 2025-12-31)
    if args.date:
        report_for_date = DateReportCommand()
        report_for_date.get_stat_response_for_date(log_data, args.date)
        result = report_for_date.execute()
        print(tabulate(result, headers="keys", tablefmt="grid"))


if __name__ == "__main__":
    main()
