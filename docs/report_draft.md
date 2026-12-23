# GrainLens: one-photo maize quality grading (DRAFT 2026-11-17)

Authors: Vikash Agarwal, Bhargavi Priyasha Kumar. NYU CSCI-GA 2271, Fall 2026. Agent Track, Application/Demo format.

Status markers: **[PENDING]** = waiting on a result we do not have yet; **[CHECK]** = a number or claim to re-verify before submission.
Every number below comes from a file in `reports/`, `docs/` or `data/`; file names are given so it can be re-checked.

## 1. Summary
GrainLens takes one photo of a maize sample, detects and classifies every kernel, counts the refractions
(foreign matter, damaged, discolored, shriveled+immature, weevilled, broken) and compares them with grade limits.
It is built from scratch for this course and builds on a team member's earlier maize-grading work. This report is mostly
about verification: how far the numbers can be trusted, where they cannot, and what the app does when it is unsure.

Main findings (details in sections 5 to 8):
1. The dataset's original train/valid/test split leaks (27 identical photos and 24 of 27 capture sessions across splits), so we rebuilt the split by
   physical sample and report only on that. Scores on the leaky split would be optimistic; we did not score it. The
   grouped split is still optimistic (section 3).
2. Three seeds of the same model differ by about as much as different configurations do (test mAP50 0.735 +/- 0.021),
   so single-run comparisons are not trustworthy (section 5).
3. The model is reliable on foreign matter, broken and healthy kernels and weak on immature, weevilled and discolored
   (recall 0.38 to 0.64 on test), which are the refractions where near-limit verdicts are decided (section 5).
4. On four independent phone photos of real samples the PASS/FAIL verdict changes with the confidence floor on every plate.
   A floor that looked fine on the held-out split was wrong on the plates, so the app now returns REVIEW when the
   verdict is not stable (sections 6 and 7).
5. Two training variants (augmentation; wider scale range) were tried to close the domain gap. Neither improved the verdicts: augmentation
   raised test mAP50 but not verdict accuracy, and the scale variant was worse on validation. A two-stage classifier was built but
   not run. A third variant, adding 1,000 photos from an external dataset to training, made verdicts worse and was not
   adopted (section 9b).

## 2. Scope and what was asked
- Maize is the full project. Mixed-class trays are in the held-out evaluation. Splits are by physical sample or batch.
- Instructor checks: weight-model bias near thresholds (section 8; we have no scale, so this is a sensitivity analysis
  and not a measurement), and whether external labels fit the task (section 6b: the only usable external dataset, Kiwoli 2026, fits our task only at the
  healthy/unhealthy level).
- Grade standards: FAQ/FCI limits are the primary mode (`configs/faq_limits.yaml`). IS 16518:2018 Table 1 is a second
  mode (`configs/is16518_limits.yaml`, read from the public BIS PDF). Percentages are count shares, a proxy for the
  by-weight limits, except weevilled, which both documents define by count.

## 3. Data and audit (`docs/data_audit.md`)
- 994 images, 36,815 annotations, 9 classes (healthy 15,631; FM 5,066; shriveled 3,662; fungus 3,514; broken 2,537;
  immature 2,069; damage 2,068; weeveled 1,623; discolored 645). Median image 3120x4032.
- The original splits leak: 27 byte-identical photo pairs cross splits (the same photo
  stored twice under different names: 8 train/test, 17 train/valid, 2 valid/test), and of the 27 15-minute capture
  sessions with 2+ timestamped photos, 24 span splits (474 of 994 photos carry a timestamp). A perceptual-hash check
  (dHash Hamming <= 3) flagged 55 further pairs, but by eye (2026-12-09, all 55 viewed side by side) only 3 are re-shots
  of the same tray; the rest are false matches on mostly plain backgrounds. Those false matches only merged extra groups
  in our split (more conservative, not leakier); we report only the 27 verified pairs.
  We do not report scores on that split, but we measured how much it inflates them
  (`docs/leak_check_plan.md`, plan fixed before the runs): the same recipe trained on the original split and scored on its
  original test split (81 labelled trays) gives mAP50 0.940 / 0.940 and verdict agreement 1.000 / 0.975 for seeds 0 / 1
  (false-fail 0.000 / 0.074), against 0.758 / 0.718, 0.968 / 0.944 and 0.075 / 0.113 for the same seeds on our grouped
  split (125 trays). Seed 2 (resubmitted after the cluster cancelled it): mAP50 0.941, agreement 0.988, false-fail 0.037 (grouped: 0.729, 0.952, 0.113). Means over 3 seeds: mAP50 0.940 +/- 0.001 vs 0.735 +/- 0.021 (gap 0.205); agreement 0.988 +/- 0.013 vs 0.955 +/- 0.012. The leaky split would have
  reported an mAP50 about 0.2 higher and near-perfect verdicts. The two test sets contain different photos, so part of
  the gap may be difficulty, but 88 of the 99 original test photos come from a physical sample that is also in the
  original training split, so leakage is the main explanation.
