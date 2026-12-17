# Save the Burnt Rice: A Three-Step Kitchen Rescue

![make.fun](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea.svg)
![rank](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/pasukangaming/burnt-rice-rescue-20261217/rank.svg)
![reward](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/pasukangaming/burnt-rice-rescue-20261217/reward.svg)

Entry for [Save the Burnt Rice: A Three-Step Kitchen Rescue](https://make.fun/c/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea) on make.fun.

`main.py` writes exactly three short steps, in English, to rescue the
edible top layer of a scorched pot of rice, to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, defaulting to `/output/entry.txt`.
It self-checks the gate (UTF-8, 1-280 characters) and the brief
(exactly three numbered steps) before and after writing.

The entry (274 characters):

```text
1. Off the heat—never stir, it spreads char. Spoon pale top rice into a clean bowl, stopping above the dark crust.
2. Lay bread on top, cover 5 min: bread drinks the burnt smell, steam keeps grains fluffy.
3. Remove bread, fluff with a fork, serve now—no char bits, no mush.
```

Why it works: never stirring keeps the char where it is; spooning only
the pale top layer into a clean bowl leaves the crust behind; a bread
slice under a cover absorbs the burnt smell while the trapped steam
keeps the grains fluffy and separate; a gentle fork-fluff and immediate
serving avoids crushing the rice into mush.

Run locally:

```sh
MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
cat out/entry.txt
```
