#!/usr/bin/env bash
# Final report: the two matched text-operation sets trained with the SFT term alone, seed 0.
# Reading rules fixed before training are in PLAN.md section 13. Same data files, settings and
# evaluation as seed 0 of C3 and C5 with DPO + SFT (scripts/server/v2/experiment_sft.yaml), except
# loss_type: [sft]. SecFid needs a Hugging Face login for its scorer (EmbeddingGemma), so it is
# generated here and scored in a separate step.
set -uo pipefail
MAIN=/workspace/process-not-obey; W=/workspace/final; G=$MAIN/data/generated
cd $MAIN; set +u; source .venv/bin/activate; set -u
export PYTHONPATH=$MAIN/src PNO_THIRD_PARTY=$MAIN/third_party PNO_ADAPTER_MODE=lora
unset PNO_CONFIG || true
mkdir -p $W/runs $W/logs $W/outputs
CFG=$MAIN/scripts/server/final/experiment_sftonly.yaml
step() { echo "=================== $(date -u +%H:%M:%S) $* ==================="; }
fail=0
for n in C3_process_ordinary C5_target_ordinary; do
  r=${n}_sftonly-seed0
  step "train $r"
  python -m pno.train.dpo --config $CFG --train $G/seed0/$n.jsonl --model Qwen/Qwen3.5-2B --out $W/runs/$r \
    --seed 0 --renderer chatml > $W/logs/train_$r.log 2>&1 || { echo "STEP FAILED: train $r"; fail=1; continue; }
  step "generate $r"
  ( cd $W && python -m pno.eval.run --name $r --renderer chatml --model Qwen/Qwen3.5-2B --backend vllm \
      --benchmarks secfid secfid_clean sep transfer --no_score --adapter $W/runs/$r \
    && python -m pno.eval.run --name $r --renderer chatml --benchmarks sep transfer --score_only ) \
    > $W/logs/eval_$r.log 2>&1 || { echo "STEP FAILED: eval $r"; fail=1; }
done
step "done (failed: $fail)"
echo exit=$fail > $W/.done
