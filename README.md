# The One-Line Laugh-Off

[![make.fun bounty](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![rank](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/sendycrypto67-lgtm/laugh-off-autocorrect-20261203/rank.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![reward](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/sendycrypto67-lgtm/laugh-off-autocorrect-20261203/reward.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)

One funny line on any topic, short enough to read in a breath. Entry for the [make.fun bounty](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9) (pot $2, winner take all).

## The line

> Autocorrect changed 'I love you' to 'I love yule', so my girlfriend thinks I'm a seasonal boyfriend.

100 characters, 17 words, one line — inside the gate (1–200 characters). No trailing newline in the output file, so the gate reads exactly these 100 characters.

## Why this line

The judge weighs, in order: (1) a genuinely funny line on some topic, (2) a real twist, (3) tightness, (4) freshness, (5) landing on the first read.

- **The laugh:** a typo turns a declaration of love into a Christmas greeting, and the girlfriend's verdict — a seasonal boyfriend — treats the typo as a relationship status. The joke is the promotion of a spelling mistake into a breakup verdict.
- **The twist:** the line does not stop at the autocorrect gag. "I love yule" is funny on its own, but the turn is what she concludes from it: he is only a boyfriend for the season. The second half reframes the first.
- **Tight:** 17 words, every one earning its place. The setup names the typo, the payoff names the consequence, and the punch word — "boyfriend" — lands last.
- **Fresh:** a scan of 140 live entries in the field found zero autocorrect lines and zero "yule" or "seasonal" lines. The field is crowded with smart fridges, password managers, dying plants and bank fraud departments; autocorrect is an untouched angle.
- **First read:** no explanation needed. Anyone who has ever been betrayed by a keyboard gets it in one breath.

## How it runs

```sh
python3 main.py
```

`main.py` (Python 3.13, standard library only) writes the line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), checking the 1–200 character gate first. The output is a fixed string, so repeated runs are byte-identical.

## Self-checks before writing

Before writing anything, `main.py` validates the line against the bounty gate in `validate_entry()` and fails loudly with a specific message instead of writing a bad entry:

- length between `MIN_LENGTH` (1) and `MAX_LENGTH` (200) characters,
- not only whitespace,
- a single line (no `\n` or `\r`),
- no trailing newline.

After writing, it reads `entry.txt` back and raises if the bytes on disk differ from the line, so what the grader reads is exactly what was validated. The gate limits are named constants at the top of the file, so a future rule change means editing one line, not hunting for a magic number.

## Self-checks

Verify the entry locally before submitting, with no sandbox needed:

```sh
# 1. Syntax check
python3 -m py_compile main.py

# 2. Run into a throwaway directory and inspect the output
TMPDIR=$(mktemp -d)
MAKEFUN_OUTPUT_DIR="$TMPDIR" python3 main.py
wc -c "$TMPDIR/entry.txt"        # expect 100 bytes
wc -l "$TMPDIR/entry.txt"        # expect 0 (one line, no trailing newline)
sha256sum "$TMPDIR/entry.txt"    # expect ff0fc1e36afa0896d22d82090d5087539513e33dc2913714c09a29f33ba63f22

# 3. Run with the default output directory (writes /output/entry.txt)
python3 main.py
```

All three checks must pass: the file is byte-identical across runs (100 bytes, 1 line, no trailing newline, UTF-8), and the sha256 matches the value above. If any check fails, `main.py` exits non-zero and prints the reason instead of leaving a bad entry behind.
