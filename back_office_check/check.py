"""AI Back Office Check: 3 answers in, the first 3 AI agents and a 7-day plan out.

Usage:
    python -m back_office_check.check dental reviews,booking "5 to 10"
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

DATA = json.loads((Path(__file__).parent / "agents.json").read_text())
JOB_ORDER = list(DATA["jobs"])


def top_three(business: str, picked: list[str]) -> list[str]:
    chosen = [j for j in JOB_ORDER if j in picked][:3]
    for j in DATA["business_types"][business]["defaults"]:
        if len(chosen) == 3:
            break
        if j not in chosen:
            chosen.append(j)
    return chosen


def report(business: str, picked: list[str], hours_bucket: str) -> dict:
    jobs = top_three(business, picked)
    agents = [{"job": j, **DATA["jobs"][j]} for j in jobs]
    low = sum(a["hours"][0] for a in agents)
    high = sum(a["hours"][1] for a in agents)
    note = "Your admin is light. Start with one agent." if hours_bucket == "Under 5" else None
    return {
        "business": DATA["business_types"][business]["label"],
        "agents": agents,
        "hours_back_estimate": [low, high],
        "note": note,
        "plan": DATA["plan"],
    }


def main(argv: list[str]) -> None:
    if len(argv) < 3:
        sys.exit(__doc__)
    business, picked, bucket = argv[0], [p for p in argv[1].split(",") if p], argv[2]
    r = report(business, picked, bucket)
    print(f"Your first 3 agents ({r['business']}):")
    for a in r["agents"]:
        print(f"- {a['agent']}: {a['does']} (about {a['hours'][0]} to {a['hours'][1]} h/week, estimate)")
    lo, hi = r["hours_back_estimate"]
    print(f"Together, an estimated {lo} to {hi} hours back each week.")
    if r["note"]:
        print(r["note"])
    print("Your 7-day plan:")
    for i, step in enumerate(r["plan"], 1):
        print(f"{i}. {step}")


if __name__ == "__main__":
    main(sys.argv[1:])
