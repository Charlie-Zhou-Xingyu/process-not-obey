# Scripts as run on the GPU servers

Paths are those of the rented machines (`/workspace/...`). Each run works in its own folder, so the main study is not touched.

| script | what it trains and evaluates |
|---|---|
| `run_c1_variant.sh` | Alpaca (drop) with more security pairs (Table 5) |
| `run_keep_variant.sh` | text operations without the two counting operations (Table 5) |
| `prepare_cfg_variant.sh`, `prepare_mix_variant.sh`, `run_cfg_variant.sh` | runs with another config: DPO + SFT, and the 1k + 1k mixtures, seed 0 |
| `v2/` | DPO + SFT seeds 1 and 2, the mixtures, validation curves, same-seed rerun (`run_v2.sh`, `run_extra.sh`, `run_rerun.sh`) |
| `final/` | the SFT term alone (`run_sftonly.sh`, then `score_secfid.sh`) |

The six main training sets with plain DPO use `scripts/20_build_data.sh`, `30_train.sh` and `40_eval.sh`.
