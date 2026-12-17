"""Luxury Vanilla Coffee Room Scent Recipe entry.

Writes one short recipe to /output/entry.txt (gate: 1-800 UTF-8 chars).
Design: staged simmer — cracked toasted beans for depth without ground
bitterness, vanilla added last so it stays creamy; cocoa/caramel bridge,
orange lift, one cardamom pod only, so no note overwhelms. No extract
(no flammable solvent), room scent only.
"""
import os

ENTRY = """Velvet Espresso Vanilla — room scent only
600 ml water; 30 g coffee beans, cracked coarse; 1 vanilla pod, split, seeds out; 2 tsp brown sugar; 2 tsp cocoa; 2 orange-peel strips (5 cm, no pith); 1 cardamom pod, cracked; 1/8 tsp salt.
1. Toast beans dry on medium heat 2 min, shaking, till fragrant not smoking: depth without ground coffee's bitterness.
2. Add water, sugar, cocoa, peel, cardamom, salt. Bare simmer (small bubbles) 15 min.
3. Stir in vanilla seeds and pod; simmer 5 min only, to keep it creamy. Off heat, cover, steep 5 min.
4. Uncover on lowest heat; add 100 ml hot water each 30 min, discard after 3 hours. Never leave unattended, drink, or apply to skin.
Scent: espresso in vanilla cream, caramel-cocoa beneath, an orange lift, a whisper of cardamom — a hotel lounge at dawn."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
