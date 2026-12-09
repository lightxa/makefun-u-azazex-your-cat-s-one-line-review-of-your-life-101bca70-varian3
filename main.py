"""Your Cat's One-Line Review of Your Life Choices.

A deadpan one-line review, written in the cat's own voice, judging its
human's financial choices through feline priorities: food, boxes, sun.

One concrete scene: the human pays monthly for a gym, a meditation app
and four streaming services, then eats instant noodles on the floor,
while the cat sleeps in the box the new phone came in. The punch lands
in the last words, where the expensive gadget is worth exactly one bed.

Pure stdlib, deterministic, no network. Writes exactly one line to
/output/entry.txt, the path the program/v1 harness grades.
"""

# The review. Subscriptions and gadgets up front, the concrete scene in
# the middle, and the turn in the last words: the new phone's box.
LINE = (
    "He subscribes to a gym, a meditation app and four streaming "
    "services, then eats instant noodles on the floor while I sleep "
    "in the box his new phone came in."
)


def main() -> None:
    text = LINE.strip()
    if not (1 <= len(text) <= 199):
        raise SystemExit(f"line is {len(text)} characters, gate needs 1-199")
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
