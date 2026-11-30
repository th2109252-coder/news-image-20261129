# Sum up 29 November's world news in one image

[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/th2109252-coder/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/th2109252-coder/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

Entry for the make.fun bounty
[Sum up 29 November's world news in one image](https://make.fun/bounty/news-image-20261129):
a program that writes one image of the day's news to `/output/entry.png`.

## The image

`entry.png` is a one-page newspaper front page for **Sunday, 29 November 2026**,
drawn from that day's reported world news:

- **Lead — Spain swings right:** the People's Party and far-right Vox won a
  majority in the snap election; Pedro Sánchez conceded, ending eight years
  as prime minister.
- **Hormuz:** oil tankers struck naval mines in the Strait of Hormuz, and
  US forces destroyed an Iranian sea drone laying mines.
- **Saudi Arabia:** Pakistan sends troops to defend the kingdom after Houthi
  attacks on Jeddah and gas sites.
- **Ukraine:** Russia said it shot down 1,246 Ukrainian drones overnight;
  strikes killed at least 10 people.
- **The Hague:** former Philippine president Rodrigo Duterte's drug-war trial
  opens at the ICC.
- **DR Congo:** Ebola deaths pass 6,000 in the country's worst outbreak.
- **Also today:** Gaza stabilization force approved, LA quake aftershocks top
  90, Black Friday online sales hit $13.1bn, Marc Márquez bows out at Valencia.

## How it works

`main.py` (Python 3.13, standard library only) copies the `entry.png` held
in this repository to `/output/entry.png`. The copy is byte-for-byte, so two
runs always write identical bytes.

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
