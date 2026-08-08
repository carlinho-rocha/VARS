import typer

from rich.console import Console

from .application import Application

app = typer.Typer()

console = Console()


@app.command()
def version():

    application = Application()

    application.startup()


@app.command()
def doctor():

    console.print()

    console.print("[green]Application[/]")

    console.print("READY")

    console.print()


if __name__ == "__main__":

    app()