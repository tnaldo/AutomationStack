from automationstack.modules.base import BaseModule


class N8NModule(BaseModule):
    @property
    def id(self):
        return "n8n"

    @property
    def name(self):
        return "n8n"

    @property
    def description(self):
        return "Automação de workflows"

    @property
    def category(self):
        return "automation"

    def get_directories(self):
        return [
            "n8n",
        ]

    def get_environment(self):
        return {
            "N8N_HOST": "localhost",
            "N8N_PORT": "5678",
            "N8N_PROTOCOL": "http",
        }

    def get_compose_services(self):
        return {
            "n8n": {
                "image": "n8nio/n8n:latest",
                "container_name": "n8n",
                "restart": "unless-stopped",
                "ports": [
                    "${N8N_PORT}:5678"
                ],
                "environment": {
                    "N8N_HOST": "${N8N_HOST}",
                    "N8N_PORT": "${N8N_PORT}",
                    "N8N_PROTOCOL": "${N8N_PROTOCOL}",
                },
                "volumes": [
                    "./n8n:/home/node/.n8n"
                ],
                "depends_on": [
                    "postgres",
                    "redis"
                ],
            }
        }