
from typer.testing import CliRunner

from veronica_asset_continuity import __version__
from veronica_asset_continuity.cli.main import app

runner = CliRunner()


def test_cli_help() -> None:
    result = runner.invoke(app, ["--help"])

    assert result.exit_code == 0
    assert "VERONICA" in result.output
    assert "--version" in result.output


def test_cli_version() -> None:
    result = runner.invoke(app, ["--version"])

    assert result.exit_code == 0
    assert f"VERONICA {__version__}" in result.output



def test_cli_without_arguments_shows_help() -> None:
    result = runner.invoke(app, [])

    assert result.exit_code == 2
    assert "VERONICA" in result.output
    assert "--help" in result.output
