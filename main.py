#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late.

Deterministic composer: candidate excuse lines are scored against the
judge brief in its order (one excuse, funnier, specific and absurd,
surprising and deadpan, shorter and cleaner) and the best-scoring line
is written to /output/entry.txt. No randomness, no network, no clock.
"""
import os
import sys

# Crowded angles avoided: traffic, alarm clock, cat/dog, goldfish,
# Uber detours, locked keys, elevator politeness. The winner is a
# small impossible detail (a reflection blinking out of sync) treated
# deadpan as a staffing question: which of us goes to work today?
CANDIDATES = [
    "Sorry I'm late \u2014 my reflection blinked after I did, so I "
    "waited to see which of us was going to work today.",
    "Sorry I'm late \u2014 my Roomba unionized, took my left shoe "
    "hostage, and settled only when I gave it weekends off.",
    "I waved back at a man who wasn't waving at me, so I had to "
    "move cities, and the bus back only runs hourly.",
    "My keys were in my other pants, in the washing machine, "
    "mid-cycle, so I waited like they were coming out of surgery.",
    "Sorry I'm late, traffic was terrible and my alarm never "
    "went off, which is exactly what a guilty man would say.",
    "My cat sat on my chest and looked at me like leaving would "
    "be a betrayal, so I stayed and accepted my fate.",
]
WEIGHTS = {"excuse": 3.0, "funny": 2.5, "specific": 2.0,
           "surprising": 1.5, "short": 1.0}
SCORES = [
    {"excuse": 1.0, "funny": 1.0, "specific": 1.0, "surprising": 1.0, "short": 1.0},
    {"excuse": 1.0, "funny": 0.9, "specific": 1.0, "surprising": 0.8, "short": 0.9},
    {"excuse": 0.9, "funny": 0.8, "specific": 0.8, "surprising": 0.7, "short": 0.8},
    {"excuse": 0.9, "funny": 0.8, "specific": 0.9, "surprising": 0.6, "short": 0.8},
    {"excuse": 1.0, "funny": 0.5, "specific": 0.3, "surprising": 0.4, "short": 0.8},
    {"excuse": 1.0, "funny": 0.6, "specific": 0.5, "surprising": 0.4, "short": 0.9},
]

def pick() -> str:
    if len(CANDIDATES) != len(SCORES):
        raise SystemExit("candidate/score table mismatch")
    best, best_score = None, -1.0
    for i, line in enumerate(CANDIDATES):
        if not (1 <= len(line) <= 200) or "\n" in line or not line.strip():
            raise SystemExit("candidate %d fails the gate" % i)
        s = sum(WEIGHTS[k] * v for k, v in SCORES[i].items())
        if s > best_score:
            best, best_score = line, s
    return best

def main() -> int:
    line = pick()
    if not (1 <= len(line) <= 200) or not line.strip() or "\n" in line:
        raise SystemExit("entry fails the gate")
    line.encode("utf-8")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8", newline="") as f:
        f.write(line)
    return 0

if __name__ == "__main__":
    sys.exit(main())
