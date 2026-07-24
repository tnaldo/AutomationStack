from abc import ABC, abstractmethod


class BaseModule(ABC):

    @property
    @abstractmethod
    def id(self) -> str:
        ...

    @property
    @abstractmethod
    def name(self) -> str:
        ...

    @property
    @abstractmethod
    def description(self) -> str:
        ...

    @property
    @abstractmethod
    def category(self) -> str:
        ...

    def get_directories(self) -> list[str]:
        return []

    def get_files(self) -> list[str]:
        return []

    def get_templates(self) -> dict[str, str]:
        return {}

    def get_environment(self) -> dict[str, str]:
        return {}

    def get_compose_services(self) -> dict:
        return {}

    def validate(self) -> None:
        return