from abc import ABC, abstractmethod
from pathlib import Path


class DataSource(ABC):

    @abstractmethod
    def extract(self, destination: Path) -> Path:
        pass