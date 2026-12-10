"""Argument diagnostics and short text output for the command."""

from __future__ import annotations

import argparse
import sys
from typing import NoReturn, Protocol, TextIO, cast

from ._cli_io import PipeClosed, closed_reader, discard_pending_stdout


class _Writer(Protocol):
    def write(self, text: str, /) -> object: ...


class Parser(argparse.ArgumentParser):
    def _print_message(self, message: str | None, file: _Writer | None = None) -> None:
        if not message:
            return
        stream = file if file is not None else sys.stderr
        if stream is None:
            return
        try:
            stream.write(message)
            if stream is sys.stdout:
                cast(TextIO, stream).flush()
        except OSError as exc:
            if stream is sys.stdout:
                if closed_reader(exc, cast(TextIO, stream)):
                    raise PipeClosed from None
                discard_pending_stdout()
            raise

    def error(self, message: str) -> NoReturn:
        if message.startswith("unrecognized arguments:"):
            self.reject("unrecognized argument; see --help")
        label, _, problem = message.partition(": ")
        if label in {
            "argument LIMIT",
            "argument --tabsize",
            "argument --ambiguous",
            "argument -u/--unit",
            "argument -w/--where",
            "argument --words",
            "argument --path",
            "argument -e/--ellipsis",
            "argument -m/--marker",
            "argument -h/--help",
            "argument -V/--version",
        }:
            reasons = (
                "invalid choice",
                "too large",
                "not a whole number",
                "must be non-negative",
                "not allowed",
                "expected one argument",
            )
            for reason in reasons:
                if problem.startswith(reason):
                    self.reject(f"{label}: {reason}")
            if problem.startswith("ignored explicit argument"):
                self.reject(f"{label} does not take a value")
            self.reject(f"{label}: invalid value; see --help")
        if message.startswith("the following arguments are required:"):
            self.reject("LIMIT is required")
        self.reject("invalid arguments; see --help")

    def reject(self, message: str) -> NoReturn:
        if sys.stderr is not None:
            self.print_usage(sys.stderr)
            print(f"{self.prog}: error: {message}", file=sys.stderr)
        raise SystemExit(2)
