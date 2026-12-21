import os

ENTRY = """Black Opium-inspired kitchen perfume, 30 g batch (about 35 ml). Weigh on a 0.1 g scale; absolutes are 10% dilutions in perfumer's alcohol.
Top: pear accord 0.4 g, pink pepper oil 0.1 g.
Heart: black coffee CO2 10% 0.8 g, jasmine absolute 10% 0.7 g, orange blossom absolute 10% 0.5 g.
Base: vanilla absolute 10% 1.1 g, vanillin 0.2 g, patchouli oil 0.3 g, cedarwood oil 0.5 g.
Fragrance total 4.6 g. Add perfumer's alcohol (or 96% ethanol) 25.4 g.
Steps: 1) Put alcohol in a clean glass bottle. 2) Add base, then heart, then top, swirling 10 seconds after each. 3) Cap, label with date and ingredients, keep dark and cool. Shake gently once a day for 14 days maceration, then rest 7 more days curing; sniff on paper, not from the bottle. If harsh, rest another week. Decant into a spray bottle, leaving sediment behind.
Safety: patch test one spray on inner elbow, wait 24 hours; stop if red or itchy, never on broken skin. Keep from eyes, flames, children; do not drink."""


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
