"""Neither Was I — the last words of a laptop at 1%.

One line, no setup: a dying laptop confesses the one file it
never saved, then turns the same verb on itself.
"""

import os
from pathlib import Path

LINE = "Tell final_v2_REAL.docx I never saved it. Or myself."


def main() -> None:
    assert 1 <= len(LINE) <= 120, "line must fit the 1-120 character gate"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
