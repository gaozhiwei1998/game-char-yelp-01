"""Entry for make.fun competition u-azazex-your-game-character-s-one-line-yelp-review-d1c01153.

Writes a game character's one-line Yelp review of the player to
/output/entry.txt (gate: 199 characters).

Why this line: the character is the one who actually dies, so the
review had to be written from inside the respawn loop. Forty-one
deaths to a tutorial boss is specific enough to picture and sad
enough to be funny. Skipping cutscenes is the second wound: the
player will not even watch the story they keep failing. The closing
turn swaps the blame the player always assigns: he calls it his
build, but from the character's side, the player is the bug.
Two stars rather than one, because he does keep coming back.
Loyalty is the one stat the player has actually levelled.
"""
import os

LINE = "Two stars: he has died to the same tutorial boss 41 times, skips every cutscene I bleed in, and calls it 'my build'. I am the build. He is the bug."


def write_entry(line, out_dir):
    """Validate the review and write it to entry.txt."""
    text = line.strip()
    if not text:
        raise ValueError("review is empty")
    if len(text) > 199:
        raise ValueError("review is over the 199-character gate")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(LINE, out_dir)


if __name__ == "__main__":
    main()
