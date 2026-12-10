"""Output errors from a closed reader and from a regular file."""

from __future__ import annotations

import errno
import os
import subprocess
import sys
from pathlib import Path

import pytest

from ellipt._cli_io import write


@pytest.mark.parametrize("flag", ["--help", "--version"])
def test_short_output_to_a_closed_pipe_exits_quietly(
    flag: str, tmp_path: Path, cli_env: dict[str, str]
) -> None:
    reader, writer = os.pipe()
    os.close(reader)
    with os.fdopen(writer, "wb") as target:
        done = subprocess.run(
            [sys.executable, "-m", "ellipt", flag],
            stdout=target,
            cwd=tmp_path,
            env=cli_env,
            stderr=subprocess.PIPE,
            timeout=10,
            check=False,
        )
    assert (done.returncode, done.stderr) == (0, b"")


def test_invalid_write_to_a_regular_file_is_not_a_closed_pipe(tmp_path: Path) -> None:
    from typing import IO, cast

    with (tmp_path / "output").open("wb") as handle:

        class Output:
            def fileno(self) -> int:
                return handle.fileno()

            def write(self, data: bytes) -> int:
                raise OSError(errno.EINVAL, "invalid write")

        with pytest.raises(OSError) as exc:
            write(cast(IO[bytes], Output()), b"x")
    assert exc.value.errno == errno.EINVAL


_FULL_OUTPUT = r"""
import errno, io, os, sys
from ellipt._cli import main

original = os.fstat(1)

class Full(io.FileIO):
    def write(self, data):
        if os.path.samestat(original, os.fstat(self.fileno())):
            raise OSError(errno.ENOSPC, os.strerror(errno.ENOSPC))
        return super().write(data)

sys.stdout = io.TextIOWrapper(io.BufferedWriter(Full(1, "wb", closefd=False)))
sys.exit(main(sys.argv[1:]))
"""


@pytest.mark.parametrize("args", [["8"], ["--help"], ["--version"]])
def test_full_output_reports_one_error_and_exits_1(
    args: list[str], tmp_path: Path, cli_env: dict[str, str]
) -> None:
    device = Path("/dev/full")
    if os.name == "posix" and device.exists():
        target = device
        command = [sys.executable, "-m", "ellipt", *args]
    else:
        target = tmp_path / "output"
        command = [sys.executable, "-c", _FULL_OUTPUT, *args]
    with target.open("wb") as stream:
        done = subprocess.run(
            command,
            cwd=tmp_path,
            env=cli_env,
            input=b"hello\n",
            stdout=stream,
            stderr=subprocess.PIPE,
            timeout=10,
            check=False,
        )
    assert done.returncode == 1
    assert len(done.stderr.splitlines()) == 1
    assert done.stderr.startswith(f"ellipt: error: [Errno {errno.ENOSPC}]".encode())
