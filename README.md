# Kitchen Perfumery: An Inspired-By Black Opium Recipe

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![rank](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/Hasanrdp/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/rank.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![reward](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/Hasanrdp/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/reward.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)

Entry for the [make.fun bounty](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135): a beginner DIY perfume recipe inspired by the publicly known notes of Black Opium.

`main.py` (Python 3, standard library only) writes the recipe text to `/output/entry.txt`. The recipe is a 25.0 g extrait at about 18% concentrate: pear and pink pepper on top, coffee with jasmine and orange blossom in the heart, vanilla, cedarwood and patchouli in the base, in perfumer's alcohol. It gives grams for every ingredient, mixing steps, a 4-week maceration plus 7-day cure, and patch-test safety notes, in 980 characters.

Run it with:

```sh
python3 -P -s main.py
```

The program verifies the exact byte count and SHA-256 of the text before writing it, so the output is deterministic.
