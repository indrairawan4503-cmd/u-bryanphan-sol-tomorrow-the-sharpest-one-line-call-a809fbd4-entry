#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call — Varian B (non-obvious catalyst).

One concept, iterated v1 -> v8 in-session:
  v1  "SOL drops to $60.40 on Thursday, 11 December as 637,000 FTX-estate SOL
       unlocks and holders sell into the bounce."
  v2  Named the sellers: holders -> discount buyers (bought locked SOL cheap).
  v3  "unlock frees locked supply" — the unlock is the mechanism, not the news.
  v4  Anchored the bounce: "into the $62 bounce" (ref price $62.57).
  v5  "drops" kept over "sinks": drops reads as a call, sinks as colour.
  v6  Possessive "the FTX estate's 637,000-SOL unlock" — one owner, one event.
  v7  Relative clause "that discount buyers sell" — who sells + why, in-line.
  v8  Final (150 chars with the 11 Dec date): as below. Length bound:
      the day string is at most 23 chars ("Wednesday, 23 September"),
      so the sentence is at most 152 chars in every run — always inside
      the 1–160 gate, and the assert in main() enforces it every run.

  Alignment note: the unlock lands 11 Dec. Run in the final phase on
  10 Dec, "tomorrow" IS 11 Dec — the unlock day itself. Run a day later,
  the unlocked supply is still the freshest dated supply event and the
  sentence still reads true ("frees locked supply ... sell into the
  $62 bounce"), because the selling, not the unlock instant, is the
  mechanism.

Catalyst (verified live at build, 9 Dec 2026 ~22:35 WIB):
  CoinGlass SOL vesting schedule: next unlock 2026-12-11, 637,390 SOL
  (~$38.70M), category "Alameda & FTX Bankruptcy Release". The FTX estate's
  locked SOL becomes liquid on 11 Dec; buyers who bought that locked SOL at
  a discount sell into the market. Supply hits exactly as SOL sits at $62.57
  after a +6.5% 24h rip — sellers fade the bounce, price slips to $60.40.

  NOT Fed / CPI / short-cover: those angles saturate the 158-entry field.

Technical rules (refpack):
  - Sandbox has NO network: everything is embedded below; no fetch, no RNG.
  - "Tomorrow" is computed dynamically: run date + 1 day, weekday + date.
    The program is re-run in the final phase after the deadline, so the day
    named is always the day after the run, never a hardcoded 10 December.
  - Writes to /output/entry.txt first, then best-effort copy to the repo
    root entry.txt inside try/except (grader repo is read-only — never crash).
  - One sentence, 1-160 chars, one direction, one exact level, no hedging.
"""

import datetime
import os
import shutil

# --- Embedded reference data (live at build, 9 Dec 2026 ~22:35 WIB) ---
REF_PRICE = 62.57          # SOL/USD, CoinGecko, +6.52% 24h
REF_RANGE_LOW = 58.63      # 24h range low
REF_RANGE_HIGH = 63.16     # 24h range high
TARGET_PRICE = "$60.40"    # fade target: below ref, above the 8 Dec $59.79 low
UNLOCK_SOL = "637,000"     # FTX/Alameda bankruptcy-release unlock, 11 Dec 2026
UNLOCK_VALUE = "$38.7M"    # ~637,390 SOL at build-time price

SENTENCE = (
    "SOL drops to {target} on {day} as the FTX estate's {unlock}-SOL unlock "
    "frees locked supply that discount buyers sell into the $62 bounce."
)


def build_sentence() -> str:
    """One sentence: exact price + dynamic tomorrow + single catalyst."""
    tomorrow = datetime.date.today() + datetime.timedelta(days=1)
    day = tomorrow.strftime("%A, %d %B")  # e.g. "Thursday, 11 December"
    return SENTENCE.format(target=TARGET_PRICE, day=day, unlock=UNLOCK_SOL)


def main() -> None:
    sentence = build_sentence()
    assert 1 <= len(sentence.encode("utf-8")) <= 160, len(sentence)
    assert sentence.strip() == sentence

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(sentence + "\n")

    # Best-effort repo-root copy; grader repo is read-only, never crash.
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        shutil.copy("/output/entry.txt", os.path.join(here, "entry.txt"))
    except Exception:
        pass

    print(sentence)
    print(f"chars: {len(sentence)}")


if __name__ == "__main__":
    main()
