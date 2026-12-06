"""Call the Bitcoin number — deterministic entry writer.

Writes one Bitcoin price call for 00:00 UTC on 8 December 2026 to
/output/entry.txt: a definite price number plus one sentence of reasoning.

Grounding (checked live 6 Dec 2026): BTC traded near $43,100 after falling
from a $59,640 high on 3 Dec to a $42,000 low on 4 Dec, with the $25M Trump
Media Bitcoin margin call reported on 5 Dec.
"""

from pathlib import Path

ENTRY = (
    "$40,800 at 00:00 UTC on 8 December 2026. Bitcoin fell 30% in two days "
    "from $59,600 to a $42,000 low, and the $25 million Trump Media Bitcoin "
    "margin call on 5 December shows forced selling is still cascading, so "
    "the $42,000 low breaks before buyers return."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")
    output.chmod(0o644)


if __name__ == "__main__":
    main()
