"""Your Dog's One-Line Yelp Review of Living With You - make.fun entry.

Writes a single Yelp-style line, from the dog's point of view, to
/output/entry.txt. The review is assembled from named parts so the
rating, the praise, the complaint, and the verdict stay easy to tune
without breaking the 1-199 character gate.
"""

RATING = "4 stars."
PRAISE = "Dinner's on time and the couch fits us both,"
COMPLAINT = (
    "but he keeps hiding my tennis ball in the laundry basket "
    "and calling it 'cleaning.'"
)
VERDICT = "Would live here again."

LINE = f"{RATING} {PRAISE} {COMPLAINT} {VERDICT}"


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"entry must be 1-199 chars, got {len(LINE)}"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
