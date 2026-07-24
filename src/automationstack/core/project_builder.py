from pathlib import Path

from automationstack.builders.docker_compose_builder import DockerComposeBuilder
from automationstack.builders.environment_builder import EnvironmentBuilder
from automationstack.core.module_manager import ModuleManager


class ProjectBuilder:
    def __init__(
        self,
        project_path: Path,
        module_manager: ModuleManager,
    ):
        self.project_path = project_path
        self.module_manager = module_manager

    def create(self):
        self.project_path.mkdir(parents=True, exist_ok=True)

        for folder in self.module_manager.get_directories():
            (self.project_path / folder).mkdir(
                parents=True,
                exist_ok=True,
            )

        env_content = EnvironmentBuilder(
            self.module_manager
        ).build()

        (self.project_path / ".env").write_text(
            env_content,
            encoding="utf-8",
        )

        compose_content = DockerComposeBuilder(
            self.module_manager
        ).build()

        (self.project_path / "docker-compose.yml").write_text(
            compose_content,
            encoding="utf-8",
        )

        readme = self.project_path / "README.md"

        readme.write_text(
            f"# {self.project_path.name}\n",
            encoding="utf-8",
        )