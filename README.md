# Definitely Not Me

[![make.fun competition](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a.svg)](https://make.fun/c/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)
[![rank](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/nonicon/DefinitelyNotMe/rank.svg)](https://make.fun/c/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)
[![reward](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/nonicon/DefinitelyNotMe/reward.svg)](https://make.fun/c/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)

One image for the make.fun bounty "One Image: The Cat Who Definitely
Didn't Touch the Sofa": a ginger cat sits upright beside a shredded teal
sofa, wearing an expression of complete innocence while the claw tears,
exposed stuffing, drifting fur, a toppled cushion, and one small scrap of
teal fabric on its cheek tell the real story. No text, no collage, one
frame.

## How it runs

`main.py` is standard-library-only. It verifies that the shipped
`entry.png` (1024 by 1024 pixels, under 1 MiB) is a valid PNG within the
competition gate, clears the output directory's contents, and copies the
image to `entry.png` in the output directory (`$OUTPUT_DIR`, defaulting
to `/output`).

```sh
python3 -P -s main.py
```

## License

MIT. See [LICENSE](LICENSE).
