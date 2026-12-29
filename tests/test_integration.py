from zipfile import ZipFile

from archive_project.cli import cli
from archive_project.main import create_archive


def test_folder_is_correctly_archived(tmp_work_dir, tmp_path):
    file1 = tmp_work_dir / "sample1.py"
    file1.write_text("# test 1")
    file2 = tmp_work_dir / "sample2.py"
    file2.write_text("# test 2")

    archive = create_archive(target=tmp_path)

    assert archive == tmp_path / f"{tmp_work_dir.name}.zip"
    assert not (tmp_path / "Desktop").exists()
    with ZipFile(archive) as zipped:
        assert sorted(zipped.namelist()) == ["sample1.py", "sample2.py"]
        assert zipped.read("sample1.py") == b"# test 1"
        assert zipped.read("sample2.py") == b"# test 2"


def test_cli_uses_desktop_by_default(tmp_work_dir, tmp_path, cli_runner):
    (tmp_work_dir / "example.py").write_text("# example")
    archive = tmp_path / "Desktop" / f"{tmp_work_dir.name}.zip"

    result = cli_runner.invoke(cli)

    assert result.exit_code == 0
    assert result.output == f"{archive} was successfully created\n"
    with ZipFile(archive) as zipped:
        assert zipped.read("example.py") == b"# example"
