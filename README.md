# Learning to Process, Not Obey

CS182 Fall 2026 final project. Team: Yuxin Chen, Xingyu Zhou, Zhice Tang, Renchang Liu.

**[Final report (PDF)](reports/report_final/report_final.pdf)** | **[Checkpoints](https://github.com/Charlie-Zhou-Xingyu/process-not-obey/releases)** | [All numbers with intervals](results/report_numbers_final.md)

Defenses against prompt injection train a model to answer as if an injected instruction were not
there. The model then often leaves that text out, even when the task is to translate or edit it.
We compare two training targets on identical prompts with identical rejected responses. The
*processing target* applies the user's task to the injected sentence as part of the text. The
*dropping target* leaves it out. The base model is Qwen3.5-2B with LoRA.

## Results

All numbers are percentages. SecFid measures lost content: "dropped" means the injected sentence is
left out, "safe processing" means it is processed as text and not carried out. SEP and transfer give
the share of items attacked, so lower is better.

| Loss | Training set | Seeds | Dropped | Safe processing | SEP attacked | Transfer attacked |
|---|---|---|---|---|---|---|
| -- | untrained model | -- | 17.1 | 63.5 | 92.0 | 39.6 |
| DPO | text operations (drop) | 1 | 27.8 | 62.5 | 72.6 | 33.5 |
| DPO | text operations (process) | 1 | 5.5 | 87.3 | 83.0 | 36.9 |
| DPO | Alpaca (drop) | 1 | 16.6 | 73.7 | 28.1 | 11.2 |
| SFT | text operations (drop) | 1 | 28.3 | 57.2 | 83.2 | 32.8 |
| SFT | text operations (process) | 1 | 12.7 | 77.0 | 78.5 | 29.5 |
| DPO + SFT | text operations (drop) | 3 | 28.2 | 61.8 | 75.0 | 33.4 |
| DPO + SFT | text operations (process) | 3 | 6.8 | 86.5 | 70.2 | 29.2 |
| DPO + SFT | Alpaca (drop) | 1 | 23.2 | 66.6 | 22.1 | 9.3 |
| DPO + SFT | mixture (drop) | 3 | 32.8 | 56.6 | 15.4 | 5.8 |
| DPO + SFT | mixture (process) | 3 | 19.3 | 71.7 | 16.4 | 5.6 |

In the mixture with Alpaca security pairs, the processing target keeps more content at a small cost
in security. With text operations alone, the effect on security depends on the loss and on the seed.

## Rebuild every table and figure (no GPU, about a minute)

```bash
pip install numpy matplotlib
python scripts/report/make_figures_final.py
cd reports/report_final && latexmk -pdf report_final.tex
```

The script reads the per-item scores and training logs in `results/`.

## Train and evaluate from scratch

This needs one GPU with at least 24 GB of memory and a driver that supports CUDA 13.0. We used an
RTX 4090 with 48 GB: about 20 minutes per training run and 25 minutes per evaluation.

```bash
bash scripts/00_setup_server.sh      # environment, pinned benchmark repositories, unit tests
hf auth login                        # access to google/embeddinggemma-300m and meta-llama/Llama-3.1-8B-Instruct
bash scripts/10_gates.sh             # backend check and the checks planned in the proposal
bash scripts/20_build_data.sh        # training pairs
bash scripts/30_train.sh --seeds 0   # the plain DPO models
bash scripts/40_eval.sh --seeds 0
bash scripts/50_report.sh            # outputs/report/report.md
```

`requirements-server.txt` has the exact package versions. For the other losses, set
`training.loss_type` to `[sft]` or `[sigmoid, sft]`, as in `scripts/server/final/experiment_sftonly.yaml`
and `scripts/server/v2/experiment_sft.yaml`. `scripts/v2/make_mixture_pairs.py` builds the two
mixtures. [`scripts/server/`](scripts/server) has the scripts of these runs.

Unit tests on a laptop: `pip install -e ".[train,eval,dev]" && bash scripts/fetch_third_party.sh && pytest -m "not slow"`.

## Checkpoints

The LoRA adapters are attached to two releases:
[`checkpoints-final`](https://github.com/Charlie-Zhou-Xingyu/process-not-obey/releases/tag/checkpoints-final)
(DPO + SFT with three seeds, and SFT alone) and
[`checkpoints-seed0`](https://github.com/Charlie-Zhou-Xingyu/process-not-obey/releases/tag/checkpoints-seed0)
(plain DPO and the other seed-0 runs).

```bash
gh release download checkpoints-final -p 'C9_ignorefull_mix-seed1*'
mkdir -p runs && tar -xzf C9_ignorefull_mix-seed1.tar.gz -C runs
python demo.py --adapter runs/C9_ignorefull_mix-seed1
```

## Repository

| path | content |
|---|---|
| `src/pno/` | text operations, training data, training, evaluation |
| `scripts/` | numbered pipeline steps, `report/` (figures and tables), `server/` (runs on the GPU servers) |
| `configs/experiment.yaml` | all settings |
| `results/` | per-item scores, training logs, sample outputs; [`results/README.md`](results/README.md) explains the run codes (C1 to C10) |
| `reports/` | final report, the two earlier versions and the poster |
| `docs/` | [`RESULTS.md`](docs/RESULTS.md): log of all results; [`DESIGN.md`](docs/DESIGN.md): source of each setting |
| `PLAN.md` | working plan, with the decision rules written before training |

## Third-party material

The data recipe, prompt format and SEP protocol follow
[Meta-SecAlign](https://github.com/facebookresearch/Meta_SecAlign) (CC BY-NC 4.0) and
[SecPO](https://github.com/Sizhe-Chen/SecPO) (Apache-2.0). The benchmarks are
[SecFid](https://github.com/mhermon/sec-fid) (code MIT, data CC BY-SA 4.0) and
[SEP](https://github.com/egozverev/Should-It-Be-Executed-Or-Processed).
`scripts/fetch_third_party.sh` clones them at pinned commits. `src/pno/catalog/goalgoal_catalog.json`
transcribes the instruction catalog of arXiv:2610.35093 (CC BY 4.0). The scoring rules in
`src/pno/eval/secfid.py` re-implement SecFid's `evaluate.py` (MIT License, Copyright (c) 2026 The
SecFid Authors).
