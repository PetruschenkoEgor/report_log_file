## Запуск программы командами:
- Вывод всего содержимого:
python -m main --file example1.log
- Вывод полного отчета:
python -m main --file example1.log --report average
или для нескольких файлов
python -m main --file example1.log,example2.log --report average
- Вывод отчета по дате:
python -m main --file example2.log --date 2025-06-28

## Запуск тестов:
- Запуск тестов отчета:
python -m pytest tests/test_report.py
- Запуск тестов отчета по указанной дате:
python -m pytest tests/test_date_report.py
- Запуск тестов загрузки данных из файла:
python -m pytest tests/test_log_data.py