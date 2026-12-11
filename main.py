"""Write the Letter a Friend Needs After Their First Crypto Mistake.

A short, warm letter to a friend who just made their first crypto mistake.
One honest lesson, earned and specific: a loss on the screen isn't a loss
until you lock it in -- don't make a permanent decision in a temporary
feeling. The program writes the letter, and nothing else, to
$MAKEFUN_OUTPUT_DIR/entry.txt (UTF-8, 1-700 characters).
"""

import os

LETTER = (
    "Don't beat yourself up \u2014 I sold my first coin at half price in a panic, "
    "then watched it climb back past what I paid a week later. I called my "
    "sister. She just said, 'So? You still eat tonight, right?' The money "
    "wasn't gone when the price fell. It was gone the second I hit sell with "
    "shaking hands.\n"
    "\n"
    "So here's the one lesson that stuck: a loss on the screen isn't a loss "
    "until you lock it in. Prices fall. That's what they do. Your job isn't "
    "to never watch a number go down \u2014 it's to not make a permanent "
    "decision in a temporary feeling.\n"
    "\n"
    "You still have the rest of your money, and you still have your head. "
    "Keep both. Tomorrow morning the chart will still be there. So will you."
)


def main() -> None:
    # Enforce the competition gate inside the program itself: the letter
    # must be UTF-8 text of 1 to 700 characters, not only whitespace.
    if not 1 <= len(LETTER) <= 700 or not LETTER.strip():
        raise ValueError(
            f"letter is {len(LETTER)} characters; gate requires 1-700"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
