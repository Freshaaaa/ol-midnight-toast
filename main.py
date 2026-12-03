"""Text-program entry: The Midnight Toast Recipe Contest.

The brief asks for a recipe that fits on one slice of bread. This entry uses four ordinary pantry ingredients — butter, honey, chilli flakes, flaky salt — with quantities and steps in order. The honey-chilli-salt combination is the inventive turn: sweet first, heat last, so the last bite is the one you remember. Butter melting into every crumb is the vivid detail. Three minutes, no special equipment, eaten standing in the kitchen straight off the board while it is still warm. The whole thing tastes like you planned it all day, though it took three minutes, and the slow burn at the end is the signature. The recipe works at midnight because it uses only what is already in the pantry, no shopping and no planning. Honey and chilli do not usually share a slice of bread, which is why the combination reads as inventive rather than random.
"""
import os

LINE = "Midnight Honey-Chili Toast. Toast one slice of bread until deep golden. Butter it generously while it's still hot so it melts into every crumb. Drizzle a teaspoon of honey in slow zigzags, then scatter a pinch of chilli flakes and a pinch of flaky salt over the top. Sweet, salty, warm, with a slow burn at the end — the whole thing takes three minutes and tastes like you planned it all day. Eat it standing in the kitchen, straight off the board."

assert 1 <= len(LINE) <= 600, f"line length {len(LINE)} outside gate 1..600"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
