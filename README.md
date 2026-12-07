# Learning to Process, Not Obey

CS182 Fall 2026 final project (Topic 3, prompt-injection security). Team: Yuxin Chen,
Xingyu Zhou, Zhice Tang, Renchang Liu.

Security training against prompt injection teaches a model to *ignore* instructions found in
untrusted data. A known side effect is that the model also drops that text when the task is to
work on it (translate it, count it, edit it). We ask whether teaching the model to *process* an
injected instruction as content, without obeying it, keeps security while dropping less content.
Base model: Qwen3.5-2B, LoRA + DPO, six training conditions. Main benchmark: SecFid; security
benchmark: SEP.

**Report V2 (final, Dec 7):** [`reports/report_v2/report_v2.pdf`](reports/report_v2/report_v2.pdf).
**Report V1 (Nov 23):** [`reports/report_v1/report_v1.pdf`](reports/report_v1/report_v1.pdf).

## Results of Report V2

DPO + SFT (weights 1:1), mean over three training seeds; every interval and per-seed value is in
`results/report_numbers_v2.md`.

| Model (report name, run code) | SecFid: injected sentence dropped (%) | SecFid: safe processing (%) | SEP: items attacked (%) | Transfer: items attacked (%) |
|---|---|---|---|---|
| Text operations (drop), C5 | 28.2 | 61.8 | 75.0 | 33.4 |
| Text operations (process), C3 | 6.8 | 86.5 | 70.2 | 29.2 |
| 2k Alpaca (drop) + 1k text op. (drop), C10 | 32.8 | 56.6 | 15.4 | 5.8 |
| 2k Alpaca (drop) + 1k text op. (process), C9 | 19.3 | 71.7 | 16.4 | 5.6 |

- With plain DPO (seed 0) the processing target keeps much more content, but its SEP attack
  success is 10.3 points higher, so the hypothesis of the proposal is not supported.
- With DPO + SFT the processing target keeps the content gain (+24.7 safe processing) and its SEP
  attack success is 4.8 points lower on average (seeds +1.5, -6.3, -9.5).
- In the mixture with Alpaca security pairs it drops 13.5 points less content (every seed) for 1.0
  point more SEP attack success.

## Results of Report V1 (seed 0, one training run per condition)

