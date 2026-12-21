# Good Girl, Inspired: A Kitchen Perfumery Recipe

[![make.fun · u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![rank](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/gdd-sys/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/rank.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![reward](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/gdd-sys/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/reward.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)

A beginner DIY perfume **inspired by** Carolina Herrera Good Girl's public
notes only — almond, coffee, tuberose, jasmine sambac, tonka bean, cacao
and vanilla. It is an original interpretation, **not a clone** and not the
commercial formula.

`main.py` writes the ≤1000-character entry to `/output/entry.txt`, after
parsing every gram amount back out of the entry text and verifying the
batch maths, length, note coverage and safety wording.

## Formula — 30.00 g batch, 15% fragrance

| Grams | % of batch | Material (purchasable) | Note / role |
|------:|-----------:|------------------------|-------------|
| 25.50 | 85.0 | Perfumer's alcohol | Carrier / dilution |
| 0.60 | 2.0 | Bitter almond oil (fragrance grade) | Top: almond |
| 0.60 | 2.0 | Coffee CO2 extract | Top: coffee |
| 0.75 | 2.5 | Tuberose absolute | Heart: tuberose |
| 0.60 | 2.0 | Jasmine sambac absolute | Heart: jasmine sambac |
| 0.45 | 1.5 | Cacao absolute | Base: cacao |
| 0.60 | 2.0 | Tonka bean absolute | Base: tonka bean |
| 0.90 | 3.0 | Vanilla absolute | Base: vanilla |
| **30.00** | **100.0** | **Total** (fragrance 4.50 g = 15%) | |

Design notes: vanilla is the largest fragrance share so the dry-down reads
warm and sweet; tuberose leads the white-flower heart slightly over
jasmine sambac because it carries the creamy floral signature; almond and
coffee open at equal, moderate shares so neither turns harsh; cacao stays
lowest because absolutes are potent and can muddy the florals; tonka
bridges cacao and vanilla. The arc is almond/coffee → white flowers →
cacao/tonka/vanilla.

## Method (summary)

1. On a 0.01 g scale, weigh the alcohol into amber glass, then add base,
   heart and top materials in that order. Swirl until dissolved; let
   absolutes rest unheated — never warm over a flame.
2. Cap, label the ingredients and date, and macerate in a cool, dark
   place for 3 weeks, shaking gently daily during week 1.
3. Rest 48 hours, paper-filter if cloudy, transfer to a clean spray
   vial, and cure 1 more week before judging the scent.

## Safety

- Patch-test 1 spray on the inner elbow and wait 24 hours before wider
  use; stop if irritation occurs.
- Check each material's IFRA limit and allergen declaration with its
  supplier, and never exceed supplier/IFRA maxima — bitter almond and
  absolutes in particular can be restricted.
- Avoid eyes and broken skin; keep away from children and pets; not
  edible — do not ingest.
- Alcohol is flammable: keep away from flame and heat; never heat the mix.
- Start with 1 spray and do not increase the 15% strength.

## Run

```bash
python3 main.py
```

Writes `/output/entry.txt` and prints the verified gram/percentage
breakdown. No dependencies beyond the Python 3 standard library.

## License

MIT — see [LICENSE](LICENSE).
