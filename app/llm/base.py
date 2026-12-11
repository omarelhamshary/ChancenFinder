from abc import ABC, abstractmethod


class BaseLLM(ABC):

    @abstractmethod
    def generate(
        self,
        prompt: str,
        response_schema: dict | None = None
    ) -> str:
        pass