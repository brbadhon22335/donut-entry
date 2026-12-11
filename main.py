import os

ENTRY = """Brown-Butter Cardamom Donuts with Salted Honey Glaze (makes 12)

Dough: 500g bread flour, 60g sugar, 7g instant yeast, 8g salt, 2g ground cardamom, 240ml milk at 38C, 2 room-temperature eggs, 60g butter browned and cooled, 5ml vanilla.
Glaze: 200g icing sugar, 60g honey, 45ml milk, 2g salt, 5ml lemon juice. Plus 1.5L neutral frying oil.

1. Whisk flour, sugar, yeast, salt, cardamom. Add milk, eggs, brown butter, vanilla; knead 8-10 minutes until smooth and elastic, stretching thin without tearing.
2. Cover, rise 60-75 minutes until doubled. Roll to 12mm; cut 8cm rings with 3cm holes. Place on parchment squares, cover, proof 30-40 minutes until puffy; a fingertip dent should spring back slowly.
3. Heat oil to 175C. Lower in 2-3 donuts on their parchment, pull paper out with tongs. Fry 60-90 seconds per side until deep golden; drain on a rack 2 minutes.
4. Whisk glaze thick but pourable. Dip warm tops, let excess drip, set glaze-up 10 minutes. Pillowy and warmly spiced; eat today.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
