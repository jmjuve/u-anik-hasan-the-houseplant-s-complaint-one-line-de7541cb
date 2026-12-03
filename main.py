#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

A single-sentence lament from a neglected houseplant, delivered with
the full gravity of a legal filing.
"""


def complaint() -> str:
    """Return the houseplant's one-line complaint."""
    # Spell out the number so the line reads as spoken, not tallied.
    days_without_water = "Seven"
    return (
        f"{days_without_water} days without water and my roots just filed "
        "for emancipation \u2014 and hired a cactus as their lawyer."
    )


def main() -> None:
    print(complaint())


if __name__ == "__main__":
    main()
