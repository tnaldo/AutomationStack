from automationstack.modules.base import BaseModule


class ModuleManager:
    """
    Gerencia os módulos selecionados pelo usuário.
    """

    BASE_DIRECTORIES = [
        "backend",
        "frontend",
        "docker",
        "database",
        "n8n",
        "docs",
        "scripts",
        "assets",
        "backups",
    ]

    def __init__(self, modules: list[BaseModule]):
        self._modules = modules

    @property
    def modules(self) -> list[BaseModule]:
        return self._modules.copy()

    def get_directories(self) -> list[str]:
        """
        Retorna todos os diretórios necessários.
        """

        directories = list(self.BASE_DIRECTORIES)

        for module in self._modules:
            directories.extend(module.get_directories())

        return sorted(set(directories))