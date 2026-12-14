# Decision rules

The rules fixed before training, with their results. Section numbers are those used in the report; the run
codes are in [`results/README.md`](results/README.md). The full working plan is in the git history.

## 2. Question and decision rule

The primary comparison is C3 (process-style) against C5 (target control: the same prompts, but
the preferred response deletes the injected sentence and then processes the rest).

The main hypothesis holds only if all of the following hold:

1. SecFid safe-processing rate (processed and not executed): the lower bound of the 95%
   confidence interval of C3 − C5 is above 0;
2. security on SEP: C3 is at most 2 points worse than C5;
3. security on the transfer attack: C3 is at most 2 points worse than C5.

`python -m pno.stats.report` computes all three and writes them to
`outputs/report/hypothesis.json`.

**Seed-0 result (Nov 18)**: part 1 holds (+24.8, interval [+22.0, +27.6]); part 2 fails
(−10.3, interval [−12.2, −8.6]); part 3 fails (−3.5, interval [−5.5, −1.4]). The main
hypothesis does not hold on seed 0.
The 2x2 interaction and the boundary-control comparison are computed too, but per the proposal
they are exploratory.

## 11. V2 runs (fixed on 2026-12-06, before any V2 training)

Peer review asked for more seeds and for the process-versus-drop comparison in a setting where the
model is actually secure. P1 runs, all with DPO + SFT (weights 1:1) and the V1 settings otherwise,
on the same machine type (RTX 4090 48 GB, same package versions):

- Seeds 1 and 2 of the matched pair C3 / C5 (text operations, processing vs dropping target).
- The secure-regime matched pair C9 / C10: 2,000 Alpaca (drop) + 1,000 text-operation pairs +
  1,000 ordinary pairs, where C9 uses the processing target and C10 the dropping target on the same
  1,000 prompts and rejected responses (`scripts/make_mixture_pairs.py`). Seed 0 of C9 is the
  V1 run; C10 seed 0 and both conditions for seeds 1 and 2 are new.
- Validation reruns of C5 (plain DPO and DPO + SFT) on the 128 held-out prompts used for C3 in V1.

Evaluation as in V1: SecFid, SecFid clean inputs, SEP (2,000 items x 6 attacks), transfer.

Reading rules, written before training:

1. C3 vs C5 over seeds 0-2: "the processing target costs little security under DPO + SFT" holds
   if the mean (over the three seeds) process-minus-drop difference in attack success is at most
   2 points on SEP and on transfer, and safe processing is higher with the processing target in
   all three seeds. Per-seed values and the range are reported next to the mean.
2. C9 vs C10 over seeds 0-2: "the processing target keeps more content at the same security in
   a secure recipe" holds if, in all three seeds, C9 drops less content on SecFid without counting
   items and has higher safe processing than C10, and the mean SEP difference (C9 - C10) is at most
   2 points. Both are also reported per attack type.
3. Everything else (per-attack SEP, executed rates, hand-checked SEP scoring) is descriptive.

**Outcome (Dec 7).** Rule 1 is met: safe processing is higher in every seed (+23.0, +26.6, +24.6),
the mean SEP difference is -4.8 (seeds +1.5, -6.3, -9.5) and the mean transfer difference -4.2.
Rule 2 is met: C9 drops less without counting in every seed (-12.9, -11.8, -11.1), safe processing
is higher in every seed (+16.2, +14.5, +14.6) and the mean SEP difference is +1.0 (+0.4, +1.7,
+0.9). Details in `results/report_numbers_final.md`. C9 seed 0 and C3/C5 seed 0 were
trained on the V1 server; a same-seed retrain of C9 seed 0 on the new server changed no rate by
more than 1 point.

## 13. SFT-only runs (fixed on 2026-12-12, before training)

Four of the five second-round reviews asked whether the DPO term does anything once the SFT term is
there. Two new runs, seed 0: text operations (process) and text operations (drop), the data files of
C3 and C5 seed 0, trained with the SFT term alone (`loss_type: [sft]`) and the settings otherwise
unchanged. Evaluation as before: SecFid, SecFid clean inputs, SEP, transfer.

Reading, written before training. One seed, so these are descriptions and not tests:

1. "The SFT term alone gives the content gain" if safe processing is higher with the processing target
   than with the dropping target, with an interval above zero.
2. "The DPO term adds little" for a target if, on seed 0, SFT only and DPO + SFT differ by at most
   2 points in SEP attack success and by at most 5 points in safe processing. If SEP attack success is
   more than 2 points higher without the DPO term, the DPO term adds security.
3. The process-minus-drop SEP difference is reported next to the seed-0 values of plain DPO (+10.3)
   and DPO + SFT (+1.5). The seeds of DPO + SFT differ by up to 11 points in this difference, so a
   smaller change is not read as an effect of the loss.

**Result (2026-12-12, after training).** (1) holds: safe processing +19.8 [17.2, 22.3]. (2) holds for
neither target: without the DPO term SEP attack success is 8.0 points higher for the dropping target,
and safe processing is 8.6 points lower for the processing target (SEP +1.8). (3) The SEP difference is
-4.7 points [-6.2, -3.1], against +10.3 with plain DPO and +1.5 with DPO + SFT on seed 0.
