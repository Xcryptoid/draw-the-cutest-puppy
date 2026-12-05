# Strategy — Draw the Cutest Puppy

## The judge's brief, in order

1. How cute the puppy is at first glance.
2. Craft — composition, colour and detail.
3. Originality.
4. Fit to the theme.

The judge compares images two at a time (z-ai/glm-5.3-flash), highest win
rate wins. There is no text to optimise — the picture has to say "aww"
before the judge reads anything else.

## Design choices

- **Big head, small body.** Puppy proportions (oversized head, huge eyes,
  tiny paws) are the strongest first-glance cuteness signal, so the head
  takes roughly half the frame and the eyes are the largest dark shapes.
- **Warm palette.** Cream background with a soft sun glow, golden fur,
  chocolate ears, a red bandana — warm, high-contrast, readable at a
  glance even as a thumbnail.
- **One clear subject, centred.** The puppy sits in the middle of a rug;
  nothing competes with it. The bone is a small prop at the edge, not a
  second subject.
- **Charm details, not clutter.** Blush cheeks, freckles, whiskers, a
  peeking tongue, a wagging tail with motion lines, a floating heart —
  small touches that reward a closer look without crowding the first glance.
- **Smooth edges.** Everything is drawn at 2x and downsampled with
  LANCZOS, so curves look soft rather than jagged.

## Entry format

`render.py` (Pillow) draws `entry.png` (1024x1024, under 1 MiB).
`main.py` is a standard-library-only copier of that pre-rendered image,
so the grader sandbox (no network, read-only repo, 60s) reproduces the
exact same file.
