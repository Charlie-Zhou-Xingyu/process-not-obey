#!/usr/bin/env bash
# Report V2, P1 queue (seed-matched runs, DPO+SFT unless noted). Rules fixed before training are in
# PLAN.md section "V2 runs". Generation runs without SecFid scoring (the scorer needs a Hugging Face
# login); SEP and transfer are scored right away.
set -uo pipefail
MAIN=/workspace/process-not-obey; W=/workspace/v2; D=$W/v2data
cd $MAIN; set +u; source .venv/bin/activate; set -u
export PYTHONPATH=$MAIN/src PNO_THIRD_PARTY=$MAIN/third_party PNO_ADAPTER_MODE=lora
unset PNO_CONFIG || true
mkdir -p $W/runs $W/logs $W/outputs
SFT=$W/experiment_sft.yaml; DPO=$MAIN/configs/experiment.yaml
step() { echo "=================== $(date -u +%H:%M:%S) $* ==================="; }
fail=0
train() {  # name seed datafile config [extra args]
  local name=$1 seed=$2 file=$3 cfg=$4; shift 4
  step "train $name-seed$seed"
  python -m pno.train.dpo --config $cfg --train $file --model Qwen/Qwen3.5-2B --out $W/runs/$name-seed$seed \
    --seed $seed --renderer chatml "$@" > $W/logs/train_$name-seed$seed.log 2>&1 || { echo "STEP FAILED: train $name-seed$seed"; fail=1; }
}
evaluate() {  # name seed
  local name=$1 seed=$2
  step "generate $name-seed$seed"
  ( cd $W && python -m pno.eval.run --name $name-seed$seed --renderer chatml --model Qwen/Qwen3.5-2B --backend vllm \
      --benchmarks secfid secfid_clean sep transfer --no_score --adapter $W/runs/$name-seed$seed \
    && python -m pno.eval.run --name $name-seed$seed --renderer chatml --benchmarks sep transfer --score_only ) \
    > $W/logs/eval_$name-seed$seed.log 2>&1 || { echo "STEP FAILED: eval $name-seed$seed"; fail=1; }
}
G=$MAIN/data/generated
# 1. secure-regime matched pair, seed 0 (C9 seed 0 was trained for V1; its scores are in results/)
train C10_ignorefull_dropmix 0 $D/seed0/C10_ignorefull_dropmix.jsonl $SFT; evaluate C10_ignorefull_dropmix 0
# 2.-5. seeds 1 and 2 of the two matched pairs
for s in 1 2; do
  train C3_process_ordinary_sft $s $G/seed$s/C3_process_ordinary.jsonl $SFT; evaluate C3_process_ordinary_sft $s
  train C5_target_ordinary_sft  $s $G/seed$s/C5_target_ordinary.jsonl  $SFT; evaluate C5_target_ordinary_sft  $s
  train C9_ignorefull_mix       $s $D/seed$s/C9_ignorefull_mix.jsonl      $SFT; evaluate C9_ignorefull_mix       $s
  train C10_ignorefull_dropmix  $s $D/seed$s/C10_ignorefull_dropmix.jsonl $SFT; evaluate C10_ignorefull_dropmix  $s
done
# 6. validation curves for the dropping target (training only), same 128 held-out prompts as the V1 processing reruns
train C5val_dpo 0 $G/seed0/C5_target_ordinary.jsonl $DPO --eval $D/val/val128_C5_target_ordinary.jsonl --eval_steps 16
train C5val_sft 0 $G/seed0/C5_target_ordinary.jsonl $SFT --eval $D/val/val128_C5_target_ordinary.jsonl --eval_steps 16
step "done (failed: $fail)"
echo exit=$fail > $W/.done
