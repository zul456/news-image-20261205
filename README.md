# The World — 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/zul456/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/zul456/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

One image summing up the world's news of Saturday 5 December 2026, drawn as a
newspaper front page. `draw.py` draws `entry.png` with PIL; `main.py`
validates it against the gate (PNG, at most 1 MiB, at most 1024×1024),
places it into the output directory and exits 0. The image is drawn
deterministically: two runs produce identical bytes.

## The six stories

1. **United States** — Nidal Hasan, convicted of killing 13 people and
   wounding 32 in the 2009 Fort Hood shooting, is executed by firing
   squad at Fort Hood, Texas — the US military's first such execution
   since the Second World War; pronounced dead at 1:17 p.m. (Reuters)
2. **Middle East** — Iran's military says the US F-16 lost near the
   Strait of Hormuz was shot down by another American jet; its Mehr
   agency withdraws an earlier claim of an Iranian shootdown. The pilot
   was rescued and is in good condition. (Reuters)
3. **Ukraine** — Russian attacks kill at least 12 people across Ukraine
   overnight and on Saturday, officials say, after missiles target Kyiv
   and the Kaniv hydroelectric dam on the Dnipro river. (Reuters)
4. **Pakistan** — Separatist gunmen storm Barrick's Reko Diq copper-gold
   mine in Balochistan, killing at least five and taking about 30
   hostages, including two Australians; troops rescue more than 950
   workers. (AP / CNN)
5. **China** — The Tianwen-2 probe collects its first samples from
   near-Earth asteroid 2016 HO3 (Kamo'oalewa) at 11:59 a.m. Beijing
   time. China is the third country to sample an asteroid; the samples
   return to Earth in late 2027. (Xinhua / SpaceNews)
6. **Britain** — MI6 chief Blaise Metreweli warns at the Doha Forum of
   "potentially catastrophic risks" from AI and urges crisis hotlines
   between the West and China; she also says Russia has suffered 1.6
   million casualties in Ukraine. (AP / Reuters)

## Run it

Draw the image (needs Pillow):

```sh
python3 draw.py
```

Run the entrypoint (Python 3.13, standard library only, no network):

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Verify it

Run the program into two directories and compare — both files must match:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
MAKEFUN_OUTPUT_DIR=out2 python3 main.py
cmp out/entry.png out2/entry.png
sha256sum entry.png out/entry.png
```

`entry.png` (1024×1024, 122,820 bytes, sha256
`26deaa91836418d766fd5ba1326dd9610ff85310ee65e7942993fec11f929726`).

---

<sub>Entered on [make.fun](https://make.fun/?ref=kz2xm0e8&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards</sub>
