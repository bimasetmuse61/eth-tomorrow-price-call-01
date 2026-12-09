"""ETH Tomorrow: Sharpest Price Call Wins.

Writes a single sharp ETH price call for the next trading day
(Dec 10, 2026) to /output/entry.txt.

The call is fully deterministic: no network, no randomness, no
environment input. It states one direction (down), one specific
checkable catalyst (the Fed's 25bp hike to 4.25% at the Dec 9 FOMC,
with Chair Warsh's hawkish dot plot), and one exact invalidation
price ($1,504, the Dec 9 resistance level).

Context baked in at build time (Dec 9, 2026, ~02:00 UTC):
- ETH trades near $1,434, down ~71% from its Aug 2025 high of $4,946.
- The Dec 8-9 FOMC ends Dec 9 at 19:00 UTC; markets price a 25bp
  hike to 4.00-4.25% under Chair Warsh to curb persistent inflation.
- Dec 9 resistance sits at $1,504.38, pivot $1,466.31, support $1,381.29.
- The call is therefore bearish into the hike, with invalidation set
  just above the nearest resistance so the level genuinely proves the
  call wrong if ETH closes above it.
"""

import os

ENTRY = (
    "ETH drops to $1,380 on Dec 10 after the Fed hikes 25bp to 4.25% "
    "at the Dec 9 FOMC and Warsh's hawkish dots crush risk appetite; "
    "the call is dead if ETH closes above $1,504."
)

MAX_CHARS = 240


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, (
        f"entry must be 1-{MAX_CHARS} chars, got {len(ENTRY)}"
    )
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
