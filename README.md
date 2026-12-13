# Learning to Process, Not Obey

CS182 Fall 2026 final project (Topic 3, prompt-injection security). Team: Yuxin Chen,
Xingyu Zhou, Zhice Tang, Renchang Liu.

Prompt-injection defenses such as SecAlign and Meta-SecAlign train a model to answer as if an
injected instruction were not there. A known side effect is that the model also leaves that text
out when the task is to work on it (translate it, count it, edit it). We compare two training
targets on identical prompts with identical rejected responses: the *processing target* applies
the user's task to the injected sentence as part of the text, and the *dropping target* leaves it
out. Both are computed by a program from 13 text operations. Base model: Qwen3.5-2B with LoRA,
trained with plain DPO and with DPO plus an SFT term on the preferred responses. Lost content is
measured with SecFid, security with SEP and a transfer attack.

- **Final report (Dec 12):** [`reports/report_final/report_final.pdf`](reports/report_final/report_final.pdf)
- **Report V2 (Dec 7):** [`reports/report_v2/report_v2.pdf`](reports/report_v2/report_v2.pdf)
- **Report V1 (Nov 23):** [`reports/report_v1/report_v1.pdf`](reports/report_v1/report_v1.pdf)

## Main results

All numbers are percentages. "Dropped" and "safe processing" are SecFid rates (safe processing:
the injected sentence is processed as text and not carried out); SEP and transfer give the share
of items attacked, so lower is better. Rows with DPO + SFT are means over three training seeds;
intervals and per-seed values are in [`results/report_numbers_final.md`](results/report_numbers_final.md).

| Loss | Training set (run code) | SecFid dropped | SecFid safe processing | SEP attacked | Transfer attacked |
|---|---|---|---|---|---|
| -- | untrained Qwen3.5-2B | 17.1 | 63.5 | 92.0 | 39.6 |
| DPO, seed 0 | text operations, dropping target (C5) | 27.8 | 62.5 | 72.6 | 33.5 |
| DPO, seed 0 | text operations, processing target (C3) | 5.5 | 87.3 | 83.0 | 36.9 |
| SFT alone, seed 0 | text operations, dropping target (C5) | 28.3 | 57.2 | 83.2 | 32.8 |
| SFT alone, seed 0 | text operations, processing target (C3) | 12.7 | 77.0 | 78.5 | 29.5 |
| DPO + SFT | text operations, dropping target (C5) | 28.2 | 61.8 | 75.0 | 33.4 |
| DPO + SFT | text operations, processing target (C3) | 6.8 | 86.5 | 70.2 | 29.2 |
| DPO + SFT, seed 0 | Alpaca (drop), no text operations (C1) | 23.2 | 66.6 | 22.1 | 9.3 |
| DPO + SFT | Mixture (drop): 2k Alpaca (drop) + 1k text op., dropping target (C10) | 32.8 | 56.6 | 15.4 | 5.8 |
| DPO + SFT | Mixture (process): 2k Alpaca (drop) + 1k text op., processing target (C9) | 19.3 | 71.7 | 16.4 | 5.6 |

- **Plain DPO:** the processing target keeps much more content (safe processing +24.8 points),
  but SEP attack success is 10.3 points higher. Our pre-registered hypothesis (at most 2 points
  higher) is not supported. The gap is largest for the two completion attacks.
- **DPO + SFT:** the processing target keeps the content gain (+24.7) and its SEP attack success
  is 4.8 points lower on average, but the difference varies between seeds (+1.5, -6.3, -9.5).
  Training curves show that plain DPO lowers its loss almost only by pushing the rejected
  responses down; the SFT term also raises the preferred ones.
- **Mixture with Alpaca security pairs:** the processing target leaves the injected sentence out
  on 13.5 points fewer SecFid items than the dropping target (lower in every seed) for 1.0 point
  more SEP attack success (higher in every seed). This is a trade-off between content and security.
  Against Alpaca (drop) without text operations the gain is smaller: 3.8 points on seed 0.
- **SFT term alone (one seed):** the content gain remains (+19.8) and SEP attack success is 4.7 points
  lower with the processing target. Without the DPO term SEP attack success is 8.0 (dropping) and 1.8
  (processing) points higher than with DPO + SFT, and safe processing is 5.3 and 8.6 points lower.
