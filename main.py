"""One-star review, written by the cat — make.fun entry.

Competition: u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91
"""

ENTRY = (
    "One star. Great desk, zero boxes, keyboard always warm but never mine. "
    "I typed my resignation; he called it a typo."
)


def main() -> None:
    output_path = "/output/entry.txt"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