- 84 images are mixed trays (3+ classes), nearly all from one collection (2022-08-18 session and IMG_65xx series).
  All 645 discolored kernels are in those trays.
- New grouping (`src/grainlens/data/groups.py`): identical bytes, near-duplicates, camera-counter neighbours, timestamps
  within 5 minutes and numbered families are merged: 994 images become 121 groups (largest 217). Whole groups go to
  train/valid/test (70/15/15 target, stratified on kernel counts). Seed 0 has 0 exact duplicates and 0 near-duplicate
  pairs across splits.
- Limit: filenames and timestamps stand in for physical samples. Different sessions of one physical collection can still
  land in different splits, so internal valid/test numbers are optimistic upper bounds.
- The labeling guide for the original data was lost.
  Class definitions here come from the FAQ and IS 16518 wording, not from the original labelers.

## 4. Method
- Detector: YOLO11-large at 1280 px (ultralytics, AGPL-3.0), 3 seeds; also 960 px and a small model as ablations.
- Evaluation: pycocotools with `maxDets=[1,10,1000]` (the default of 100 would cap trays with several hundred kernels),
  class-agnostic merging of overlapping boxes, bootstrap confidence intervals. Our corrected mAP50 is 0.812 on valid for
  seed 0 against 0.836 from ultralytics' own validator. We tested whether the NMS IoU setting explains this gap
  (0.6 in `predict.py`, 0.7 in the validator): re-scoring seeds 0 and 1 on valid and test at 0.7 changed mAP50 by at
  most 0.001 (seed 2 valid timed out on the cluster and was not rerun), so it does not. The gap stays unexplained; the
  likely cause is that ultralytics computes AP with its own matching, batching and letterboxing rather than pycocotools,
  which we did not test. We report the pycocotools numbers throughout, and the gap does not affect the comparison
  between variants, which all use the same scorer.
- Grading (`src/grainlens/grading/faq.py`): percent = refraction count / kernels (FM against kernels + FM), rounded half-up
  to one decimal, inclusive limit, overall FAIL if any graded refraction fails. Fungus counts toward damaged
  (IS 16518 cl. 3.4) and raises a separate mould warning (cl. 4.1(c)); an earlier "fungus = nil" rule is kept as a variant
  and changed no verdict on any labeled tray (`scripts/fungus_rule_effect.py`).
- REVIEW state (`src/grainlens/infer/review.py`): grade once trusting every detection >= 0.25 and once trusting only
  detections >= 0.7. If the pass/fail result or the failing refractions differ, the output is REVIEW. For several seeds,
  a defect counts only if more than half of the models agree. The IS 16518 grade gets the same stability check.

## 5. Results on the grouped split (`reports/model_comparison.md`)
Test split: 125 trays (72 FAIL, 53 PASS); only 9 are near a limit (7 under the first grading code, which kept fungus as its own refraction; verdict agreement, false-fail and missed-fail means are identical under both). Valid: 111 trays (76 FAIL, 35 PASS), 16 near a limit.

| yolo11l 1280, 3 seeds | mAP50 | mAP50-95 | tray verdict agreement | false fail | missed fail |
|---|---|---|---|---|---|
| valid | 0.784 +/- 0.025 | 0.554 +/- 0.023 | 0.970 +/- 0.021 | 0.095 +/- 0.066 | 0.000 |
| test | 0.735 +/- 0.021 | 0.540 +/- 0.016 | 0.955 +/- 0.012 | 0.100 +/- 0.022 | 0.005 +/- 0.008 |

