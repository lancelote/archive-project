from unittest.mock import patch

import pytest

from archive_project.cli import cli


@pytest.mark.parametrize(
    ("answer", "confirmed"),
    [("n\n", False), ("\n", False), ("", False), ("y\n", True)],
)
def test_archive_home_requires_confirmation(
    cli_runner, monkeypatch, tmp_path, answer, confirmed
):
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv("USERPROFILE", str(tmp_path))
    monkeypatch.chdir(tmp_path)

    with patch("archive_project.cli.main", return_value=0) as main:
        result = cli_runner.invoke(cli, input=answer)

    assert "home directory" in result.output
    assert result.exit_code == (0 if confirmed else 1)
    assert main.call_count == int(confirmed)
