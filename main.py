"""Letter to Your Future Self: One Crypto Lesson.

Writes the letter to /output/entry.txt (UTF-8, 1-500 chars).
The letter: one real night, one real bill, one rule for the future self.
"""

import os

LETTER = (
    "Dear future me,\n"
    "\n"
    "Remember the night you paid $212 in gas to claim a $38 airdrop? "
    "You hit confirm three times; the first two looked dead - and all "
    "three went through. The lesson: in crypto the fee is the price, "
    "not the fine print. Now you check the gas before the reward, and "
    "you never click confirm twice. If the gas costs more than the "
    "prize, it isn't free - it's a bill with better marketing. Keep "
    "this letter next to your seed phrase. The next free thing will "
    "come. Let it wait.\n"
    "\n"
    "- Past you"
)


def main():
    os.makedirs("/output", exist_ok=True)
    text = LETTER.strip()
    assert 1 <= len(text) <= 500, f"entry is {len(text)} chars, must be 1-500"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
