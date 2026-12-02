import os

TEXT = (
    "One Pound Banana Cake\n"
    "Heat oven to 325F/165C. Grease and line a 9x5in loaf pan.\n"
    "Need: flour 1lb/454g, butter 1lb/454g soft, sugar 1lb/454g, "
    "eggs 1lb/454g (about 9, room temperature), very ripe bananas "
    "1lb/454g peeled (about 4), baking soda 1tsp/5g, salt 1tsp/6g, "
    "vanilla 2tsp/10ml.\n"
    "1 Mash bananas until smooth. 2 Beat butter and sugar 3 minutes "
    "until pale and fluffy. 3 Beat eggs in one by one. 4 Stir in banana "
    "and vanilla. 5 Fold in flour, soda and salt just until no streaks "
    "remain. Pour into pan and smooth the top.\n"
    "Bake 75-85 minutes until deep golden, fragrant, springy, and a "
    "skewer is clean; check at 70 minutes. Cool 15 minutes in pan, "
    "then rack. Slice warm: buttery crumb.\n"
    "Variations: 1) fold in 100g chocolate chips and 50g walnuts; "
    "2) marble: swirl 2tbsp cocoa into a third of the batter.\n"
    "Tips: 1) moist crumb: tent foil at 50 minutes if darkening fast; "
    "2) even rise: fold gently and stop at no streaks; 3) banana "
    "flavour: use black, sweet bananas and mash fully."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
