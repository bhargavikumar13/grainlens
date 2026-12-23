# Phone-photo plate check (4 distinct photos, AI-assisted reference, NOT ground truth)

**What this is.** `yolo11l_1280_s0` run on four phone-photo plates (plate-*) that were not used in training, validation or test.
Reference counts were made by the AI agent (Claude) by eye from tiled crops, blind to model output (timestamps in
`data/plate_counts/counts_log.txt`, counts in `counts_p*.csv`). They are not human ground truth and are not used to
claim accuracy on the subtle classes (immature, shriveled, discolored), which could not be judged reliably by eye.

**Caveats.** Four photos only. The 62 downloaded files are about 35 distinct photos (many near-identical copies);
three of the four plates here have copies elsewhere in the set, which were left out. Kernel totals carry roughly +/-8% counting error.

## Total counts (model detections >= 0.25 after class-agnostic merge, non-FM, vs agent kernels+broken)
| plate | background | agent kernels+broken | model non-FM | ratio |
|---|---|---|---|---|
| p1 233113-VJ3VH7 | blue tray | 311 | 289 | 0.93 |
| p2 230110-H7NB8B | black tray | 350 | 309 | 0.88 |
| pA 232345-CMYVUX | white paper | 305 | 270 | 0.89 |
| pC 194129-LY6C28 | white paper | 303 | 275 | 0.91 |

The model counts about 7-12% fewer kernels than the agent (consistent under-count; dense clumps and counting error both plausible).

## Verdict by confidence floor (see plate_grading.txt)
Verdicts change with the floor on every plate. At floor 0.0 all four plates FAIL. At 0.6, pC passes and at 0.7 p1 and pC pass.
The failures are driven by model-predicted immature (up to 21.5% on pA at floor 0.0), weevilled (1.0-2.5%) and, by count,
foreign matter (FM pieces are tiny by weight; a count share overstates it).

## Audit of model-flagged weevilled / damage / fungus detections (audit_*.jpg)
About 32 crops at confidence >= 0.25. By eye, roughly 5 look like real defects (crumbly or dark-patch kernels on pA and pC);
most low-confidence (0.3-0.6) flags on p1 and p2 look like ordinary kernels. The agent saw almost no clear weevil holes on p1 and p2
(a few possible pits on pA). Model-flagged immature is about 27-54 kernels per plate against a handful of small pale kernels seen by eye.
This suggests over-prediction of immature and weevilled on out-of-distribution plates (different phone, backgrounds, orange hue),
but with no human reference for these classes this is a hypothesis, not a measured rate.

## Conclusion for the report
- Do not claim near-limit accuracy from the in-distribution split alone; the plates show domain shift.
- The floor choice matters much more here than on the held-out test. A floor of 0.5 does not rescue these plates; 0.6-0.7 does for some,
  at the cost of hiding low-confidence true defects. Evidence is four photos with a subjective reference.
- A human count of immature/weevilled/discolored on these plates would settle it.
