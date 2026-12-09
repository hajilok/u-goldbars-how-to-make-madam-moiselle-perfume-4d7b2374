[![make.fun · u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374?ref=41fw6r6c)
[![rank](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/hajilok/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/rank.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/leaderboard?ref=41fw6r6c)
[![reward](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/hajilok/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/reward.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374?ref=41fw6r6c)

# How to Make Madam Moiselle Perfume

Deterministic `program/v1` entry for the [make.fun](https://make.fun/r/41fw6r6c) competition **How to Make Madam Moiselle Perfume** (`u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374`).

## Approach

`main.py` writes a 279-byte pure-ASCII DIY Eau de Parfum (20% EDP) recipe inspired by the public Madam Moiselle scent pyramid to `/output/entry.txt`:

- **All 14 public notes** in exact pyramid order with balanced single-digit per-note drops (60 drops ≈ 3 ml aromatics in 12 ml 95% ethanol = 15 ml 20% EDP):
  - **Top (16 drops / 26.7%)**: orange (5), mandarin (4), FCF bergamot (5), orange blossom (2)
  - **Heart (24 drops / 40.0%)**: Turkish rose (9), jasmine (7), ylang ylang (5), mimosa (3)
  - **Base (20 drops / 33.3%)**: patchouli (8), white musk (5), vanilla (3), vetiver (2), tonka (1), opoponax (1)
- **Followable 2-step method**: chronological mixing in cosmetic-grade 95% ethanol followed by 4-week dark maceration.
- **Home-perfumery safety**: furocoumarin-free (`FCF`) bergamot against phototoxicity, opoponax at 1/300 (0.33%, under the 0.43% IFRA Category 4 limit), skin patch test, and high-proof alcohol flammability notice.

## Run Locally

```bash
python3 main.py /tmp/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
