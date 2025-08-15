from abc import ABC, abstractmethod


class BaseCommand(ABC):
    """Абстрактный базовый класс для всех команд обработки log-файлов."""

    @abstractmethod
    def execute(self) -> list[dict[str, int]]:
        pass
