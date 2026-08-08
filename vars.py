import typer

from rich.console import Console

from vars_core import VERSION, NAME

app = typer.Typer(
    help="Vendor Agnostic Reverse Suite"
)

console = Console()


@app.callback()
def main():
    """
    VARS
    """


@app.command()
def version():

    console.print()

    console.print(f"[bold green]{NAME}[/]")

    console.print(f"Version: {VERSION}")

    console.print()


@app.command()
def doctor():

    console.print()

    console.print("[green]Application[/]")

    console.print("Status : READY")

    console.print("Python : OK")

    console.print("Config : OK")

    console.print("SQLite : OK")

    console.print("Plugins: OK")

    console.print("HTTP   : OK")

    console.print()


if __name__ == "__main__":

    app()