"""Write a deterministic one-sentence meeting excuse."""

import os
from pathlib import Path

ENTRY = "Sorry I'm late to the meeting, the self-checkout declared me an unexpected item and the manager called an exorcist."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
