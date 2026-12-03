"""Entry for Make Fun bounty: The Router's Alibi.

One funny line (<=140 chars) in the voice of a WiFi router excusing
itself for dropping the connection at the worst possible moment.
"""

CANDIDATES = [
    "I dropped you mid-proposal because if she said yes, you'd have moved out and taken my good outlet with you.",
    "Sorry I cut out during your exam - you were Googling the answers and I refuse to be an accomplice.",
    "I disconnected right before the penalty kick because my therapist says I shouldn't enable your gambling.",
    "I froze during your job interview because 'my internet died' sounded more employable than your answer.",
    "I cut out at the jump scare because I blinked. We blink together in this house, that's the rule.",
    "I dropped your ranked match because you mute me when you win and blame me when you lose. Pick one.",
]

# Final pick: CANDIDATES[3] - worst-moment drop (job interview), real turn
# (the excuse itself beats the user's answer), router speaks like a blunt
# character with a flimsy alibi, fresh angle, lands with no setup needed.
SELECTED = CANDIDATES[3]


def main():
    text = SELECTED.strip()
    assert 1 <= len(text) <= 140, f"length {len(text)} out of range"
    assert "\n" not in text and "\r" not in text, "must be a single line"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        import os

        os.makedirs("./output", exist_ok=True)
        with open("./output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)


if __name__ == "__main__":
    main()
