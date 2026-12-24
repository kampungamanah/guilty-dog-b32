# Caught Red-Pawed: The Guilty Dog Christmas Picture

[![make.fun](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d.svg)](https://make.fun/bounty/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d) [![rank](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d/kampungamanah/guilty-dog-b32/rank.svg)](https://make.fun/bounty/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d) [![reward](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d/kampungamanah/guilty-dog-b32/reward.svg)](https://make.fun/bounty/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d)

One original picture for the make.fun bounty
[Caught Red-Pawed: The Guilty Dog Christmas Picture Contest](https://make.fun/bounty/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d).

## The picture

A golden retriever sits bolt upright on a dining chair at the ruined
Christmas table, wearing a crooked gold paper cracker crown and a
napkin bib, trying to look innocent: chin lifted, eyebrows raised,
eyes darting sideways at the camera, mouth clamped in a polite smile.
The evidence disagrees — a gravy beard on its muzzle, a red
cranberry paw print stamped on the napkin, one paw raised in a
"wasn't me" gesture still dripping gravy, and the other paw
clutching a turkey drumstick behind its back. Beside it: the turkey
picked clean to the skeleton, a spilled gravy boat, a toppled wine
glass, a bauble in the gravy puddle, scattered sprouts and roast
potatoes, and a trail of cranberry paw prints leading from the
platter straight to the dog. No text anywhere; the joke reads at
thumbnail size.

## How it runs

`main.py` is a pure-standard-library Python 3 program. The artwork
ships beside it as `artwork.png` (1024x1024, under 1 MiB); the
program validates the bytes (PNG signature, per-chunk CRCs, a
first-and-only 13-byte IHDR of exactly 1024x1024 with sane bit
depth/color/compression/filter/interlace fields, at least one
non-empty IDAT, a terminal IEND, and the 1 MiB size gate) and
writes them deterministically and
atomically (temp file + rename) to `/output/entry.png`.

## License

MIT — see [LICENSE](LICENSE).
