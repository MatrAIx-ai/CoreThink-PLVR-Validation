"""Recompute the scores in the final report from per_task_scores.csv.

Prints, for each benchmark and model, the per-run scores (Table 4 of the
final report) and the three-run means with the difference between the
configuration with PLVR and the base model with reasoning on (Table 1).

Usage: python3 check_scores.py
"""

import csv
from collections import defaultdict

BENCHMARKS = [("tau2_retail", "τ²-Bench Retail"),
              ("tau2_telecom", "τ²-Bench Telecom"),
              ("livemcpbench", "LiveMCPBench")]
MODELS = [("nemotron-3-nano", "Nano"),
          ("nemotron-3-super", "Super"),
          ("nemotron-3.5-lightning", "Lightning")]
SETUPS = [("with-plvr", "With PLVR"),
          ("reasoning-on", "Base, reasoning on"),
          ("reasoning-off", "Base, reasoning off")]

scores = defaultdict(list)
with open("per_task_scores.csv", newline="") as f:
    for row in csv.DictReader(f):
        scores[(row["benchmark"], row["setup"], int(row["run"]))].append(int(row["score"]))


def run_score(benchmark, setup, run):
    values = scores[(benchmark, setup, run)]
    return 100 * sum(values) / len(values)


print("Table 4: per-run scores (%), runs 1, 2 and 3")
for b, b_name in BENCHMARKS:
    print(f"\n{b_name}")
    for m, m_name in MODELS:
        cells = []
        for s, _ in SETUPS:
            runs = [run_score(b, f"{m}-{s}", r) for r in (1, 2, 3)]
            cells.append(", ".join(f"{x:.1f}" for x in runs))
        print(f"  {m_name:10s}" + "".join(f"{c:>22s}" for c in cells))

print("\nTable 1: mean of three runs (%) and difference (with PLVR minus base, reasoning on)")
for b, b_name in BENCHMARKS:
    print(f"\n{b_name}")
    for m, m_name in MODELS:
        means = [sum(run_score(b, f"{m}-{s}", r) for r in (1, 2, 3)) / 3 for s, _ in SETUPS]
        print(f"  {m_name:10s}" + "".join(f"{x:8.1f}" for x in means) + f"{means[0] - means[1]:+9.1f}")
