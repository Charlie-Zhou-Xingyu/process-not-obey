#!/usr/bin/env bash
# Server setup for the SFT-only runs: exact package versions of the earlier servers (requirements-server.txt).
set -uo pipefail
cd /workspace/process-not-obey
PY=$(command -v python3.12 || command -v python3); $PY --version
$PY -m venv .venv
source .venv/bin/activate
python -m pip install -q -U pip uv
uv pip install -q -r <(grep -v '^causal-conv1d\|^flash-linear-attention' requirements-server.txt) && uv pip install -q -e . --no-deps
uv pip install -q flash-linear-attention==0.6.0 || echo "WARN: flash-linear-attention not installed"
pip install -q causal-conv1d==1.7.0 --no-build-isolation || echo "WARN: causal-conv1d not installed (training is about 2.5x slower)"
bash scripts/fetch_third_party.sh
python -c "from huggingface_hub import snapshot_download as s; print(s('Qwen/Qwen3.5-2B', revision='15852e8c16360a2fea060d615a32b45270f8a8fc'))"
python -m pytest -q -m "not slow" 2>&1 | tail -2
python - <<'PY'
import torch, transformers, trl, peft, vllm
print("torch", torch.__version__, "cuda", torch.cuda.is_available(), torch.cuda.get_device_name(0))
print("transformers", transformers.__version__, "trl", trl.__version__, "peft", peft.__version__, "vllm", vllm.__version__)
PY
echo SETUP_DONE