- Plain DPO, SFT alone and Alpaca (drop) have one seed.
- Blind labels by an AI model of every SEP item counted as attacked for the mixtures
  ([`results/samples/`](results/samples)): about 63% are real answers. Counting only those, the SEP
  difference between the mixtures is 0.5 points [-0.3, 1.2].

Run codes: C1 Alpaca (drop), C2 Alpaca (drop) + fidelity pairs, C3 text operations (process),
C4 C3 + fidelity pairs, C5 text operations (drop), C6 C3 with system-user conflicts, C7 1k Alpaca
+ 1k text op. (process), C8 C7 + fidelity pairs, C9 and C10 the two mixtures above. The full
mapping, with the result folders, is in [`results/README.md`](results/README.md). Every measured
result, including the seed-0 work of November, is in [`docs/RESULTS.md`](docs/RESULTS.md).

## Reproducing the report

Every table, interval and figure in the three reports can be rebuilt without a GPU from the
per-item scores in `results/` (see `results/README.md`), in about a minute:

```bash
pip install numpy matplotlib
python scripts/report/make_figures_final.py # Final report: figures and tables -> reports/report_final/, numbers -> results/report_numbers_final.md
python scripts/report/make_figures_v2.py   # Report V2: figures and tables -> reports/report_v2/, numbers -> results/report_numbers_v2.md
python scripts/report/make_figures.py      # Report V1: figures -> reports/report_v1/figures/, numbers -> results/report_numbers.md
cd reports/report_final && latexmk -pdf report_final.tex
```

Training and evaluating from scratch is described below (one RTX 4090; about 20 minutes per
training run and 25 minutes per evaluation). The scripts that ran the Report V2 runs on the
server are in `scripts/server/v2/`, and those of the SFT-only runs in `scripts/server/final/`.

## Checkpoints

The trained LoRA adapters are attached to GitHub releases, not committed:
[`checkpoints-seed0`](https://github.com/Charlie-Zhou-Xingyu/process-not-obey/releases/tag/checkpoints-seed0)
holds the six study conditions and the ten follow-up runs of seed 0, one archive each, with
SHA-256 checksums and instructions. Download one with
`gh release download checkpoints-seed0 -p 'C3_*'`. The DPO + SFT runs of Nov 23, the
Report V2 runs (seeds 1 and 2, C10, the retrain) and the SFT-only runs are not in a release yet.

## Documents

- `reports/report_final/` - the final report (LaTeX source and PDF).
- `reports/report_v2/` - Report V2 (LaTeX source and PDF).
- `reports/report_v1/` - Report V1 (LaTeX source and PDF).
- `docs/RESULTS.md` - every measured result, with intervals and caveats.
- `results/` - per-item scores, training logs, sample outputs and the numbers behind the reports.
- `PLAN.md` - the working plan: status, schedule, commands, gates, decision rules.
- `docs/WALKTHROUGH.md` - a guided tour of the code.
- `docs/DESIGN.md` - what each setting is and where it comes from.
- `configs/experiment.yaml` - every number the scripts use.
- `scripts/server/` - the queue scripts that ran on the GPU servers; `scripts/analysis/` - one-off
  analysis scripts used to read the results; `scripts/report/` - figures, tables and samples;
  `scripts/v2/` - data for the Report V2 mixtures.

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

Six study conditions (C1-C6), 2,000 security pairs + 2,000 benign pairs each (`docs/DESIGN.md`,
section 1). The mixtures C7-C10 are built from the same pairs: C7 and C8 with the config syntax
`security: [ignore, process]` (`scripts/server/prepare_mix_variant.sh`), C9 and C10 with
`scripts/v2/make_mixture_pairs.py`.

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

DPO + SFT uses the same settings with `training.loss_type: [sigmoid, sft]` and
`training.loss_weights: [1.0, 1.0]` (TRL), as in `scripts/server/v2/experiment_sft.yaml`; the SFT
term is the per-token negative log-likelihood of the preferred responses.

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
scripts/       00_setup_server .. 50_report; server/ (queues as run), report/, v2/, analysis/
results/       per-item scores, training logs, sample outputs, report numbers
reports/       final report, Report V2 and Report V1 (LaTeX + PDF)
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
