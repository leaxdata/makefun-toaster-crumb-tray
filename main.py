"""The Full Charcoal Finish — a one-line excuse from the toaster itself.

The joke is told in first person by the toaster: months of an ignored
crumb tray, a fork stabbing, and a browning dial set to 9 for "a little
colour" build up to the inevitable punchline — the sourdough got the
full charcoal finish. The owner asked for colour; the toaster delivered.
"""

import os

LINE = (
    "You ignored my crumb tray since March, stabbed me with a fork, "
    "and chose 9 for 'a little colour', so I gave your sourdough "
    "the full charcoal finish."
)


def main() -> None:
    # The bounty caps the entry at 160 characters; the line itself is
    # exactly 148, leaving room for the trailing newline (149 total).
    assert len(LINE) == 148, f"line must be exactly 148 chars, got {len(LINE)}"
    output = LINE + "\n"
    assert len(output) <= 160, f"output must be at most 160 chars, got {len(output)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(output)


if __name__ == "__main__":
    main()
