from automationstack.modules.base import BaseModule


def parse_module_selection(
    selection: str,
    modules: list[BaseModule],
) -> list[BaseModule]:
    """
    Converte uma string como '1,3,4' em uma lista de módulos.
    """

    selection = selection.strip()

    if not selection:
        return []

    selected = []
    used_indexes = set()

    for part in selection.split(","):

        part = part.strip()

        if not part:
            raise ValueError(
                "Entrada inválida. Não deixe posições vazias."
            )

        if not part.isdigit():
            raise ValueError(
                f'"{part}" não é um número válido.'
            )

        index = int(part)

        if index < 1 or index > len(modules):
            raise ValueError(
                f"O módulo {index} não existe."
            )

        if index in used_indexes:
            continue

        used_indexes.add(index)
        selected.append(modules[index - 1])

    return selected