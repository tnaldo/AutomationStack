import yaml

from automationstack.core.module_manager import ModuleManager


class DockerComposeBuilder:
    """
    Responsável por gerar o docker-compose.yml
    com base nos módulos selecionados.
    """

    def __init__(self, module_manager: ModuleManager):
        self.module_manager = module_manager

    def build(self) -> str:
        compose = {
            "services": {}
        }

        for module in self.module_manager.modules:
            compose["services"].update(
                module.get_compose_services()
            )

        return yaml.dump(
            compose,
            sort_keys=False,
            default_flow_style=False,
            allow_unicode=True,
        )