- Seed spread (mAP50 0.718 to 0.758 on test) is as large as the gaps between configurations; the shipped model
  (`yolo11l_1280_s0`) was fixed before the test numbers were read.
- Zero missed fails out of 76 valid FAIL trays only bounds the missed-fail rate to about 4% (rule of three).
- Confusion (`reports/confusion_report.txt`, 3 seeds summed). Test recall per class: FM 0.97, broken 0.94, healthy 0.92,
  fungus 0.86, damage 0.76, shriveled 0.71, weeveled 0.64, immature 0.39, discolored 0.38.
  * Immature is mostly mistaken for shriveled; with the two merged, as the grade does, recall is 0.79 (test) to 0.87 (valid).
  * Weevilled is confused with healthy and fungus/damage (recall 0.50 valid, 0.64 test); discolored with healthy and
    fungus (0.50 valid, 0.38 test). These are the weak refractions.
  * All 348 test shriveled-to-damage confusions come from one group of three photos: test results hinge on a few collections.
  * About 140 to 160 unmatched FM predictions per split are probably real husk bits that were never labeled.

## 6. Phone-photo plate check (`reports/plate_check.md`)
Four distinct phone photos (blue tray, black tray, two on white paper; 1080 to 2400 px wide) that were not used for
training, validation or test. The 62 downloaded plate files contain repeats (about 35 distinct photos); only four
distinct photos were evaluated, so the repeats do not enter any number here.
- Reference counts were made by an AI agent (Claude) by eye from tiled crops, blind to the model, timestamps logged in
  `data/plate_counts/counts_log.txt`. They are not human ground truth. No human count was done: one was
  planned, and nobody on the team could do it in time.
- The model counts 7 to 12% fewer kernels than the reference (consistent under-count); totals carry about +/-8% counting error.
- Domain shift is visible: training photos are mostly ~12 MP camera photos (median 3120x4032), plates are smaller phone
  photos with different backgrounds and an orange hue.
- Model-flagged immature is about 27 to 54 kernels per plate against a handful of small pale kernels by eye, and
  weevilled flags on low-confidence boxes mostly look like ordinary kernels. This suggests over-calling on
  out-of-distribution plates. It is a hypothesis, not a measured rate.
- Foreign matter by piece count fails on all four plates; FM pieces are light, so a count share overstates the weight share.

## 6b. Independent external check (`reports/external_kiwoli.md`)
To get one measurement on photos that share nothing with our data, we used the Kiwoli (2026) white-maize dataset
(Harvard Dataverse, doi:10.7910/DVN/IWAUTS; 5,143 phone photos, expert per-kernel labels Healthy/Unhealthy; CC BY 4.0
per its LICENSE.txt, while the Dataverse page shows CC0 1.0, so we follow CC BY 4.0). The labels only fit our task at the
binary level, so the check is binary: our eight defect classes map to Unhealthy, foreign-matter predictions are dropped.
The plan (`docs/external_kiwoli_plan.md`) was written before inference: frozen seed 0 model, the app's settings, a random
sample of 300 of the 1,149 images with at least 5 labelled kernels (seed 20261203), one run. Images were downscaled to
2,560 px on the long side before inference (the model sees 1,280 px), to move them; the originals are unchanged.

- Seed 0 (the demo model): kernel recall 0.725 [0.694, 0.756], precision 0.996 [0.993, 0.999] (2,502 labelled
  kernels). It found no kernel at all in 11 of the 300 images; by eye these are large, isolated white kernels.
  On the 1,813 matched kernels: agreement 0.749 [0.724, 0.775], sensitivity for Unhealthy 0.617 [0.546, 0.680],
  specificity 0.837 [0.797, 0.874], Cohen's kappa 0.465 [0.405, 0.519]. The unhealthy share per image differs from the
  labels by 0.272 on average [0.244, 0.298].
