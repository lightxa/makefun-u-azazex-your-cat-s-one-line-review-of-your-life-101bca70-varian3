"""A cat's one-line review of its owner's life.

The owner collects subscriptions and gadgets; the cat collects the box.
"""

import os

OPENING = "He subscribes to a gym, a meditation app and four "
MIDDLE = "streaming services, then eats instant noodles on the "
CLOSING = "floor while I sleep in the box his new phone came in."

REVIEW = OPENING + MIDDLE + CLOSING


def validate_review(text):
    cleaned = text.strip()
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("review must fit on a single line")
    size = len(cleaned)
    if size < 1 or size > 199:
        raise ValueError("review must be between 1 and 199 characters")
    if cleaned != REVIEW.strip():
        raise ValueError("review text drifted from its parts")
    return cleaned


def main():
    line = validate_review(REVIEW)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
