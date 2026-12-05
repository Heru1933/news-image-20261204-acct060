# Build notes — news-image-20261204 (acct060)

## Image

- `entry.png` (1024×1024, 977,060 bytes, sha256
  `c1bf54ccb47bffb5cea0d890e1684011e02baedc1b654080649514af27731375`)
  is pre-rendered: a 42-story newspaper front page for Friday
  4 December 2026, matching the user's reference layout (navy header,
  numbers strip, UTC timeline, 15 drawn heroes, 27 in-brief stories,
  numbered world map with real Natural Earth coastlines).
- This account's variant (seed 60) differs from the approved reference
  only in its 15 drawn hero illustrations; layout, text, numbers, map
  and the Bitcoin chart are identical. The variant sha was checked
  against `variants/MANIFEST.txt`.
- Hero 2 (Bitcoin) is a candlestick downtrend chart ($53k → $42k) with
  a drawn ₿ coin; the map uses real coastlines, not hand-drawn shapes.
- `main.py` is a fresh copy-entrypoint written for this account: it
  copies `entry.png` to `$MAKEFUN_OUTPUT_DIR` (fallback: a temp folder
  outside the repo), verifies the copy byte-for-byte with SHA-256, and
  exits 0. Stdlib only; it never writes inside the repo. The copy helper
  returns the verified digest, which the script prints in full.
- Anchor: drand round 34559980 (`b75667a3964c0e3da6b19bab119a699b4895cf1c`),
  wallet `8Bz6RF61BDBEeeHp6rJDjdFrYjAHj4rBTueTPRfMauz4`.

## Stories and dates

- 42 stories, all first published on 4 December 2026: 26 from the
  user's hard-news file (Part A) and 16 from same-day research.
- Excluded on date grounds: the Sarov blast (evening of 3 December)
  and reference-only items never verified in either source.
- Bitcoin figures use full-day verified numbers: broke below $50,000
  first time since August 2024; evening flush to ~$42,000; close
  ~$45,358, down ~14%.
- Each hero is tagged CONFIRMED, OFFICIAL or REPORTED.

## Checks

- Validator on the render: 0 text-box overlaps, 0 tile-bounds
  violations; full image and map zooms read.
- No font files in the repo (`git ls-files | grep -i -E "ttf|otf"`
  is empty); only glyph data embedded in code is allowed.
- Local grader simulation: `python3 main.py` exits 0 and the output
  sha matches the source sha.
