# Independent Validation of CoreThink's PLVR: per-task scores

This repository holds the per-task scores and run settings behind MatrAIx's evaluation of three Nemotron models with CoreThink's PLVR, called through CoreThink's hosted endpoints, and of the same base models with reasoning on and off, on τ²-Bench (Retail and Telecom) and LiveMCPBench.

- Final report: https://matraix.ai/research/reports/corethink-plvr-final-report.pdf
- Blog post: https://matraix.ai/research/corethink-plvr-evaluation.html

## Files

| File | Contents |
|---|---|
| `per_task_scores.csv` | One row per run, benchmark, setup and task: 8,721 rows (3 runs × 9 setups × 323 tasks) |
| `run_settings.json` | Endpoint version, base models, benchmark versions, agent, user simulator, judge, and the seed of each τ²-Bench run |
| `check_scores.py` | Recomputes per-run scores, three-run means and differences from `per_task_scores.csv` |

Columns of `per_task_scores.csv`:

- `run`: 1, 2 or 3.
- `benchmark`: `tau2_retail`, `tau2_telecom` or `livemcpbench`.
- `setup`: one of the nine setups below.
- `task_id`: the benchmark's task identifier.
- `score`: τ²-Bench reward (0 or 1); for LiveMCPBench, 1 if at least three of the five judge votes are positive, otherwise 0.
- `judge_votes_positive`: LiveMCPBench only, the number of positive judge votes (0 to 5).

## Setups

| Setup | Model | Configuration |
|---|---|---|
| `nemotron-3-nano-with-plvr` | Nemotron 3 Nano | With PLVR (CoreThink's hosted endpoint) |
| `nemotron-3-nano-reasoning-on` | Nemotron 3 Nano | Base, reasoning on |
| `nemotron-3-nano-reasoning-off` | Nemotron 3 Nano | Base, reasoning off |
| `nemotron-3-super-with-plvr` | Nemotron 3 Super | With PLVR (CoreThink's hosted endpoint) |
| `nemotron-3-super-reasoning-on` | Nemotron 3 Super | Base, reasoning on |
| `nemotron-3-super-reasoning-off` | Nemotron 3 Super | Base, reasoning off |
| `nemotron-3.5-lightning-with-plvr` | Nemotron 3.5 Lightning | With PLVR (CoreThink's hosted endpoint) |
| `nemotron-3.5-lightning-reasoning-on` | Nemotron 3.5 Lightning | Base, reasoning on |
| `nemotron-3.5-lightning-reasoning-off` | Nemotron 3.5 Lightning | Base, reasoning off |

## Correspondence with the final report

- **Table 4** (per-run scores): the score of a run is the mean of `score` over the tasks of that run, benchmark and setup (114 for each τ²-Bench domain, 95 for LiveMCPBench), in percent.
- **Table 1** shows the mean of three runs for each setup. The difference is the mean with PLVR minus the mean for the base model with reasoning on. We estimated 95% confidence intervals using 10,000 bootstrap resamples of tasks, pairing the two setups by task for differences. The intervals may vary slightly across independent computations.
- **Table 2** (settings): see `run_settings.json`.

To check the numbers:

```
python3 check_scores.py
```

The script reproduces the per-run scores, three-run means and differences reported in Tables 1 and 4 of the final report. It does not compute confidence intervals.

Full conversation traces and endpoint addresses are not included.