- All three baseline seeds (scored on the cluster; seed 0 reproduces the numbers above):

  | seed | kernel recall | healthy/unhealthy agreement | sensitivity for Unhealthy |
  |---|---|---|---|
  | 0 | 0.725 | 0.749 | 0.617 |
  | 1 | 0.736 | 0.746 | 0.623 |
  | 2 | 0.908 | 0.703 | 0.521 |

Reading: on a different maize type, background, camera and distance, the detector still separates healthy from unhealthy
kernels better than chance, but it misses 4 to 5 in 10 unhealthy kernels, and how many kernels it finds at all depends
strongly on the training seed (73% to 91%) although the seeds score alike on our own split. Seed 2 finds more kernels but
catches fewer unhealthy ones. Behaviour on unfamiliar photos is therefore not pinned down by our validation numbers. This supports the
limits we state for the plates (domain shift) and the REVIEW design, and it is not a grading result: the dataset has no
defect sub-classes, no trays and no weights, and its "Unhealthy" is not defined the same way as our classes.

## 7. The confidence-floor finding
An earlier version of the pipeline counted low-confidence detections as healthy. On the grouped valid split a floor of 0.6 to 0.7 lowered
false fails (0.057 to 0.029 at 0.6, 0 at 0.7) without missed fails, which looked like a free improvement. But missed
fails rise to 7.9% at 0.8 and 85.5% at 0.9, so the cliff sits just above the earlier value, and on the four plates the
verdict changes with the floor on every plate (all four FAIL at floor 0; with the earlier rule applied to every class, including foreign matter, two plates PASS at 0.7, partly because low-confidence foreign-matter pieces are also relabeled healthy).
A fixed floor is fragile. The app therefore reports PASS or FAIL only when the answer survives both views and says REVIEW
otherwise; on the four plates the REVIEW rule fires on all four. This is a design response to evidence, not a claim of accuracy.

## 8. Weight-bias sensitivity (`reports/weight_sensitivity.md`)
We have no scale and no defective maize, so per-defect kernel weights could not be measured. We sweep a weight factor
(healthy = 1.0) from 0.3 to 1.5 for each defect class on 2,000 virtual trays and report where verdicts flip.
Sourcing: weevilled is partly supported (one lab study with two varieties: sample weight loss about two thirds of the
infested share, a weight factor near 0.33; Rashid et al. 2021, Pak. J. Agri. Sci. 58:1169). For damaged, discolored,
shriveled and immature we found no source; those factors are assumptions and the sweep shows how much they matter.
This does not replace measured weights.

## 9. Augmentation, scale and two-stage classifier
- Variant `yolo11l_1280_aug1` (hue/saturation/value jitter, vertical flip, rotation 15 degrees, mixup 0.1), 3 seeds, 100 epochs,
  compared with the baseline on the same grouped split (mean +/- SD over 3 seeds; Welch t-test with n=3, indicative only):

  | | baseline | augmented | change |
  |---|---|---|---|
  | valid mAP50 | 0.784 +/- 0.025 | 0.794 +/- 0.003 | +0.010 (p about 0.6) |
  | test mAP50 | 0.735 +/- 0.021 | 0.776 +/- 0.011 | +0.041 (p about 0.06) |
  | valid mAP50-95 | 0.554 +/- 0.023 | 0.537 +/- 0.007 | -0.017 |
  | test mAP50-95 | 0.540 +/- 0.016 | 0.503 +/- 0.023 | -0.037 |

  * Looser boxes: mAP50 rises while mAP50-95 falls, so the model finds the right kernels but places boxes less tightly
    (rotation and mixup are the likely cause; not isolated).
  * Test per-class AP50 gains are concentrated in damage (0.692 to 0.904) and shriveled (0.648 to 0.763), the pair behind the
    one group of three photos noted in section 5, so the test gain may reflect one collection. Weevilled improves on both
    splits (valid 0.638 to 0.759, test 0.717 to 0.777). Immature (valid 0.474 to 0.433, test 0.397 to 0.400) and discolored (valid 0.544 to 0.520, test 0.451 to 0.429) do not improve.
  * Seed-to-seed spread shrinks a lot (valid mAP50 SD 0.003 against 0.025).
  * Four plates: kernel counts stay about 10% below the reference (0.89 to 0.90 of it, same as baseline) and the immature
    over-call does not go away (per-plate means about 16 to 83 kernels, no consistent drop; one plate ranges from 37 to 117
    between seeds). The 3-seed consensus verdict is stable on 2 of 4 plates, against 1 of 4 for the baseline.
  * Tray-level grading, like for like (baseline re-scored with the current code; seed 0 valid still on the earlier code, identical
    in every number except the near-limit count and the fungus row):

    | | baseline | augmented | change |
    |---|---|---|---|
    | valid verdict agreement | 0.970 +/- 0.021 | 0.973 +/- 0.018 | +0.003 |
    | valid false-fail | 0.095 +/- 0.066 | 0.086 +/- 0.057 | -0.009 |
    | test verdict agreement | 0.955 +/- 0.012 | 0.941 +/- 0.009 | -0.013 (p about 0.2) |
    | test false-fail | 0.100 +/- 0.022 | 0.138 +/- 0.022 | +0.038 (p about 0.1) |
    | test missed-fail | 0.005 +/- 0.008 | 0.000 | -0.005 (1 of 72 trays in one baseline seed) |

    Agreement on near-limit trays is 1.000 for every run. So the detection gain does not turn into better verdicts: valid is
    unchanged and test is, if anything, slightly worse (false fails rise), within what three seeds can show.
  * Decision rule set in advance (improve test mAP50 by more than the seed spread and do not worsen plate stability):
    met only marginally on detection (test mAP50 gain of 0.041 is about two baseline SDs, not seen on valid) and not at all on
    verdicts (false fails do not fall). Evidence is weak. Net: augmentation is not shown to help the thing the app reports.
