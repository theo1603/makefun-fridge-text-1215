#!/usr/bin/env python3
"""Write the fridge's 3am text to /output/entry.txt."""
import os

# Revised after the first run: traded the generic leftovers gag for the
# specific, recognisable 3am ritual — "just water," while staring at cake —
# and gave the fridge a needy texting voice ("u up?") with a dry close.
LINE = (
    "u up? 3am, third trip for 'just water,' third stare at the cake. "
    "drink the water. close me. we both know how this ends."
)


def main() -> None:
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
            break
        except OSError:
            continue
    print(LINE)


if __name__ == "__main__":
    main()
