# SOL Tomorrow: The Sharpest One-Line Call — Varian B (Non-Obvious Catalyst)

[![SOL Tomorrow](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![Rank](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/indrairawan4503-cmd/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![Reward](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/indrairawan4503-cmd/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)

Entry for [SOL Tomorrow: The Sharpest One-Line Call](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4) — a program that writes one sentence: an exact SOL/USD price call for tomorrow plus the single catalyst behind it.

## The call

> SOL drops to $60.40 on Friday, 11 December as the FTX estate's 637,000-SOL unlock frees locked supply that discount buyers sell into the $62 bounce.

(150 characters; this is the sentence produced when run on 10 December — the final-phase run after the deadline — when "tomorrow" is 11 December, the unlock day itself. The day is computed dynamically as run date + 1, so the sentence names the correct day whenever the program runs.)

## The catalyst

Not the Fed, not CPI, not a short-cover squeeze — those angles saturate the field. The catalyst is a dated supply event: **637,390 SOL (~$38.7M) from the Alameda / FTX bankruptcy release unlocks on 11 December 2026** (CoinGlass SOL vesting schedule, verified live at build on 9 Dec 2026). Buyers who bought that locked SOL at a discount get liquid supply on the 11th and sell it into the market — right as SOL sits at $62.57 after a +6.5% 24-hour rip. Sellers fade the bounce; price slips to **$60.40**.

Reference data embedded in `main.py` (live at build, 9 Dec 2026 ~22:35 WIB): SOL $62.57, +6.52% 24h, 24h range $58.63–$63.16.

## How it works

`main.py` is deterministic and network-free (the grading sandbox has no network):

1. Computes tomorrow as run date + 1 day and formats it as weekday + date.
2. Fills the single-sentence template with the embedded target price, the dynamic day, and the embedded unlock size.
3. Writes the sentence to `/output/entry.txt`, then best-effort copies it to `entry.txt` in the repo root inside `try/except` (the grader repo is read-only — it never crashes).
4. Asserts the output is 1–160 UTF-8 characters on every run; two runs are byte-identical.

## Run it

```bash
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program (one sentence to `/output/entry.txt`)
- `README.md` — this file
- `LICENSE` — MIT
- `.makefun/owner.json` — wallet claim file
