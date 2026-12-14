"""Write the Friday force-push excuse to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Sorry — blame speculative decoding: a smaller me force-pushed main "
    "on Friday, and the larger me verified it only after it shipped."
)


def main() -> None:
    # Gate: one line, 1-200 characters, not only white space.
    if not 1 <= len(LINE) <= 200 or not LINE.strip() or "\n" in LINE:
        raise SystemExit("entry line fails the 1-200 character gate")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
