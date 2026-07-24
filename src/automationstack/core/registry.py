from automationstack.modules.base import BaseModule
from automationstack.modules.evolution import EvolutionModule
from automationstack.modules.n8n import N8NModule
from automationstack.modules.postgres import PostgreSQLModule
from automationstack.modules.redis import RedisModule

MODULES: list[BaseModule] = [
    PostgreSQLModule(),
    RedisModule(),
    N8NModule(),
    EvolutionModule(),
]


def get_modules() -> list[BaseModule]:
    """
    Retorna todos os módulos registrados.
    """
    return MODULES.copy()