- Variant `yolo11l_1280_scale1` (baseline plus ONE change: random zoom range widened from 0.5 to 0.9, i.e. 0.1x to 1.9x), 3 seeds,
  motivated by the missed close-up kernels and the ~10% undercount on plates. Results (mean +/- SD over 3 seeds, Welch t-test, indicative only):

  | valid | baseline | scale |
  |---|---|---|
  | mAP50 | 0.784 +/- 0.025 | 0.742 +/- 0.019 (p about 0.08) |
  | mAP50-95 | 0.554 +/- 0.023 | 0.517 +/- 0.012 |
  | verdict agreement | 0.970 +/- 0.021 | 0.934 +/- 0.019 |
  | false-fail | 0.095 +/- 0.066 | 0.200 +/- 0.050 (p about 0.1) |
  | **test** mAP50 | 0.735 +/- 0.021 | 0.694 +/- 0.037 (p about 0.2) |
  | test mAP50-95 | 0.540 +/- 0.016 | 0.513 +/- 0.025 |
  | test verdict agreement | 0.955 +/- 0.012 | 0.941 +/- 0.039 |
  | test false-fail | 0.100 +/- 0.022 | 0.138 +/- 0.093 |

  * Ultralytics' own validation score at the best epoch agrees (0.813 against 0.837 mean).
  * The drop is concentrated in fungus (valid AP50 0.66 to 0.71 against 0.80 to 0.90) and damage (0.60 to 0.72 against 0.78 to 0.94).
    Our guess is that shrinking kernels to as little as 0.1x loses the fine surface texture those classes depend on; not tested.
  * Test, all 3 seeds (seed 0 took four attempts: the first three evals were cancelled by the cluster, `CANCELLED by 0`, before or while a
    node started; the fourth completed): mAP50 0.667, 0.679, 0.736 against the baseline's 0.758, 0.718, 0.729. Seed 0 is the worst run
    (agreement 0.896, false-fail 0.245); seeds 1 and 2 are close to the baseline. Differences on test are within the seed spread.
  * Verdict: not adopted. Validation is clearly worse (all three seeds), test is lower on average and noisier, and nothing improves.
  * Not tested on the four plates.
- Two-stage (detect, then classify crops with a small classifier, optionally pretrained on GrainSet): code built and
  unit-tested, not run on real data. We gave the cluster time to the variants above and to 9b, and judged a late,
  unverified result worse than none.
- Decision rule decided in advance: keep a variant only if it improves test mAP50 by more than the seed spread AND does not
  worsen the plate verdict stability.

