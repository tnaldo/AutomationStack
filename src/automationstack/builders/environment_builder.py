from automationstack.core.module_manager import ModuleManager


class EnvironmentBuilder:
    def __init__(self, module_manager: ModuleManager):
        self.module_manager = module_manager

    def build(self) -> str:
        environment = {}

        for module in self.module_manager.modules:
            environment.update(module.get_environment())

        lines = []

        for key, value in environment.items():
            lines.append(f"{key}={value}")

        return "\n".join(lines)