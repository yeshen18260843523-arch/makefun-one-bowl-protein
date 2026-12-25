"""Five-minute protein bowl, served as a single recipe line."""

import os

BOWL_LINE = (
    "Greek yogurt and cottage cheese whisked with chopped rotisserie "
    "chicken, cucumber, everything spice and lemon, spooned over warm "
    "microwave rice."
)


def serve_bowl() -> str:
    if len(BOWL_LINE) > 180 or "\n" in BOWL_LINE:
        raise ValueError("bowl overflowed its one-line limit")
    return BOWL_LINE


def main() -> None:
    line = serve_bowl()
    print(line)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as bowl_file:
            bowl_file.write(line + "\n")


if __name__ == "__main__":
    main()
