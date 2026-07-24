import typer

from automationstack.commands import (
    init,
    install,
    backup,
    restore,
    update,
)

app = typer.Typer(
    name="AutomationStack",
    help="🚀 CLI para gerenciamento de infraestrutura e automações.",
    no_args_is_help=True,
    add_completion=False,
)


@app.command("init")
def init_command():
    """Inicializa um novo projeto."""
    init.run()


@app.command("install")
def install_command():
    """Instala dependências do projeto."""
    install.run()


@app.command("backup")
def backup_command():
    """Executa backup do projeto."""
    backup.run()


@app.command("restore")
def restore_command():
    """Restaura um backup."""
    restore.run()


@app.command("update")
def update_command():
    """Atualiza o AutomationStack."""
    update.run()


if __name__ == "__main__":
    app()