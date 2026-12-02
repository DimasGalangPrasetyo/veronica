
"""VERONICA command-line interface."""

from typing import Annotated

import typer

from veronica_asset_continuity import __version__

app = typer.Typer(
    name="veronica",
    help="VERONICA — Digital Asset Continuity Infrastructure.",
    add_completion=False,
    no_args_is_help=True,
)


def version_callback(value: bool) -> None:
    """Display the application version and exit."""
    if value:
        typer.echo(f"VERONICA {__version__}")
        raise typer.Exit()


@app.callback()
def cli_callback(
    version: Annotated[
        bool,
        typer.Option(
            "--version",
            help="Show the VERONICA version and exit.",
            callback=version_callback,
            is_eager=True,
        ),
    ] = False,
) -> None:
    """Manage digital asset identity, lineage, and provenance."""


def main() -> None:
    """Run the VERONICA command-line application."""
    app()


if __name__ == "__main__":
    main()
