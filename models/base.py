from abc import ABC, abstractmethod
from typing import List, Dict, Any


class ModelAdapter(ABC):
    @abstractmethod
    def get_client(self):
        pass

    @abstractmethod
    def generate_answer(self, prompt: str) -> str:
        pass

    @property
    @abstractmethod
    def detail(self) -> str:
        pass