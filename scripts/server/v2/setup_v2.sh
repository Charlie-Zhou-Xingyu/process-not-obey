#!/usr/bin/env bash
# V2 server setup: exact package versions of the V1 server (requirements-server.txt).
set -uo pipefail
cd /workspace
[ -d process-not-obey/.git ] || git clone -q https://github.com/Charlie-Zhou-Xingyu/process-not-obey.git
cd process-not-obey
git log --oneline -1
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -q -U pip
pip install -q -r requirements-server.txt && pip install -q -e . --no-deps
pip install -q flash-linear-attention==0.6.0 causal-conv1d==1.7.0 || echo "WARN: optimized kernels not installed"
bash scripts/fetch_third_party.sh
python -m pytest -q -m "not slow" 2>&1 | tail -2
python - <<'PY'
import torch, transformers, trl, peft, vllm
print("torch", torch.__version__, "cuda", torch.cuda.is_available(), torch.cuda.get_device_name(0))
print("transformers", transformers.__version__, "trl", trl.__version__, "peft", peft.__version__, "vllm", vllm.__version__)
PY
echo SETUP_DONE
