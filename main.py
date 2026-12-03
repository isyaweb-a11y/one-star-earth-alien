"""One-Star Earth: An Alien's Verdict — entry writer."""

REVIEW = (
    "One star: check-in took four billion years, the room floods and "
    "burns in the same week, and the other guests keep setting fire "
    "to the furniture. Lovely sunsets, though."
)


def main() -> None:
    import os

    assert 1 <= len(REVIEW) <= 250, len(REVIEW)

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
