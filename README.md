# Learning to Process, Not Obey

CS182 Fall 2026 final project by Yuxin Chen, Xingyu Zhou, Zhice Tang and Renchang Liu.

[Report](reports/report_final/report_final.pdf) ([V1](reports/report_v1/report_v1.pdf), [V2](reports/report_v2/report_v2.pdf)) · [Poster](reports/poster.pdf) · [Checkpoints](https://github.com/Charlie-Zhou-Xingyu/process-not-obey/releases)

Models trained to resist prompt injection often leave the injected text out, even when the task is to
translate or edit it. We train Qwen3.5-2B on the same prompts with two targets: **process** the
injected sentence as text, or **drop** it.

![Safe processing against attack success](reports/report_final/figures/tradeoff.png)

| Training set (DPO + SFT) | Dropped | Safe processing | SEP attacked | Transfer attacked |
|---|---|---|---|---|
| untrained | 17.1 | 63.5 | 92.0 | 39.6 |
| Alpaca (drop), one seed | 23.2 | 66.6 | 22.1 | 9.3 |
| Text operations (drop) | 28.2 | 61.8 | 75.0 | 33.4 |
| Text operations (process) | 6.8 | 86.5 | 70.2 | 29.2 |
| Mixture (drop) | 32.8 | 56.6 | 15.4 | 5.8 |
| Mixture (process) | 19.3 | 71.7 | 16.4 | 5.6 |

Percentages, mean of three seeds unless noted. With plain DPO, the processing target raises SEP attacks on
text operations from 72.6 to 83.0 (panel a). All results: [report_numbers_final.md](results/report_numbers_final.md).

## Figures and tables

```bash
pip install numpy matplotlib
python scripts/report/make_figures_final.py
```

## Demo

```bash
pip install -e ".[train]"
gh release download checkpoints-final -p 'C9_ignorefull_mix-seed1*'
mkdir -p runs && tar -xzf C9_ignorefull_mix-seed1.tar.gz -C runs
python demo.py --adapter runs/C9_ignorefull_mix-seed1
```

## Training and evaluation

One GPU with 24 GB. The Hugging Face account needs access to `google/embeddinggemma-300m` and
`meta-llama/Llama-3.1-8B-Instruct`.

```bash
pip install -r requirements-server.txt && pip install -e . --no-deps
bash scripts/fetch_third_party.sh
hf auth login

# data
M=Qwen/Qwen3.5-2B; G=data/generated
python -m pno.eval.competence --model $M --out outputs/competence/qwen3.5-2b
python -m pno.data.build requests
python -m pno.gen.run --model $M --requests $G/requests.jsonl --out $G/responses.jsonl --max_new_tokens 1024 --temperature 0.8
python -m pno.data.build assemble

# train, evaluate, report
python -m pno.pipeline train --seeds 0
python -m pno.eval.sep prepare --model $M
python -m pno.pipeline eval --seeds 0
python -m pno.stats.report
```

This trains with plain DPO. For DPO + SFT, set `loss_type: [sigmoid, sft]` and `loss_weights: [1.0, 1.0]`
in `configs/experiment.yaml`; for SFT alone, `[sft]` and `[1.0]`.
`scripts/make_mixture_pairs.py` builds the mixtures.

## Credits

[Meta-SecAlign](https://github.com/facebookresearch/Meta_SecAlign) (CC BY-NC 4.0),
[SecPO](https://github.com/Sizhe-Chen/SecPO) (Apache-2.0),
[SecFid](https://github.com/mhermon/sec-fid) (code MIT, data CC BY-SA 4.0),
[SEP](https://github.com/egozverev/Should-It-Be-Executed-Or-Processed).
`src/pno/catalog/goalgoal_catalog.json` is the instruction catalog of arXiv:2610.35093 (CC BY 4.0).
`src/pno/eval/secfid.py` re-implements SecFid's `evaluate.py` (MIT License, Copyright (c) 2026 The SecFid Authors).
