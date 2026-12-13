#!/usr/bin/env bash
# Score SecFid for the SFT-only runs (needs a Hugging Face login with access to EmbeddingGemma).
# Waits for each run's generation to finish; start it next to run_sftonly.sh.
set -uo pipefail
MAIN=/workspace/process-not-obey; W=/workspace/final
cd $MAIN; set +u; source .venv/bin/activate; set -u
export PYTHONPATH=$MAIN/src PNO_THIRD_PARTY=$MAIN/third_party PNO_ADAPTER_MODE=lora
score() {
  ( cd $W && python -m pno.eval.run --name $1 --renderer chatml --benchmarks secfid secfid_clean --score_only ) \
    > $W/logs/score_$1.log 2>&1 && echo "scored $1" || echo "STEP FAILED: score $1"
}
until grep -q "train C5_target" /workspace/run.log; do sleep 10; done
score C3_process_ordinary_sftonly-seed0
until [ -f $W/.done ]; do sleep 10; done
score C5_target_ordinary_sftonly-seed0
echo scored > $W/.scored
