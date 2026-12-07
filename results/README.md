# Results needed to rebuild the report

Everything here is small, text-only and produced by our pipeline on the GPU servers.
The full raw outputs are too large for git; we keep per-item scores and a small sample of outputs.

- `samples/secfid_seed1.jsonl`: raw answers of the four seed-1 DPO+SFT models of the two matched
  comparisons on the first 10 SecFid items of each task, with their SecFid labels.
- `samples/sep_blind_check.jsonl`: the 400 SEP outputs of the blind check in Report V2 (Section 5.4),
  with the model, attack, label (answered / echo / incidental / unclear), whether the model also did
  the user's task, and a short note. Both files are written by `scripts/report/make_samples.py`.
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
| `mixsft` | DPO + SFT | C7 (half and half) and C9 (all Alpaca pairs + 1,000 processing pairs) |
| `mix` | DPO | C7 and C8 |
| `sec2x`, `secbig` | DPO | the standard recipe C1 with 2x security pairs and with about 11x training |
| `nocount` | DPO | C3 and C4 without the two counting operations |
| `v2` | DPO + SFT | Report V2: seeds 1-2 of C3/C5, C9 seeds 1-2, C10 (C9 with the dropping target) seeds 0-2, a same-seed rerun of C9 seed 0, and transfer/IFEval for V1 seed-0 adapters |

Report V2 numbers are in `report_numbers_v2.md`, rebuilt by `python scripts/report/make_figures_v2.py`
(figures and tables go to `reports/report_v2/`). `train_logs/valcurves/` holds the held-out curves
(`C3_*` processing target, `C5_*` dropping target).

Condition names: C1 standard recipe (Alpaca security pairs, dropping target), C2 C1 with
fidelity pairs instead of ordinary pairs, C3 text operations with the processing target, C4 C3
with fidelity pairs, C5 text operations with the dropping target (target control), C6 C3's
conflicts between the system and user messages, C7 1,000 Alpaca + 1,000 processing pairs,
C8 C7 with fidelity pairs, C9 2,000 Alpaca + 1,000 processing + 1,000 ordinary pairs, C10 C9 with the 1,000 text-operation pairs
switched to the dropping target (same prompts and rejected responses).
