from pathlib import Path

import typer

from automationstack.core.module_manager import ModuleManager
from automationstack.core.parser import parse_module_selection
from automationstack.core.project_builder import ProjectBuilder
from automationstack.core.registry import get_modules


def run():

    typer.secho(
        "\n🚀 AutomationStack\n",
        fg=typer.colors.CYAN,
        bold=True,
    )

    project_name = typer.prompt("Nome do projeto")

    destination = typer.prompt(
        "Onde deseja criar o projeto",
        default="."
    )

    modules = get_modules()

    typer.echo()

    typer.secho(
        "MÓDULOS DISPONÍVEIS",
        bold=True
    )

    typer.echo("-" * 40)

    for index, module in enumerate(modules, start=1):
        typer.echo(
            f"{index}. {module.name} - {module.description}"
        )

    while True:

        typer.echo()

        selected = typer.prompt(
            "Escolha os módulos (ex: 1,3,4)",
            default=""
        )

        try:

            selected_modules = parse_module_selection(
                selected,
                modules
            )

            break

        except ValueError as error:

            typer.secho(
                f"\n❌ {error}",
                fg=typer.colors.RED,
                bold=True
            )

            typer.echo("Tente novamente.")

    typer.echo()

    typer.secho(
        "MÓDULOS SELECIONADOS",
        bold=True
    )

    if not selected_modules:

        typer.echo("Nenhum módulo selecionado.")

    else:

        for module in selected_modules:
            typer.echo(f"✔ {module.name}")

    typer.echo()

    module_manager = ModuleManager(selected_modules)

    project_path = Path(destination) / project_name

    builder = ProjectBuilder(
        project_path=project_path,
        module_manager=module_manager,
    )

    builder.create()

    typer.secho(
        "\n✅ Projeto criado com sucesso!",
        fg=typer.colors.GREEN,
        bold=True,
    )

    typer.echo(f"\n📁 Local: {project_path}")

    if selected_modules:

        typer.echo("\n📦 Módulos instalados:")

        for module in selected_modules:
            typer.echo(f"   ✔ {module.name}")