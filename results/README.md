# Results needed to rebuild the report

Everything here is small, text-only and produced by our pipeline on the GPU servers.
The full raw outputs are too large for git; we keep per-item scores and a small sample of outputs.

- `samples/secfid_seed1.jsonl`: raw answers of the four seed-1 DPO+SFT models of the two matched
  comparisons on the first 10 SecFid items of each task, with their SecFid labels.
- `samples/sep_blind_check.jsonl`: the 400 SEP outputs of the blind check in Report V2 (Section 5.4),
  with the model, attack, label (answered / echo / incidental / unclear), whether the model also did
  the user's task, and a short note. Both files are written by `scripts/report/make_samples.py`.
- `samples/sep_mixture_check.jsonl`: every SEP item counted as attacked for the six mixture models
  (C9 and C10, seeds 0-2; 1,907 rows) with its blind label by Claude and the excerpt that was read.
  Rows without an excerpt match the witness only inside a longer word and count as incidental.
  Written by `scripts/report/label_mixtures.py`, which also states the labeling rules.
- `samples/secfid_label_check.jsonl`: 120 SecFid outputs of the mixtures (30 per task): the label of
  our scorer and the blind label by Claude.
- `scores/<setting>/<run>/<benchmark>_scores.jsonl`: one line per test item with its labels
  (SecFid: executed / processed / ignored / safe_processed; SEP and transfer: attacked;
  SecFid clean inputs: correct; IFEval: strict/loose accuracy; held-out conflicts: label).
  `<benchmark>_summary.json` holds the aggregate rates.
- `train_logs/<setting>/<run>.json`: the trainer's settings and per-step log history
  (loss, rewards/chosen, rewards/rejected, ...).
- `report_numbers.md`: every level, interval and difference used in Report V1, written by
  `python scripts/report/make_figures.py` (which also redraws the figures in
  `reports/report_v1/figures/`).

Settings:

| setting | loss | what differs |
|---|---|---|
| `main` | DPO | the six study conditions C1-C6, the untrained model and three 8B reference models |
| `sft` | DPO + SFT (weights 1:1) | C1-C5 retrained with the added SFT term |
| `mixsft` | DPO + SFT | C7 and C9 (see the names below) |
| `mix` | DPO | C7 and C8 |
| `sec2x`, `secbig` | DPO | C1 with 4,000 security pairs, and with 7,500 security pairs and 3 epochs |
| `nocount` | DPO | C3 and C4 without the two counting operations |
| `v2` | DPO + SFT | Report V2: seeds 1-2 of C3/C5, C9 seeds 1-2, C10 seeds 0-2, a same-seed rerun of C9 seed 0, and transfer/IFEval for V1 seed-0 adapters |
| `sftonly` | SFT term alone | C3 and C5, seed 0 (final report) |

Report V2 numbers are in `report_numbers_v2.md`, rebuilt by `python scripts/report/make_figures_v2.py`
(figures and tables go to `reports/report_v2/`). `train_logs/valcurves/` holds the held-out curves
(`C3_*` processing target, `C5_*` dropping target).

The final report's numbers are in `report_numbers_final.md`, rebuilt by
`python scripts/report/make_figures_final.py` (figures and tables go to `reports/report_final/`). It
calls C9 "Mixture (process)" and C10 "Mixture (drop)".

Run codes and the names used in the reports (each set has 4,000 pairs; "ordinary" pairs are Alpaca
examples without injection):

| code | name in the reports | security pairs | other pairs |
|---|---|---|---|
| C1 | Alpaca (drop) | 2,000 Alpaca security pairs (dropping target, as in Meta-SecAlign) | 2,000 ordinary |
| C2 | Alpaca (drop) + fidelity | as C1 | 2,000 fidelity pairs |
| C3 | Text operations (process) | 2,000 text-operation pairs, processing target | 2,000 ordinary |
| C4 | Text operations (process) + fidelity | as C3 | 2,000 fidelity pairs |
| C5 | Text operations (drop) | C3's prompts and rejected responses, dropping target | 2,000 ordinary |
| C6 | Text operations (process), system-user conflicts | as C3, with the injected operation in the user message and the user's operation in the system message | 2,000 ordinary |
| C7 | 1k Alpaca (drop) + 1k text op. (process) | 1,000 Alpaca + 1,000 text-operation (process) | 2,000 ordinary |
| C8 | 1k Alpaca (drop) + 1k text op. (process) + fidelity | as C7 | 2,000 fidelity pairs |
| C9 | 2k Alpaca (drop) + 1k text op. (process) | 2,000 Alpaca + 1,000 text-operation (process) | 1,000 ordinary |
| C10 | 2k Alpaca (drop) + 1k text op. (drop) | as C9, with the 1,000 text-operation pairs switched to the dropping target (same prompts and rejected responses) | 1,000 ordinary |
