"""Contest entry writer for Sorry I'm Late (one-line late-reply excuse)."""

import argparse
import os
import sys
from typing import NamedTuple

DEFAULT_PATH = "/output/entry.txt"
CHAR_LIMIT = 160
FINAL_EXCUSE = (
    "Sorry for the late reply: left your 8:42 notification up as a reminder, "
    "unlocked my phone 114 times around it, and quietly promoted it to wallpaper."
)


class EntryPayload(NamedTuple):
    text: str
    raw_utf8: bytes


def check_excuse(text: str, max_chars: int = CHAR_LIMIT) -> EntryPayload:
    if not text.strip():
        raise ValueError("Excuse must not be blank.")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("Excuse must be a single printable line with no control characters.")
    if len(text) > max_chars:
        raise ValueError(f"Excuse length {len(text)} exceeds limit of {max_chars}.")
    return EntryPayload(text=text, raw_utf8=text.encode("utf-8"))


def save_output(path: str, payload: EntryPayload) -> None:
    folder = os.path.dirname(os.path.abspath(path))
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(payload.raw_utf8)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Validate and write the single-line UTF-8 contest entry."
    )
    parser.add_argument(
        "output",
        nargs="?",
        default=DEFAULT_PATH,
        help="Destination file path (defaults to /output/entry.txt).",
    )
    return parser


def entrypoint(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    destination = args.output.strip() if args.output and args.output.strip() else DEFAULT_PATH
    payload = check_excuse(FINAL_EXCUSE)
    save_output(destination, payload)
    return 0


if __name__ == "__main__":
    sys.exit(entrypoint())
