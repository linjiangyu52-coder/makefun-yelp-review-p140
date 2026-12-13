"""Write a one-line Yelp review from a game character about its player.

The reviewer is a monk whose player promised a pacifist run and then
found a loophole involving bridges, gravity, and other people's pockets.
"""

from pathlib import Path

MAX_CHARACTERS = 199

RATING = "★★☆☆☆"
HABIT = (
    "He promised a pacifist run, then threw 38 guards off bridges "
    "because 'falling isn't violence,' and looted their pockets on the way down"
)
VERDICT = "I am a monk, not a loophole with fists."


def build_review() -> str:
    """Assemble the star rating, the concrete habit, and the verdict."""
    return f"{RATING} {HABIT}; {VERDICT}"


def validate(review: str) -> None:
    """Fail loudly if the line would break the competition gate."""
    if not review.strip():
        raise ValueError("review is empty")
    if "\n" in review:
        raise ValueError("review must be a single line")
    if len(review) > MAX_CHARACTERS:
        raise ValueError(
            f"review is {len(review)} characters, over the {MAX_CHARACTERS} cap"
        )
    if "★" not in review or "☆" not in review:
        raise ValueError("review must carry its star rating")


def write_review(review: str) -> Path:
    """Write to /output/entry.txt in the grader, beside main.py locally."""
    graded_output = Path("/output/entry.txt")
    target = graded_output if graded_output.parent.is_dir() else Path("entry.txt")
    target.write_text(review, encoding="utf-8")
    return target


def main() -> None:
    review = build_review()
    validate(review)
    target = write_review(review)
    print(review)
    print(f"characters: {len(review)} (cap {MAX_CHARACTERS})")
    print(f"written to: {target}")


if __name__ == "__main__":
    main()
