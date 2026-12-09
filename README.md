[![make.fun · u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374?ref=41fw6r6c)
[![rank](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/hajilok/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/rank.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/leaderboard?ref=41fw6r6c)
[![reward](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/hajilok/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/reward.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374?ref=41fw6r6c)

# How to Make Madam Moiselle Perfume

Deterministic `program/v1` entry for the [make.fun](https://make.fun/r/41fw6r6c) competition **How to Make Madam Moiselle Perfume** (`u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374`).

## Approach

`main.py` writes a 280-byte pure-ASCII 5-line DIY Eau de Parfum recipe card inspired by the public Madam Moiselle scent pyramid to `/output/entry.txt`:

- **All 14 public notes** in exact pyramid order with a classic `30:30:40` chypre balance (50 oil drops ≈ 2.5 ml in 15 ml 95% ethanol = 17.5 ml at 14.3% EDP):
  - **Top (15 drops / 30%)**: orange (5), mandarin (3), FCF bergamot (5), orange blossom (2)
  - **Heart (15 drops / 30%)**: Turkish rose (9), jasmine (2), ylang ylang (2), mimosa (2)
  - **Base (20 drops / 40%)**: patchouli (8), white musk (5), vanilla (3), vetiver (2), tonka (1), opoponax (1)
- **Followable 2-step method**: combine `15ml 95% ethanol + oil drops`, mix, and age in the dark for 4 weeks.
- **IFRA-51st-compliant home safety**: furocoumarin-free (`FCF`) bergamot against phototoxicity; jasmine (`0.57% <= 0.60%`), ylang ylang (`0.57% <= 0.73%`), and opoponax (`0.29% <= 0.43%`) all within IFRA Category 4 limits; plus explicit skin patch-test and flammability warnings.

## Run Locally

```bash
python3 main.py /tmp/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
