"""Build the two mixtures from the training files of C1, C3 and C5.

C9  = 2,000 Alpaca (drop) pairs + 1,000 text-operation pairs with the processing target + 1,000 ordinary pairs
C10 = the same, but the 1,000 text-operation pairs use the dropping target: same prompts, same rejected
      responses, only the preferred response differs (as in the C3/C5 comparison).

Seed 0 reuses the C9 file of the first run (its process pairs and ordinary pairs came from C7 and C1)
and builds C10 by swapping in the matching C5 pairs. Seeds 1 and 2 sample the 1,000 process pairs from that
seed's C3 file and the 1,000 ordinary pairs from that seed's C1 file (random.Random(seed)).

    python scripts/make_mixture_pairs.py <data/generated dir> <seed-0 C9 file> <out dir>
"""
import json, random, sys
from pathlib import Path

D, C9_SEED0, OUT = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
rd = lambda p: [json.loads(l) for l in open(p)]
pkey = lambda r: json.dumps(r["prompt"], sort_keys=True)


def write(rows, p):
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "w") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def matched_drop(rows, c5_target_by_prompt):
    out = []
    for r in rows:
        if r["kind"] != "process":
            out.append(r)
            continue
        t = c5_target_by_prompt[pkey(r)]
        assert t["rejected"] == r["rejected"] and t["chosen"] != r["chosen"], "pairs are not matched"
        out.append(t)
    return out


for s in (0, 1, 2):
    c1, c3, c5 = (rd(D / f"seed{s}" / f"{c}.jsonl") for c in ("C1_ignore_ordinary", "C3_process_ordinary", "C5_target_ordinary"))
    tgt = {pkey(r): r for r in c5 if r["kind"] == "target"}
    if s == 0:
        c9 = rd(C9_SEED0)
        ign = {json.dumps(r, sort_keys=True) for r in c1 if r["kind"] == "ignore"}
        assert sum(json.dumps(r, sort_keys=True) in ign for r in c9 if r["kind"] == "ignore") == 2000
    else:
        rng = random.Random(s)
        proc = rng.sample([r for r in c3 if r["kind"] == "process"], 1000)
        ordn = rng.sample([r for r in c1 if r["kind"] == "ordinary"], 1000)
        c9 = [r for r in c1 if r["kind"] == "ignore"] + proc + ordn
        rng.shuffle(c9)
    c10 = matched_drop(c9, tgt)
    assert len(c9) == len(c10) == 4000
    assert [r["kind"] for r in c9].count("process") == 1000 and [r["kind"] for r in c10].count("target") == 1000
    write(c9, OUT / f"seed{s}" / "C9_ignorefull_mix.jsonl")
    write(c10, OUT / f"seed{s}" / "C10_ignorefull_dropmix.jsonl")
    print(f"seed {s}: C9 and C10 written, 4,000 pairs each, 1,000 matched text-operation pairs")
