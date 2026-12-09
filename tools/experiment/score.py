#!/usr/bin/env python3
"""score — experiment 1 scoring over a runs manifest.

The manifest is a JSONL file, one line per completed run:
  {"arm": "control-a"|"control-b"|"boldog", "profile": 1..5, "rep": 1,
   "cost_api_usd": 0.0, "cost_conductor_est_usd": 0.0, "wall_s": 0,
   "tests_passed": 0, "tests_total": 0, "judge_score": 0.0,
   "interventions": 0, "notes": "..."}

Commands:
  score.py add --arm ... --profile N ...   append one run
  score.py table [--manifest PATH]          markdown summary by profile x arm,
                                            with the pre-registered checks that
                                            can be computed (plan §6)

Default manifest: $BOLDOG_HOME/experiment/runs.jsonl
(~/.local/share/boldog/experiment/runs.jsonl). Stdlib only.
"""

import argparse
import json
import os
import statistics
import sys
from pathlib import Path

DATA_DIR = Path(os.environ.get("BOLDOG_HOME", Path.home() / ".local" / "share" / "boldog"))
DEFAULT_MANIFEST = DATA_DIR / "experiment" / "runs.jsonl"
PROFILE4_BAR = 0.166  # control-A average from the budi-orc A/B runs; the standing bar


def load(path: Path) -> list:
    if not path.exists():
        return []
    return [json.loads(l) for l in path.read_text().splitlines() if l.strip()]


def cmd_add(args) -> int:
    row = {
        "arm": args.arm, "profile": args.profile, "rep": args.rep,
        "cost_api_usd": args.cost_api, "cost_conductor_est_usd": args.cost_conductor,
        "wall_s": args.wall, "tests_passed": args.tests_passed, "tests_total": args.tests_total,
        "judge_score": args.judge, "interventions": args.interventions, "notes": args.notes,
    }
    args.manifest.parent.mkdir(parents=True, exist_ok=True)
    with args.manifest.open("a") as f:
        f.write(json.dumps(row) + "\n")
    print(f"recorded: profile {args.profile} {args.arm} rep {args.rep}")
    return 0


def mean(xs):
    return statistics.mean(xs) if xs else float("nan")


def cmd_table(args) -> int:
    rows = load(args.manifest)
    if not rows:
        print("no runs recorded yet")
        return 0
    arms = ["control-a", "control-b", "boldog"]
    profiles = sorted({r["profile"] for r in rows})
    print("| profile | arm | n | api $ | all-in $ | wall s | tests | judge | interventions |")
    print("|---|---|---|---|---|---|---|---|---|")
    summary = {}
    for p in profiles:
        for arm in arms:
            rs = [r for r in rows if r["profile"] == p and r["arm"] == arm]
            if not rs:
                continue
            api = mean([r["cost_api_usd"] for r in rs])
            allin = mean([r["cost_api_usd"] + (r.get("cost_conductor_est_usd") or 0) for r in rs])
            wall = mean([r["wall_s"] for r in rs])
            tp = sum(r["tests_passed"] for r in rs)
            tt = sum(r["tests_total"] for r in rs)
            judge = mean([r["judge_score"] for r in rs if r.get("judge_score") is not None])
            inter = mean([r["interventions"] for r in rs])
            summary[(p, arm)] = {"api": api, "allin": allin, "tests": (tp, tt), "judge": judge}
            print(f"| {p} | {arm} | {len(rs)} | {api:.4f} | {allin:.4f} | {wall:.0f} | {tp}/{tt} | {judge:.2f} | {inter:.1f} |")
    print()
    print("Pre-registered checks computable so far (plan §6):")
    b4 = summary.get((4, "boldog"))
    if b4:
        verdict = "BEATS" if b4["allin"] < PROFILE4_BAR else "does not beat"
        print(f"- profile 4: boldog all-in ${b4['allin']:.4f} {verdict} the ${PROFILE4_BAR} bar")
    for p in profiles:
        b = summary.get((p, "boldog"))
        cb = summary.get((p, "control-b"))
        if b and cb:
            verdict = "≤" if b["allin"] <= cb["allin"] else ">"
            print(f"- profile {p}: boldog all-in ${b['allin']:.4f} {verdict} control-b ${cb['allin']:.4f}")
    print("- quality and profile-5 checks are applied in the verdict memo (docs/experiment-1.md), not here.")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(prog="score", description="Experiment 1 scoring.")
    ap.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add")
    a.add_argument("--arm", required=True, choices=["control-a", "control-b", "boldog"])
    a.add_argument("--profile", required=True, type=int)
    a.add_argument("--rep", required=True, type=int)
    a.add_argument("--cost-api", required=True, type=float)
    a.add_argument("--cost-conductor", type=float, default=0.0)
    a.add_argument("--wall", required=True, type=float)
    a.add_argument("--tests-passed", required=True, type=int)
    a.add_argument("--tests-total", required=True, type=int)
    a.add_argument("--judge", type=float)
    a.add_argument("--interventions", type=int, default=0)
    a.add_argument("--notes", default="")
    a.set_defaults(fn=cmd_add)
    t = sub.add_parser("table")
    t.set_defaults(fn=cmd_table)
    args = ap.parse_args()
    args.manifest = Path(args.manifest)
    return args.fn(args)


if __name__ == "__main__":
    raise SystemExit(main())
