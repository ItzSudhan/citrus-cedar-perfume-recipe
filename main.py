"""Writes one inspired-by perfume recipe to $MAKEFUN_OUTPUT_DIR/entry.txt."""
import os

ENTRY = """\
CITRUS CEDAR EAU DE PARFUM (20 g, 15%)
Inspired by Bleu de Chanel's public notes; not its formula.

3.0 g essential oils, on a 0.01 g scale:
Base: 0.7 g cedarwood, 0.6 g sandalwood (or amyris), 0.4 g frankincense
Heart: 0.5 g grapefruit, 0.3 g ginger
Top: 0.4 g lemon, 0.1 g peppermint
Plus 17.0 g perfumer's alcohol (or 95% grain alcohol)

1. Weigh the oils into a 30 ml glass spray bottle, base first.
2. Add the alcohol, cap, swirl 1 minute.
3. Leave in a dark cupboard 3 weeks; swirl weekly.
4. Cloudy? Chill overnight, pour through a coffee filter.
5. Store cool and dark; keeps a year.

Safety: keep lemon at 0.4 g; more can burn skin in sun. Never put neat oils on skin. Patch test: dab the finished perfume on the inner arm, wait 48 h; any redness or itch, wash off; don't use it.
"""


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
