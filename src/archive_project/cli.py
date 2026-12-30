import sys
from pathlib import Path

import click

from archive_project.main import main


@click.command(help="Zip current Python project")
@click.version_option()
def cli() -> None:
    if Path.cwd().resolve() == Path.home().resolve():
        click.confirm(
            "You are about to archive your home directory. Continue?",
            default=False,
            abort=True,
        )
    sys.exit(main())


if __name__ == "__main__":
    cli()
