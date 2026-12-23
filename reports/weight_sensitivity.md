# Weight-bias sensitivity (assumption sweep, not a measurement)

No per-defect kernel weights were measured. Weight factors are relative to a healthy kernel (1.0) and are
swept over a wide range (0.3 to 1.5). Source status of that range:

- weevilled: partly supported. One lab infestation study (two varieties) reports sample weight loss of about two thirds of
  the infested share (26.12% loss at 39.01% infestation; 16.88% at 25.80%; Rashid et al. 2021, Pak. J. Agri. Sci.
  58:1169). That is about 0.65 to 0.67 of an infested kernel's weight lost, i.e. a weight factor near 0.33,
  the bottom of the swept range. Stored-grain lab data on one set of varieties, not the visual weevilled class.
- damaged, discolored, shriveled, immature: NO source found. Factors for these classes are assumptions.
  The wide range exists to show how much the verdict depends on them, not to claim a value.

Virtual trays: 2000 x 300 kernels, defect shares drawn uniformly in [0, 2 x limit] per refraction (seed 0). Count-based pass rate: 7.2%.

## Where a verdict flips: count share at which the mass share reaches the limit

| refraction | limit % | weight factor | critical count % | shift (pts) |
|---|---|---|---|---|
| foreign_matter | 1.0 | 0.5 | 1.98 | +0.98 |
| foreign_matter | 1.0 | 0.7 | 1.42 | +0.42 |
| foreign_matter | 1.0 | 1.0 | 1.0 | +0.0 |
| foreign_matter | 1.0 | 1.3 | 0.77 | -0.23 |
| damaged | 1.5 | 0.5 | 2.96 | +1.46 |
| damaged | 1.5 | 0.7 | 2.13 | +0.63 |
| damaged | 1.5 | 1.0 | 1.5 | +0.0 |
| damaged | 1.5 | 1.3 | 1.16 | -0.34 |
| discolored | 4.5 | 0.5 | 8.61 | +4.11 |
| discolored | 4.5 | 0.7 | 6.31 | +1.81 |
| discolored | 4.5 | 1.0 | 4.5 | +0.0 |
| discolored | 4.5 | 1.3 | 3.5 | -1.0 |
| shriveled_immature | 3.0 | 0.5 | 5.83 | +2.83 |
| shriveled_immature | 3.0 | 0.7 | 4.23 | +1.23 |
| shriveled_immature | 3.0 | 1.0 | 3.0 | +0.0 |
| shriveled_immature | 3.0 | 1.3 | 2.32 | -0.68 |
| weevilled | 1.0 | 0.5 | 1.98 | +0.98 |
| weevilled | 1.0 | 0.7 | 1.42 | +0.42 |
| weevilled | 1.0 | 1.0 | 1.0 | +0.0 |
| weevilled | 1.0 | 1.3 | 0.77 | -0.23 |

## Share of virtual trays whose verdict flips when ONE class's weight changes

Overall verdict = worst parameter, so a flip in one refraction is hidden whenever another refraction
also fails. Virtual trays are drawn around every limit at once, so most fail somewhere regardless
(the overall rows understate exposure); the per-refraction table below is the cleaner view.

| class | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 | 1.0 | 1.1 | 1.2 | 1.3 | 1.5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| damage | 4.5% | 4.0% | 2.9% | 2.1% | 1.5% | 1.3% | 0.2% | 0.0% | 0.0% | 0.1% | 0.3% | 0.9% |
| discolored | 6.2% | 6.6% | 7.1% | 4.7% | 2.9% | 1.5% | 0.9% | 0.0% | 0.4% | 0.9% | 1.6% | 2.1% |
| shriveled | 3.2% | 2.4% | 2.0% | 1.6% | 1.1% | 0.7% | 0.0% | 0.0% | 0.6% | 0.9% | 1.2% | 1.4% |
| immature | 3.1% | 2.6% | 1.9% | 1.2% | 0.9% | 0.2% | 0.0% | 0.0% | 0.6% | 0.8% | 1.1% | 1.2% |
| weeveled | 5.9% | 5.9% | 5.9% | 4.5% | 2.4% | 0.0% | 0.0% | 0.0% | 1.8% | 1.8% | 1.8% | 1.8% |

## Same sweep, flips of the affected refraction's own pass/fail

| class | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 | 1.0 | 1.1 | 1.2 | 1.3 | 1.5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| damage | 30.3% | 25.1% | 20.0% | 15.3% | 9.8% | 8.4% | 2.1% | 0.0% | 0.0% | 0.7% | 3.4% | 7.5% |
| discolored | 50.8% | 50.8% | 49.2% | 34.4% | 22.7% | 11.1% | 6.8% | 0.0% | 4.3% | 8.3% | 11.2% | 15.1% |
| shriveled | 25.1% | 20.4% | 16.4% | 11.5% | 7.7% | 4.1% | 0.0% | 0.0% | 4.5% | 5.7% | 8.3% | 11.2% |
| immature | 25.1% | 20.0% | 16.6% | 11.2% | 7.4% | 3.0% | 0.1% | 0.0% | 4.6% | 5.5% | 8.1% | 10.2% |
| weeveled | 41.1% | 41.1% | 41.1% | 31.4% | 16.6% | 0.0% | 0.0% | 0.0% | 16.8% | 16.8% | 16.8% | 16.8% |
