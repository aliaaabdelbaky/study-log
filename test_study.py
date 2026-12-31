"""Tests run a copy of study.py in a temporary folder, never touching the real log."""
import shutil
import subprocess
import sys
from pathlib import Path

import pytest


@pytest.fixture
def run(tmp_path):
    script = shutil.copy(Path(__file__).with_name("study.py"), tmp_path)

    def run_study(*args):
        return subprocess.run(
            [sys.executable, script, *args], capture_output=True, text=True, cwd=tmp_path
        )

    return run_study


def test_list_without_log(run, tmp_path):
    result = run("list")
    assert result.returncode == 0
    assert result.stdout == "Total: 0 h\n"
    assert not (tmp_path / "log.json").exists()


@pytest.mark.parametrize("content", [b"{not json", b"\xff\xfe", b'{"a": 1}', b'[{"topic": "x"}]'])
def test_broken_log_is_backed_up(run, tmp_path, content):
    (tmp_path / "log.json").write_bytes(content)
    result = run("list")
    [backup] = tmp_path.glob("log.broken-*.json")
    assert result.returncode == 0
    assert backup.read_bytes() == content
    assert not (tmp_path / "log.json").exists()
    assert "Warning" in result.stderr and backup.name in result.stderr
    assert result.stdout == "Total: 0 h\n"
    assert backup.name in (tmp_path / "study.log").read_text(encoding="utf-8")


def test_add_negative_hours_saves_nothing(run, tmp_path):
    result = run("add", "git", "-3")
    assert result.returncode != 0
    assert "hours must be a positive number" in result.stderr
    assert not (tmp_path / "log.json").exists()
    assert not (tmp_path / "study.log").exists()


def test_add_saves_and_logs(run, tmp_path):
    assert run("add", "git", "2").returncode == 0
    assert "Total: 2 h" in run("list").stdout
    assert "added 'git', 2 h" in (tmp_path / "study.log").read_text(encoding="utf-8")
