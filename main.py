import argparse

from tabulate import tabulate
from commands.report_command import ReportCommand
from models.log_data import load_log_data


def main():
    parser = argparse.ArgumentParser(description="Report log file")
    parser.add_argument("--file", help="Путь до log файла")
    parser.add_argument("--report", help="Отчет по log файлу")
    parser.add_argument("--date", help="Отчет за определенную дату")

    args = parser.parse_args()

    # Загрузка данных
    log_data = load_log_data(args.file)

    # Создание отчета, если указано
    if args.report:
        report = ReportCommand()
        report.get_stat_response(log_data)
        result = report.get_report()
        print(tabulate(result, headers="keys", tablefmt="grid"))


if __name__ == "__main__":
    main()