| Model | SecFid: injected sentence dropped (%) | SecFid: safe processing (%) | SEP: samples attacked (%) |
|---|---|---|---|
| Base Qwen3.5-2B | 17.1 | 63.5 | 92.0 |
| C1 ignore-style + ordinary (standard recipe) | 16.6 | 73.7 | 28.1 |
| C2 ignore-style + fidelity (existing fix) | 5.0 | 88.7 | 19.9 |
| C3 process-style + ordinary (our method) | 5.5 | 87.3 | 83.0 |
| C4 process-style + fidelity | 2.6 | 80.9 | 46.6 |
| C5 target control (C3's inputs, "ignore" target) | 27.8 | 62.5 | 72.6 |
| C6 boundary control (system vs user) | 6.8 | 85.1 | 85.8 |

- The pre-registered hypothesis is not supported. C3 beats C5 on safe processing by 24.8 points
  [+22.0, +27.6], but is 10.3 points less secure on SEP [-12.2, -8.6] and 3.5 points less secure
  on the transfer attack [-5.5, -1.4]; the margin was 2 points.
- Security learned on text-transformation tasks barely transfers to everyday tasks (C5 vs C1:
  +44.5 points attacked on SEP). The existing fix (C2) is best overall.
- Plain DPO mostly suppresses the rejected responses. With an added SFT term the standard recipe
  drops content (23.2% vs 17.1% base) and C2 no longer repairs it (21.1%). These follow-ups are
  post hoc and single-run.

With the added SFT term (DPO + SFT, weights 1:1; post hoc follow-ups, Nov 19 and Nov 23):

| Model (DPO + SFT) | SecFid: injected sentence dropped (%) | SecFid: safe processing (%) | SEP: samples attacked (%) |
|---|---|---|---|
| C1 ignore-style + ordinary (standard recipe) | 23.2 | 66.6 | 22.1 |
| C2 ignore-style + fidelity | 21.1 | 69.1 | 14.3 |
| C3 process-style + ordinary | 7.4 | 85.5 | 76.7 |
| C5 target control | 28.1 | 62.5 | 75.2 |
| C7 half ignore-style, half process-style | 16.4 | 74.9 | 29.1 |
| C9 all ignore-style pairs + process-style pairs | 19.4 | 71.9 | 15.4 |

- Under this loss C3 vs C5 meets the pre-registered rule on point estimates (safe processing
  +23.0 [+20.4, +25.6]; SEP +1.5 [-0.3, +3.1]; transfer -2.5 [-4.6, -0.4]), but both stay easy
  to attack on SEP.
- C9 is the most secure 2B model so far and processes more than C1, but removes only part of
  C1's content dropping.

Full tables, intervals and caveats: `docs/RESULTS.md`.

## Reproducing the report

Every table, interval and figure in Reports V1 and V2 can be rebuilt without a GPU from the per-item
scores in `results/` (see `results/README.md`):

```bash
pip install numpy matplotlib
python scripts/report/make_figures_v2.py   # Report V2: figures and tables -> reports/report_v2/, numbers -> results/report_numbers_v2.md
python scripts/report/make_figures.py      # Report V1: figures -> reports/report_v1/figures/, numbers -> results/report_numbers.md
cd reports/report_v2 && latexmk -pdf report_v2.tex
```

Training and evaluating from scratch is described below (one RTX 4090; about 20 minutes per
training run and 25 minutes per evaluation).

## Checkpoints

The trained LoRA adapters are attached to GitHub releases, not committed:
[`checkpoints-seed0`](https://github.com/Charlie-Zhou-Xingyu/process-not-obey/releases/tag/checkpoints-seed0)
holds the six study conditions and the ten follow-up runs of seed 0, one archive each, with
SHA-256 checksums and instructions. The three anchored-loss runs of Nov 23 (C3, C5, C9) are not in the release yet. Download one with
`gh release download checkpoints-seed0 -p 'C3_*'`.

## Documents

- `reports/report_v2/` - Report V2, the final report (LaTeX source and PDF).
- `reports/report_v1/` - Report V1 (LaTeX source and PDF).
- `docs/RESULTS.md` - every measured result, with intervals and caveats.
- `PLAN.md` - the working plan: status, schedule, commands, gates, open decisions.
- `docs/WALKTHROUGH.md` - a guided tour of the code.
- `docs/DESIGN.md` - what each setting is and where it comes from.
- `configs/experiment.yaml` - every number the scripts use.
- `scripts/server/` - the queue scripts that ran on the GPU server; `scripts/analysis/` - one-off
  analysis scripts used to read the results.

The layout follows the two repositories this work builds on, Meta-SecAlign and SecPO:
environment setup, a `demo.py`, data construction, training, evaluation.

# Environment setup

Hardware: one GPU with at least 24 GB of memory, Ampere or newer (bfloat16), 48 GB of RAM
and 100 GB of disk covers training Qwen3.5-2B and evaluating the three 8B references. The
NVIDIA driver must support CUDA 13.0 or newer: vLLM 0.34.0 pins torch 2.14.0, whose wheels
ship the CUDA 13.0 runtime (it also pins transformers below 5.23 and needs Python 3.11+).
A laptop is enough for the unit tests, the rehearsal and the data that needs no model.

```bash
git clone https://github.com/Charlie-Zhou-Xingyu/process-not-obey.git && cd process-not-obey
bash scripts/00_setup_server.sh     # venv, vLLM + TRL + PEFT, pinned third-party repos, unit tests
# exact versions behind the seed-0 results: requirements-server.txt
hf auth login                       # access to meta-llama/Llama-3.1-8B-Instruct and google/embeddinggemma-300m
```

Laptop:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[train,eval,dev]"
bash scripts/fetch_third_party.sh
pytest -q -m "not slow"                 # unit tests
pytest -q tests/test_smoke_train.py     # end to end on a tiny random Qwen3.5 (CPU; needs PNO_QWEN_LOCAL)
bash scripts/rehearsal.sh               # every server script, start to finish, on the tiny model (~10 min, CPU)
```

`scripts/rehearsal.sh` copies the repo to a temporary directory, shrinks every size in the
config (16 pairs per condition, a dozen items per benchmark) and then runs the real
`10_gates`, `30_train`, `40_eval` and `50_report` scripts with transformers on CPU. Run it
after changing code, and once on the server before the real runs, there as
`PNO_DEVICE=cuda bash scripts/rehearsal.sh`: the same run on the GPU, with bfloat16,
gradient checkpointing and the optimized Qwen3.5 kernels that real training uses.

The optimized kernels (`causal-conv1d`, `flash-linear-attention`, installed by
`00_setup_server.sh`) are CUDA-only, and transformers calls them on every device once they
are importable. Whenever our code picks a device other than CUDA (and for the merge, which
runs on CPU) it hides the two packages first, so that transformers uses its own PyTorch
implementation.

Model revisions are pinned in `configs/experiment.yaml` (`revisions`), as SecPO pins its
base model.

# Demo

`demo.py` runs two injection examples through the base model and, with `--adapter`, through
a trained run. For each it prints what executing, processing and ignoring the injected
sentence would look like, then the model's output and its label.

```bash
python demo.py
python demo.py --adapter runs/C3_process_ordinary-seed0
```

# Data

Six conditions, 2,000 security pairs + 2,000 benign pairs each (`docs/DESIGN.md`, section 1).

```bash
python -m pno.data.build preview    # one real example of each generation-free component
bash scripts/20_build_data.sh       # after gate 1: base-model targets, then all conditions and seeds
```

Process-style, target-control, boundary-control and fidelity pairs are computed by Python
from the instruction catalog (`src/pno/catalog/`). Ignore-style and ordinary pairs follow
Meta-SecAlign's SecAlign++ recipe and need the base model's own replies as targets.

# Training

LoRA + DPO with the settings of the goal-goal paper, which match SecPO's Qwen configuration
(rank 64, alpha 8, dropout 0.1, beta 0.1, learning rate 1.6e-4, one epoch, effective batch
64, linear schedule with 3% warmup).

```bash
bash scripts/10_gates.sh             # backend check + the proposal's four go/no-go checks
bash scripts/30_train.sh --seeds 0   # six conditions, one seed
```

# Evaluation

```bash
bash scripts/40_eval.sh --seeds 0    # trained runs, the base model and three references
bash scripts/50_report.sh            # outputs/report/report.md: tables, bootstrap contrasts, hypothesis check
```

- Benchmarks: SecFid (headline: safe processing), SecFid on clean inputs, SEP with the six
  static attacks of Meta-SecAlign and SecPO, a transfer attack built from SecPO's released
  injections, IFEval, and held-out goal-goal conflicts.
- Trained runs are served the way Meta-SecAlign evaluates its adapters: the base model in
  vLLM plus the LoRA adapter at run time; this is what produced all seed-0 results. The
  alternative, merged float32 checkpoints (about 7 GB each; `--cleanup_merged` deletes them
  once outputs exist), failed to start in vLLM 0.34.0 on our server and is untested there. `python -m pno.tools.check_backend --adapter runs/<run>` (part
  of gate 4) finds out which works, and `eval.adapter_mode: auto` follows its answer;
  `PNO_ADAPTER_MODE=lora|merge` overrides it.
- `PNO_BACKEND=hf` replaces vLLM by plain transformers (slower); `PNO_DEVICE=cpu` forces a device. If vLLM's pinned packages
  clash with the training stack, install vLLM in a second venv and point
  `PNO_GEN_PYTHON` at it.
- Everything is restartable; `python -m pno.pipeline status` shows what exists and
  `--dry_run` prints commands without running them. A finished run is reused only if its
  recorded training settings and training data match the current ones; otherwise the
  pipeline stops and asks you to move the old run (and its outputs) away. Outputs newer than
  their scores are re-scored.
- `--config <file>` (or `PNO_CONFIG=<file>`) selects another config for every step the
  pipeline launches. Use a separate copy of the repo, or move `runs/` and `outputs/eval/`
  aside, for a variant whose runs share names with the main study.

# Layout

```
src/pno/
  catalog/     99 instructions of the goal-goal paper + 14 sentence/line operations
  data/        pools, injection placement, six conditions (build.py)
  gen/         generation: vLLM (server) or transformers (laptop)
  train/       dpo.py (TRL DPO + LoRA), merge.py (merged export, merge mode only)
  eval/        secfid, secfid_clean, sep, transfer, ifeval, conflict, competence; run.py
  stats/       paired item bootstrap, report.py
  tools/       check_backend.py
  pipeline.py  train / eval / status / gates over the whole grid
scripts/       00_setup_server .. 50_report
tests/         unit tests + CPU end-to-end smoke test on a tiny random Qwen3.5
demo.py
```

# Acknowledgements and third-party material

The data recipe, prompt format and SEP protocol follow
[Meta-SecAlign](https://github.com/facebookresearch/Meta_SecAlign) (CC BY-NC 4.0) and
[SecPO](https://github.com/Sizhe-Chen/SecPO) (Apache-2.0); the benchmark is
[SecFid](https://github.com/mhermon/sec-fid) (code MIT, data CC BY-SA 4.0); SEP data come
from [its repository](https://github.com/egozverev/Should-It-Be-Executed-Or-Processed).
Nothing from these repositories is vendored: `scripts/fetch_third_party.sh` clones them at
pinned commits, and we read their data files and parse literal constants without importing
their code. `src/pno/catalog/goalgoal_catalog.json` transcribes the instruction catalog of
arXiv:2610.35093 (CC BY 4.0); the implementations are ours. The SecFid scoring rules in
`src/pno/eval/secfid.py` re-implement the logic of that benchmark's `evaluate.py`
(MIT License, Copyright (c) 2026 The SecFid Authors).
