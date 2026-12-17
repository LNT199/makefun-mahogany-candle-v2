import os
from pathlib import Path

ENTRY = """Mahogany, Teakwood & Frosted Lavender Candle
Inspired-by original, public notes only: rich mahogany, black teakwood, dark oak, frosted lavender.
Makes one 75 mm jar, 198 g pour. Wax: 126 g soy wax + 54 g coconut wax (180 g). Fragrance 18 g = 10% load: mahogany 7.2 g, black teakwood 5.4 g, dark oak 3.6 g, frosted lavender 1.8 g. Wick: CD-12 cotton wick, 0.4 g tab, sized for 70-80 mm jar.
Stick wick centre; warm jar to 50 C. Melt in water bath at 75 C, never direct heat. Cool to 65 C, add fragrance, stir 2 min in figure-eights, scraping sides. Cool to 55 C, pour slow down wick, stopping 12 mm below rim. Tap out bubbles, peg wick centred, leave undisturbed 24 h; heat-gun any sinkhole 10 s.
Notes: weigh, don't eyeball; coconut cuts frosting, soy carries throw. Pour steadily; test away from drafts.
Lid, cure 14 days: lavender softens first, then woods merge. First burn 3 h for full melt pool.
Safety: trim wick to 5 mm, burn max 4 h, never unattended, stop at 10 mm wax left."""


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