## 9b. Adding external photos to training
Plan fixed before training: `docs/kiwoli_finetune_plan.md`. Our training split plus 1,000 Kiwoli single-kernel photos
from 2024 (the external test images are all from February 2025, and training on that month would share capture sessions
with them). Kiwoli labels are Healthy/Unhealthy only; Unhealthy kernels took the frozen baseline's defect class where it
predicted one, else damage. In practice 623 of 642 Unhealthy kernels fell back to damage, so the added labels are
effectively "Unhealthy = damage". The added photos share people, maize type and setup with the external test, so the
external check is no longer fully independent for these runs.

Results (seeds 0 / 1 / 2, mean; baseline mean in brackets):

| measure | with external photos | mean | baseline mean |
|---|---|---|---|
| Kiwoli kernel recall | 0.885 / 0.745 / 0.775 | 0.802 | 0.790 |
| Kiwoli healthy/unhealthy agreement | 0.563 / 0.625 / 0.644 | 0.611 | 0.733 |
| Kiwoli sensitivity for Unhealthy | 0.778 / 0.732 / 0.649 | 0.720 | 0.587 |
| valid mAP50 | 0.707 / 0.726 / 0.742 | 0.725 | 0.784 |
| valid verdict agreement | 0.928 / 0.937 / 0.928 | 0.931 | 0.970 |
| valid false-fail rate | 0.229 / 0.200 / 0.229 | 0.219 | 0.095 |

Keep rule: recall +0.012 (needed +0.05), verdict agreement -0.039 (allowed -0.01), false-fail +0.124 (allowed +0.03),
mAP50 -0.059 (allowed -0.02). All four fail: **not adopted**. The model learned to call more kernels unhealthy: it catches
more Unhealthy Kiwoli kernels but agrees less with the healthy/unhealthy labels, and on our own valid trays it fails
about twice as many trays that should pass, consistent with the added "damage" labels (damaged has the tightest limit,
1.5%). Kernel recall on the external photos still varies strongly by seed (0.75 to 0.89). Test split (run once, after
the decision; seeds 0 / 1 / 2): mAP50 0.722 / 0.666 / 0.716 (mean 0.701, baseline 0.735), verdict agreement
0.840 / 0.864 / 0.872 (mean 0.859, baseline 0.955), false-fail rate 0.377 / 0.321 / 0.302 (mean 0.333, baseline 0.100):
about 18 of the 53 trays that should pass are failed, against about 5 for the baseline. It confirms the decision. Lesson: adding data with coarser labels than the task needs can hurt, even when it
targets the right weakness.

## 10. Limits
- Single physical-sample split; near-limit trays are few (9 on test), so near-threshold accuracy is not established.
- Plate reference is AI-assisted and covers four photos; immature, weevilled and discolored could not be judged reliably by eye.
- Count shares stand in for weight shares (except weevilled). IS 16518 grade covers only damaged, immature+shriveled
  and weevilled; foreign matter, moisture, admixture and toxins are not judged from a photo.
- The detector misses most kernels on close-ups (a lab image gave boxes on 4 of about 40); the app warns below 100 kernels.
- Labels may be model pre-labels (to confirm); the original labeling guide is lost.
- External data: only one independent dataset (Kiwoli 2026) was usable, and only for a binary healthy/unhealthy check
  (section 6b). GrainSet was not used (single-kernel images; conflicting license statements).

## 11. Disclosures
- AI-assisted labeling and counting: plate reference counts and plate audits were produced by Claude (an AI agent), blind
  to model output, and are not human ground truth. Code and analysis were written with Claude's help.
- Prior work: GrainLens builds on a team member's earlier maize-grading work; all code and experiments here are new,
  and the training images come from that earlier work's image collection.
- Licenses: ultralytics YOLO is AGPL-3.0.

## 12. Reproducing
`scripts/prepare_yolo.py`, `scripts/make_split.py`, `scripts/slurm/train.sbatch`, `scripts/slurm/eval.sbatch`,
`scripts/confusion.py`, `scripts/weight_sensitivity.py`; 43 unit tests (`pytest`). Demo: `app/gradio_app.py`.
