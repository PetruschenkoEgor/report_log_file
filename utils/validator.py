import re


def validate_date(date: str) -> None:
    """Проверяет корректность введенной даты."""
    if not date:
        raise ValueError("date не может быть пустой.")

    match_date = re.match(r"^\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])$", date)
    if not match_date:
        raise ValueError("date должна быть в формате 2025-12-31")
