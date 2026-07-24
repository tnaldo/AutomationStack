from automationstack.modules.base import BaseModule


class RedisModule(BaseModule):
    @property
    def id(self):
        return "redis"

    @property
    def name(self):
        return "Redis"

    @property
    def description(self):
        return "Cache e filas"

    @property
    def category(self):
        return "cache"

    def get_directories(self):
        return [
            "database/redis",
        ]

    def get_environment(self):
        return {
            "REDIS_PORT": "6379",
        }

    def get_compose_services(self):
        return {
            "redis": {
                "image": "redis:7-alpine",
                "container_name": "redis",
                "restart": "unless-stopped",
                "ports": [
                    "${REDIS_PORT}:6379"
                ],
                "volumes": [
                    "./database/redis:/data"
                ],
                "command": "redis-server --appendonly yes",
            }
        }