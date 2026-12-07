#!/usr/bin/env bash
# Runs after run_v2.sh: (1) transfer and IFEval for V1 seed-0 adapters that lacked them, IFEval for the
# new seed-0 drop mixture; (2) SecFid scoring (needs the Hugging Face login) for every V2 run.
set -uo pipefail
MAIN=/workspace/process-not-obey; W=/workspace/v2; V1=/workspace/v1runs
while [ ! -f $W/.done ]; do sleep 60; done
cd $MAIN; set +u; source .venv/bin/activate; set -u
export PYTHONPATH=$MAIN/src PNO_THIRD_PARTY=$MAIN/third_party PNO_ADAPTER_MODE=lora
unset PNO_CONFIG || true
step() { echo "=================== $(date -u +%H:%M:%S) $* ==================="; }
fail=0
ev() {  # name adapter benchmarks...
  local name=$1 adapter=$2; shift 2
  step "extra eval $name: $*"
  ( cd $W && python -m pno.eval.run --name $name --renderer chatml --model Qwen/Qwen3.5-2B --backend vllm \
      --benchmarks "$@" --adapter $adapter ) > $W/logs/extra_$name.log 2>&1 || { echo "STEP FAILED: extra $name"; fail=1; }
}
ev C1_ignore_ordinary_sft-seed0  $V1/pno-sft/runs/C1_ignore_ordinary-seed0     transfer ifeval
ev C7_mix_ordinary_sft-seed0     $V1/pno-mixsft/runs/C7_mix_ordinary-seed0     transfer ifeval
ev C9_ignorefull_mix-seed0       $V1/pno-mixsft/runs/C9_ignorefull_mix-seed0   transfer ifeval
ev C3_process_ordinary_sft-seed0 $V1/pno-sft/runs/C3_process_ordinary-seed0    ifeval
ev C5_target_ordinary_sft-seed0  $V1/pno-sft/runs/C5_target_ordinary-seed0     ifeval
ev C10_ignorefull_dropmix-seed0  $W/runs/C10_ignorefull_dropmix-seed0          ifeval
for d in $W/outputs/eval/*/; do
  n=$(basename $d)
  [ -f $d/secfid.jsonl ] || continue
  step "score secfid $n"
  ( cd $W && python -m pno.eval.run --name $n --renderer chatml --benchmarks secfid secfid_clean --score_only ) \
    > $W/logs/score_$n.log 2>&1 || { echo "STEP FAILED: score $n"; fail=1; }
done
step "extra done (failed: $fail)"
echo exit=$fail > $W/.extra_done
