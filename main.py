"""Write the last-cookie excuse entry to entry.txt.

One line, at most 120 characters: a midnight expiry turned
into an emergency rescue, twist landing on the milk.
"""

import os

ENTRY = (
    "The cookie was about to expire at midnight, so I performed "
    "an emergency rescue with milk."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120 and "\n" not in ENTRY
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
