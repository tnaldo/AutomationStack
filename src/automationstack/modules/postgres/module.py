from automationstack.modules.base import BaseModule


class PostgreSQLModule(BaseModule):
    @property
    def id(self):
        return "postgres"

    @property
    def name(self):
        return "PostgreSQL"

    @property
    def description(self):
        return "Banco de dados PostgreSQL"

    @property
    def category(self):
        return "database"

    def get_directories(self):
        return [
            "database/postgres",
        ]

    def get_environment(self):
        return {
            "POSTGRES_USER": "postgres",
            "POSTGRES_PASSWORD": "postgres",
            "POSTGRES_DB": "app",
            "POSTGRES_PORT": "5432",
        }

    def get_compose_services(self):
        return {
            "postgres": {
                "image": "postgres:16",
                "container_name": "postgres",
                "restart": "unless-stopped",
                "ports": [
                    "${POSTGRES_PORT}:5432"
                ],
                "environment": {
                    "POSTGRES_USER": "${POSTGRES_USER}",
                    "POSTGRES_PASSWORD": "${POSTGRES_PASSWORD}",
                    "POSTGRES_DB": "${POSTGRES_DB}",
                },
                "volumes": [
                    "./database/postgres:/var/lib/postgresql/data"
                ],
            }
        }