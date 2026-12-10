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
def test_short_output_to_a_closed_pipe_exits_quietly(flag: str) -> None:
    reader, writer = os.pipe()
    os.close(reader)
    with os.fdopen(writer, "wb") as target:
        done = subprocess.run(
            [sys.executable, "-m", "ellipt", flag],
            stdout=target,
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
