# This file is an entry for the make.fun bounty
# 'Donut Duel: Recipes Go Head to Head'.
# The whole program is one donut duel in a single line.
# Running this module serves that line to standard output.
# The line was checked against the bounty's rules.
"""A compact entry for a head-to-head donut recipe bounty.

The duel is presented as one carefully chosen sentence.
The program checks the bounty's length limit before serving it.
Running the module prints the sentence as its complete result.
"""

LINE = "Glazed vs. jelly, round twelve: the glazed is a champion that never misses, but the jelly lands one bite of raspberry and the crowd forgets the champ entirely."


def main() -> None:
    """Check the bounty limit and print the donut duel."""
    assert len(LINE) <= 1000
    from pathlib import Path

    output_dir = Path("/output")
    # Save the judge's entry file when its output directory is available.
    if output_dir.is_dir():
        (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
