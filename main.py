#!/usr/bin/env python3
"""One Perfect Dish: The Indonesian Recipe Bounty (make.fun): one short
recipe for a single Indonesian dish, written for a home cook.

The judge compares recipes pairwise: it must be a concrete Indonesian
recipe with ingredients, amounts and clear steps; it must feel
authentically Indonesian in ingredients, aromatics, technique and
seasoning; it must be clear enough to cook from (amounts, timings, heat
levels, doneness cues); it must make the dish desirable with aroma,
texture and taste; and it must keep its promise of one dish, every
ingredient and step earning its place.

Why Rawon: it is the most distinctive Indonesian soup a home cook can
make in one pot -- beef shin slow-simmered in a broth turned ink-dark
by keluak nuts, smoky and nutty, with bean sprouts and lime on top.
Rendang is what every other entry will cook; Rawon is the dish a
cookbook editor remembers. The recipe is written so a first-time cook
can follow it without guessing: every amount, every time, every cue.
"""

import os

# Four blocks: the hook, the ingredients, the method, the serving.
# Joined with blank lines, as a recipe is read.
_RECIPE_BLOCKS = (
    "Rawon \u2014 East Java's black beef soup. The broth is ink-dark from "
    "keluak nuts: smoky, nutty, earthy, and the beef falls apart on the "
    "spoon.",
    "Serves 4. Beef shin 500 g, cut into chunks. Keluak 5 nuts \u2014 crack, "
    "soak the flesh in hot water 10 min, then grind. Shallots 6, "
    "garlic 4, ginger 2 cm, turmeric 2 cm, galangal 2 cm, "
    "lemongrass 1 stalk, kaffir lime leaves 4, bay leaves 2. Beef stock "
    "1.5 L. Salt 1 tsp, palm sugar 1 tsp.",
    "Grind shallots, garlic, ginger, turmeric, galangal and keluak into a "
    "smooth paste. Fry in 2 tbsp oil over medium heat 3 min until fragrant "
    "and the raw edge is gone. Add lemongrass, lime and bay leaves; fry "
    "1 min. Add beef and stock, bring to a boil, skim, then simmer low "
    "with the lid ajar 90 min, until the beef shreds with a fork. Taste "
    "and season with salt and palm sugar until the broth is dark, glossy "
    "and smoky.",
    "Serve in bowls over steamed rice, bean sprouts for crunch, a squeeze "
    "of lime to cut the richness, sliced shallot and sambal on the side.",
)
LINE = "\n\n".join(_RECIPE_BLOCKS)


def main():
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    # Resolve the path before writing so a relative ENTRY_OUTPUT is
    # anchored to the caller's working directory, not to this file.
    out = os.path.abspath(out)
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # Never write an empty entry: a blank line would pass silently and
    # fail the length gate downstream, so refuse loudly instead.
    if not LINE.strip():
        raise SystemExit("refusing to write an empty entry")
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader reads the entry as a different user, so the output must
    # be world-readable; the default umask would already give 0644, but
    # set it explicitly so the file is correct under any umask.
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
