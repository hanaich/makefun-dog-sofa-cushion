# One Image: Dog Pretending It Never Touched the Sofa Cushion

[![make.fun bounty](https://make.fun/badge/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1.svg)](https://make.fun/bounty/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1)
[![rank](https://make.fun/badge/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1/hanaich/makefun-dog-sofa-cushion/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1)
[![reward](https://make.fun/badge/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1/hanaich/makefun-dog-sofa-cushion/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1)

An original 1024×1024 editorial-cartoon image for the make.fun bounty
**"One Image: Dog Pretending It Never Touched the Sofa Cushion"**.

## The image

A golden retriever sits perfectly upright and dignified in a cozy living
room, chin raised, chest out — acting completely innocent. The evidence
says otherwise: two teal sofa cushions are torn open with stuffing bursting
out, clouds of white fluff cover the sofa, rug and air, and tufts are stuck
all over the dog — a full fluff "wig" on its head, one tuft balanced on its
nose, more on its chest, paws and tail. The guilty side-eye, raised worried
eyebrows and tight closed-mouth smile sell the joke instantly, with no
words needed: *it was already like that when I got here.*

- Square 1024×1024 PNG, under 1 MiB (`entry.png`)
- Warm editorial-cartoon craft: clean composition, rich teal/amber colour,
  expressive face and body language
- No text anywhere in the image

### Composition & comedy notes

The dog anchors the centre-right of the frame, upright like a portrait
sitter, while the two torn cushions form a diagonal of evidence running
from the sofa seat down to the rug — the eye travels culprit, crime
scene, culprit again. White stuffing is the visual thread tying them
together: it bursts from both cushions, drifts through the air, and
lands on the dog itself as a wig, a nose tuft, and specks on chest,
paws and tail, so the denial collapses from every angle. The teal sofa
against the amber dog and lamplight keeps the silhouette readable at
thumbnail size, and the cozy, orderly room (books, mug, lamp) makes the
chaos funnier by contrast: everything else behaved, only the cushions
and the dog did not.

## Run

```bash
python3 main.py
```

This copies the bundled `entry.png` to `/output/entry.png` (falling back to
a local `output/` directory when `/output` is unavailable), after asserting
the image is a 1024×1024 PNG of at most 1 MiB and that the output copy is
byte-identical to the source. The run is deterministic: repeated runs
produce the identical file and print the same SHA-256 digest.

## Files

- `entry.png` — the original square image
- `main.py` — copies `entry.png` to `/output/entry.png` with size checks
- `LICENSE` — MIT
- `.makefun/owner.json` — make.fun owner wallet
