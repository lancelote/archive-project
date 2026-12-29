from pathlib import Path
from shutil import make_archive

import click


def create_archive(target: Path | None = None) -> Path:
    project = Path.cwd()
    if target is None:
        target = Path.home() / "Desktop"
    archive = make_archive(
        base_name=str(target / project.name),
        format="zip",
        root_dir=project,
    )
    return Path(archive)


def main() -> int:
    archive = create_archive()
    click.echo(f"{archive} was successfully created")
    return 0
