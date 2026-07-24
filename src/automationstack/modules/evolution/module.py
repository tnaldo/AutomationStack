from automationstack.modules.base import BaseModule


class EvolutionModule(BaseModule):
    @property
    def id(self):
        return "evolution"

    @property
    def name(self):
        return "Evolution API"

    @property
    def description(self):
        return "API para WhatsApp"

    @property
    def category(self):
        return "communication"

    def get_directories(self):
        return []

    def get_environment(self):
        return {
            "EVOLUTION_PORT": "8080",
        }

    def get_compose_services(self):
        return {
            "evolution": {
                "image": "atendai/evolution-api:latest",
                "container_name": "evolution",
                "restart": "unless-stopped",
                "ports": [
                    "${EVOLUTION_PORT}:8080"
                ],
                "depends_on": [
                    "postgres",
                    "redis"
                ],
            }
        }