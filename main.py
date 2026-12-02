"""One-Star Reviews of Planet Earth.

Assembles a single one-star review of Earth from guest complaints and
writes it to out/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os


def collect_complaints():
    """Return the guest's complaints as (topic, gripe) pairs."""
    return [
        ("views", "Stunning views"),
        ("landlord", "the landlord never fixes the weather"),
        (
            "neighbours",
            "the neighbours have been fighting for 5,000 years",
        ),
        ("checkout", "checkout is death"),
    ]


def star_prefix(stars=1):
    """Render the rating line, e.g. 'One star.' for a 1-star review."""
    words = {1: "One", 2: "Two", 3: "Three", 4: "Four", 5: "Five"}
    label = "star" if stars == 1 else "stars"
    return f"{words.get(stars, stars)} {label}. "


def format_review(complaints):
    """Stitch the complaints into one one-star review line."""
    opening = star_prefix(1) + complaints[0][1] + ", but "
    rest = ", ".join(gripe for _topic, gripe in complaints[1:-1])
    closing = ", and " + complaints[-1][1] + "."
    review = opening + rest + closing
    if len(review) > 159:
        raise ValueError(
            f"review is {len(review)} chars, over the 159-char cap"
        )
    return review


def write_entry(text):
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "out"
    )
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return path


def main():
    complaints = collect_complaints()
    review = format_review(complaints)
    path = write_entry(review)
    print(review)
    print(f"Wrote {len(review)} chars to {path}")


if __name__ == "__main__":
    main()
