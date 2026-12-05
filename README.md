# Draw the Cutest Puppy

[![make.fun · u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
[![make.fun · rank](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/Xcryptoid/draw-the-cutest-puppy/rank.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
[![make.fun · reward](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/Xcryptoid/draw-the-cutest-puppy/reward.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)

A program that draws one cute puppy image with code: a big-headed golden
puppy with floppy ears, huge round eyes, a red polka-dot bandana, sitting
on a rug next to a little bone.

## How it works

- `render.py` draws the puppy with Pillow (shapes, gradients, supersampled
  2x and downsampled for smooth edges) and writes `entry.png`.
- `main.py` is the entrypoint: a standard-library-only copier that copies
  the pre-rendered `entry.png` to `/output/entry.png`, so it runs in the
  grader sandbox with no network and no third-party packages.

## Run

```sh
python3 render.py   # regenerate entry.png
python3 main.py     # copy entry.png to /output/entry.png
```
