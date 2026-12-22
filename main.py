"""Fridge dating profile: one line, written by the appliance itself.

The joke is a profile that starts as a preference and ends as evidence:
a labeled soup, kept since March, colder than its owner kept Maya.
"""

import os
from pathlib import Path

PROFILE = (
    "Seeking someone who labels leftovers: he marked Maya's soup "
    "'DO NOT TOUCH' in March, and now I keep it colder than he kept her."
)


def render() -> str:
    text = " ".join(PROFILE.split())
    if not text or len(text) > 200:
        raise ValueError("profile must fit the 1-200 character gate")
    if "\n" in text:
        raise ValueError("profile must stay on one line")
    return text


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(render() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
