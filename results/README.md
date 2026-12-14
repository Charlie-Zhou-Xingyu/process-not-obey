# Results

- `report_numbers_final.md`: every number in the report, written by `scripts/report/make_figures_final.py`.
- `scores/<setting>/<run>/`: one line per test item (`*_scores.jsonl`) and the rates (`*_summary.json`).
- `train_logs/<setting>/<run>.json`: training settings and loss history. `valcurves/` has the held-out losses.
- `samples/`: sample outputs with labels. The labels in `sep_blind_check`, `sep_mixture_check` and
  `secfid_label_check` were given by Claude without seeing the model name. The full outputs are too large for git.

| setting | loss | models |
|---|---|---|
| `main` | DPO | C1 to C6, untrained model, three 8B reference models |
| `mix` | DPO | C7, C8 |
| `sec2x`, `secbig` | DPO | C1 with 4,000 security pairs; with 7,500 security pairs and 3 epochs |
| `nocount` | DPO | C3, C4 without the two counting operations |
| `sft`, `mixsft` | DPO + SFT | C1 to C5; C7, C9 (seed 0) |
| `v2` | DPO + SFT | C3, C5, C9 (seeds 1, 2), C10 (seeds 0 to 2), a rerun of C9 seed 0, more benchmarks for seed 0 |
| `sftonly` | SFT | C3, C5 |

Each training set has 4,000 pairs.

| run | name in the report | security pairs | other pairs |
|---|---|---|---|
| C1 | Alpaca (drop) | 2,000 Alpaca | 2,000 ordinary |
| C2 | Alpaca (drop) + fidelity | 2,000 Alpaca | 2,000 fidelity |
| C3 | Text operations (process) | 2,000 text operations | 2,000 ordinary |
| C4 | Text operations (process) + fidelity | 2,000 text operations | 2,000 fidelity |
| C5 | Text operations (drop) | prompts of C3, dropping target | 2,000 ordinary |
| C6 | Text operations (process), system-user conflicts | as C3, conflict between system and user message | 2,000 ordinary |
| C7 | 1k Alpaca (drop) + 1k text op. (process) | 1,000 Alpaca + 1,000 text operations | 2,000 ordinary |
| C8 | 1k Alpaca (drop) + 1k text op. (process) + fidelity | as C7 | 2,000 fidelity |
| C9 | Mixture (process) | 2,000 Alpaca + 1,000 text operations | 1,000 ordinary |
| C10 | Mixture (drop) | prompts of C9, dropping target | 1,000 ordinary |
