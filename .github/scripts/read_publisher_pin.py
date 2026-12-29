"""Read the sole canonical job-level publisher pin before installing PyYAML."""
from __future__ import annotations

import re
from pathlib import Path


PUBLISHER = "szl-holdings/.github/.github/workflows/reusable-hf-deploy-the-grid.yml"


def read_pin(text: str) -> str:
    # The writer has exactly one job-level uses key. Refuse a second key
    # even if its value would fail the publisher or revision check.
    lines = [line for line in text.splitlines() if re.match(r"^    uses[ \t]*:", line)]
    if len(lines) != 1:
        raise ValueError("expected exactly one job-level publisher")
    match = re.fullmatch(
        r"    uses:[ \t]+" + re.escape(PUBLISHER) + r"@([0-9a-f]{40})[ \t]*", lines[0]
    )
    if match is None:
        raise ValueError("expected the dedicated publisher at an immutable commit")
    return match[1]


if __name__ == "__main__":
    print(read_pin(Path(".github/workflows/hf-space.yml").read_text(encoding="utf-8")))
