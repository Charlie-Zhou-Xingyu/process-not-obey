#!/usr/bin/env bash
# Same-seed rerun of the seed-0 secure mixture (processing target) on this server, to measure run-to-run
# and server-to-server variation. Same data file as the V1 run (md5 59004810...).
set -uo pipefail
MAIN=/workspace/process-not-obey; W=/workspace/v2; D=$W/v2data
while [ ! -f $W/.extra_done ]; do sleep 30; done
cd $MAIN; set +u; source .venv/bin/activate; set -u
export PYTHONPATH=$MAIN/src PNO_THIRD_PARTY=$MAIN/third_party PNO_ADAPTER_MODE=lora
unset PNO_CONFIG || true
n=C9_ignorefull_mix_rerun-seed0; fail=0
echo "== $(date -u +%H:%M:%S) train $n"
python -m pno.train.dpo --config $W/experiment_sft.yaml --train $D/seed0/C9_ignorefull_mix.jsonl --model Qwen/Qwen3.5-2B \
  --out $W/runs/$n --seed 0 --renderer chatml > $W/logs/train_$n.log 2>&1 || { echo "STEP FAILED: train"; fail=1; }
echo "== $(date -u +%H:%M:%S) generate $n"
( cd $W && python -m pno.eval.run --name $n --renderer chatml --model Qwen/Qwen3.5-2B --backend vllm \
    --benchmarks secfid secfid_clean sep transfer --adapter $W/runs/$n ) > $W/logs/eval_$n.log 2>&1 || { echo "STEP FAILED: eval"; fail=1; }
echo "== $(date -u +%H:%M:%S) done (failed: $fail)"
echo exit=$fail > $W/.rerun_done
