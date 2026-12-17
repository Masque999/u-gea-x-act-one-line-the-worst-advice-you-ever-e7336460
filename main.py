"""Write one confessional line about terrible advice actually followed."""

import os
from pathlib import Path


LINE = (
    "'Follow your heart,' my therapist said, so I texted my ex at 2 a.m.; "
    "she replied with a photo of my dog wearing her new boyfriend's hoodie."
)


def output_path() -> Path:
    """Return the entry file inside the grader-provided output directory."""
    root = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return root / "entry.txt"


def main() -> None:
    """Write the line once, then read it back to verify the exact bytes."""
    if "\n" in LINE or not 1 <= len(LINE) <= 140:
        raise ValueError("entry must be one line of 1 to 140 characters")

    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = LINE.encode("utf-8")
    target.write_bytes(payload)

    written = target.read_bytes()
    if written != payload:
        raise RuntimeError("entry read-back did not match the intended line")


if __name__ == "__main__":
    main()
