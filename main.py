"""A kitchen-perfumery recipe inspired by Black Opium.

Coffee and vanilla do the heavy lifting, pear and pink pepper
brighten the opening, and patchouli with cedar grounds the base.
The full 30g formula, with its patch-test warning, is below.
"""

from os import environ, makedirs
from os.path import join

FORMULA = (
    "Inspired-by Black Opium kitchen perfume, 30g batch (not the real perfume). "
    "Weigh into a clean glass bottle: jojoba oil 17g, black coffee 2.5g, "
    "vanilla 3g, jasmine 2g, orange blossom 1.5g, pear 1.5g, pink pepper 0.5g, "
    "patchouli 1g, cedar 1g (use diluted fragrance oils sold for skin). "
    "Add jojoba first, then each note, swirling gently after each; cap and "
    "label with date. Macerate 14 days in a dark cupboard, shaking once daily, "
    "then cure 7 more days before use. Patch-test a drop on the inner wrist "
    "and wait 24 hours; stop if irritated. Keep away from eyes, children and "
    "flames; do not ingest."
)


def main() -> None:
    target_dir = environ.get("OUTPUT_DIR", "/output")
    makedirs(target_dir, exist_ok=True)
    with open(join(target_dir, "entry.txt"), "w", encoding="utf-8") as out:
        out.write(FORMULA + "\n")


if __name__ == "__main__":
    main()
