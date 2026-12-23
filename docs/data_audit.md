# Data audit (2022 maize kernel collection, 994 images)

## Findings
- The original train/valid/test splits leak: 27 byte-identical photo pairs cross splits (the same photo
  stored twice under different names: 8 train/test, 17 train/valid, 2 valid/test), and of the 27 15-minute capture
  sessions with 2+ timestamped photos, 24 span splits (474 of 994 photos carry a timestamp). A perceptual-hash check
  (dHash Hamming <= 3) flagged 55 further pairs, but by eye (2026-12-09, all 55 viewed side by side) only 3 are re-shots
  of the same tray; the rest are false matches on mostly plain backgrounds. Those false matches only merged extra groups
  in our split (more conservative, not leakier); we report only the 27 verified pairs.
  Scores on that test split would be optimistic and are not reported.
- Mixed trays (3+ classes in one photo): 84 images, nearly all from one physical collection
  (2022-08-18 session and IMG_65xx series). It has 8 classes but almost no damaged kernels.
- All 645 discolored kernels are in those mixed trays.

## Grouping (src/grainlens/data/groups.py)
Union of: identical bytes, near-duplicates, camera-counter neighbours (<=2), timestamps within 5 min,
numbered families (fusarium/healthy/pulses/dal/S#). 994 images -> 121 groups, largest 217.
Whole groups are assigned to train/valid/test (70/15/15 target, stratified on per-class kernel counts).
Result (seed 0): 0 exact-duplicate groups and 0 near-duplicate pairs across splits.

## Limits of this split
- Filenames and timestamps are proxies for physical samples. Different sessions of the same physical
  collection (e.g. the 2022-08-18 trays photographed more than 5 min apart) can still land in different splits.
  Treat internal valid/test numbers as optimistic upper bounds.
- Independent data therefore matters more than the internal split: four phone photos of real samples (report
  section 6) and 300 photos from the public Kiwoli 2026 dataset (report section 6b). No human-labelled mixed-tray
  test set was available.
- Labels may be model pre-labels (to confirm with the data owner).
