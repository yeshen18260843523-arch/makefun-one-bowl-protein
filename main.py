"""Five-minute protein bowl, distilled to a single pantry sentence.

The idea here is a no-cook topping over a warm base: canned tuna gets
body from Greek yogurt instead of mayonnaise, chili crisp brings heat
and crunch, and pickles plus lemon zest keep the rich parts bright.
Sesame and spring onion land last so they stay fresh on top.
"""

from pathlib import Path

PANTRY_BOWL_LINE = (
    "Mash tuna with Greek yogurt, chili crisp, lemon zest and chopped "
    "pickles; pile over warm microwave rice and finish with sesame and "
    "spring onion."
)

MAX_LINE_LENGTH = 180
OUTPUT_DIR = Path("/output")
ENTRY_FILENAME = "entry.txt"


def check_bowl_line(candidate: str) -> str:
    """Return the line unchanged, or raise if it breaks the brief."""
    if "\n" in candidate or "\r" in candidate:
        raise ValueError("entry must stay on one line")
    if not candidate.strip():
        raise ValueError("entry must not be empty")
    if len(candidate) > MAX_LINE_LENGTH:
        raise ValueError(
            f"entry is {len(candidate)} chars, limit is {MAX_LINE_LENGTH}"
        )
    lowered = candidate.lower()
    if "tuna" not in lowered:
        raise ValueError("entry must name the protein: tuna")
    if "rice" not in lowered:
        raise ValueError("entry must name the warm base: rice")
    if "yogurt" not in lowered:
        raise ValueError("entry must keep the yogurt binder")
    return candidate


def serve() -> None:
    line = check_bowl_line(PANTRY_BOWL_LINE)
    print(line)
    if OUTPUT_DIR.is_dir():
        (OUTPUT_DIR / ENTRY_FILENAME).write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    serve()
