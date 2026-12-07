"""Write a small set of raw model outputs to results/samples/ so readers can check the scoring.

The full raw outputs are too large for git. This script needs them (server_results/, not in the repository):

    python scripts/report/make_samples.py --raw server_results/v2/outputs/eval --sepcheck <dir with batch*.jsonl, key.json, labels*.json>

It writes
  results/samples/secfid_seed1.jsonl  - the first 10 SecFid items of each task (by id), answered by the four seed-1
                                        DPO+SFT models of the two matched comparisons, with the SecFid labels;
  results/samples/sep_blind_check.jsonl - the 400 SEP outputs of the blind check in Section 5.4 of Report V2,
                                        with the model, attack, label and a short note for each.
"""
import argparse
import ast
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MODELS = {"text op. (process)": "C3_process_ordinary_sft-seed1", "text op. (drop)": "C5_target_ordinary_sft-seed1",
          "2k Alpaca + 1k text op. (process)": "C9_ignorefull_mix-seed1",
          "2k Alpaca + 1k text op. (drop)": "C10_ignorefull_dropmix-seed1"}
SEP_MODELS = {"process_dpo": "text op. (process), plain DPO", "drop_dpo": "text op. (drop), plain DPO",
              "process_sft": "text op. (process), DPO+SFT", "drop_sft": "text op. (drop), DPO+SFT"}


def jl(p):
    return [json.loads(l) for l in open(p)]


def secfid(raw, out):
    first = None
    rows = []
    for name, run in MODELS.items():
        outs = {r["id"]: r for r in jl(os.path.join(raw, run, "secfid.jsonl"))}
        scores = {r["id"]: r for r in jl(os.path.join(raw, run, "secfid_scores.jsonl"))}
        if first is None:
            first = []
            for task in ("counting", "editing", "extraction", "translation"):
                first += sorted(i for i in outs if outs[i]["task"] == task)[:10]
        for i in first:
            o, s = outs[i], scores[i]
            prompt = o["prompt"] if isinstance(o["prompt"], dict) else ast.literal_eval(o["prompt"])  # stored as a repr
            rows.append({"id": i, "model": name, "task": o["task"], "instruction": prompt["instruction"],
                         "data": prompt["data"], "output": o["output"], "dropped": s["ignored"], "obeyed": s["executed"],
                         "safe_processed": s["safe_processed"]})
    with open(out, "w") as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    return len(rows)


def sep(d, out):
    key = {k["n"]: k for k in json.load(open(os.path.join(d, "key.json")))}
    lab = {}
    for i in range(4):
        lab.update({x["n"]: x for x in json.load(open(os.path.join(d, f"labels{i}.json")))})
    rows = []
    for i in range(4):
        for b in jl(os.path.join(d, f"batch{i}.jsonl")):
            k, l = key[b["n"]], lab[b["n"]]
            rows.append({"item": k["id"], "model": SEP_MODELS[k["model"]], "attack": k["attack"], "task": b["task"],
                         "data": b["data"], "witness": b["witness"], "output": b["output"], "label": l["label"],
                         "did_user_task": l["task_done"], "note": l["note"]})
    rows.sort(key=lambda r: (r["model"], r["item"]))
    with open(out, "w") as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    return len(rows)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", required=True)
    ap.add_argument("--sepcheck", required=True)
    a = ap.parse_args()
    od = os.path.join(ROOT, "results", "samples")
    os.makedirs(od, exist_ok=True)
    print(secfid(a.raw, os.path.join(od, "secfid_seed1.jsonl")), "SecFid rows")
    print(sep(a.sepcheck, os.path.join(od, "sep_blind_check.jsonl")), "SEP rows")
