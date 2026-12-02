import re

from typer.testing import CliRunner

from veronica_asset_continuity import __version__
from veronica_asset_continuity.cli.main import app

runner = CliRunner()

ANSI_ESCAPE = re.compile(r"\x1b\[[0-?]*[ -/]*[@-~]")


def plain_output(output: str) -> str:
    """Remove ANSI escape sequences from terminal output."""
    return ANSI_ESCAPE.sub("", output)


def test_cli_help() -> None:
    result = runner.invoke(app, ["--help"])
    output = plain_output(result.output)

    assert result.exit_code == 0
    assert "VERONICA" in output
    assert "--version" in output


def test_cli_version() -> None:
    result = runner.invoke(app, ["--version"])

    assert result.exit_code == 0
    assert f"VERONICA {__version__}" in result.output


def test_cli_without_arguments_shows_help() -> None:
    result = runner.invoke(app, [])
    output = plain_output(result.output)

    assert result.exit_code == 2
    assert "VERONICA" in output
    assert "--help" in output
