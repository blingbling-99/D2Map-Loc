# Localization quality at fixed landmark budgets

[Back to evidence index](README.md)

**Updated 9 December 2026.** The qualified-pool indoor values below are checked against the uploaded [final report](sources/qualified_pool_20261209/FINAL_REPORT.md), [English facts](sources/qualified_pool_20261209/REBUTTAL_FACTS_EN.md), and [paired-statistics CSV](sources/qualified_pool_20261209/PAIRED_COMPARISONS.csv). Cambridge remains a separately reported follow-up whose source files are not deposited.

## What the comparisons show

The repaired-pool ablations support normalization and iterative updates with positive paired intervals. At 10k, D²'s strict-recall point estimate lies within 0.24 percentage points of both descriptor-space clustering baselines. The budget comparison identifies a 10k operating point with 99.259% secondary R@5 cm/5° and an explicit 2.682-point primary strict-recall tradeoff against Full20k. The separate Cambridge follow-up adds a lower median-TE result against seeding.

All primary contrasts, absolute values, secondary endpoints, and sensitivity settings remain available below. [Contribution and evidence guide](CONTRIBUTION_AND_EVIDENCE.md).

## 1. Repaired-pool 7-Scenes primary endpoint

The evaluation contains 140 complete scene/arm units and 340,000 newly solved records. Each arm covers the same 17,000 official queries. The primary endpoint is query-micro R@1 cm/1°. For randomized methods, compute each metric separately for seeds 0, 1, and 2 and then average the metrics.

| D² minus comparator | Estimate [paired 95% interval], pp |
|---|---:|
| D²10k − seeding10k | −0.139 [−0.722, +0.441] |
| D²10k − Lloyd10k | −0.239 [−0.857, +0.384] |
| D²10k − Random10k | +0.214 [−0.594, +1.024] |
| D²10k − Full20k | −2.682 [−3.471, −1.917] |
| D²5k − seeding5k | −0.010 [−1.094, +1.092] |
| D²5k − Random5k | +1.271 [−0.100, +2.659] |
| D²10k − NoNorm10k | +8.694 [+6.988, +10.459] |
| D²10k − OneShot10k | +1.471 [+0.482, +2.482] |

The two positive component comparisons substantiate the design choices. The clustering comparisons quantify small observed point-estimate gaps with their conditional uncertainty, and the Full20k comparison specifies the strict-recall cost of the smaller budget. The [statistical conventions](METHODS_AND_STATISTICS.md) distinguish these comparisons from a formal equivalence or noninferiority test.

### Absolute values and denominators

These absolute values are transcribed at the precision supplied in the final report. Pairwise differences come from the full-precision CSV and need not equal subtraction of the displayed rounded values.

| Method | R@1 / R@5, % | Mean / median TE, cm | Mean / median RE, degrees |
|---|---:|---:|---:|
| Full20k | 61.082 / 99.259 | 1.091 / 0.840 | 0.298 / 0.203 |
| D²10k | 58.400 / 99.259 | 1.140 / 0.876 | 0.307 / 0.207 |
| Seeding10k | 58.539 / 99.163 | 1.188 / 0.877 | 0.323 / 0.211 |
| Lloyd10k | 58.639 / 99.180 | 1.170 / 0.879 | 0.318 / 0.210 |
| Random10k | 58.186 / 99.027 | 1.295 / 0.884 | 0.351 / 0.215 |
| D²5k | 54.900 / 98.935 | 1.752 / 0.932 | 0.404 / 0.218 |
| Seeding5k | 54.910 / 98.984 | 1.750 / 0.928 | 0.433 / 0.222 |
| Random5k | 53.629 / 98.878 | 2.205 / 0.948 | 0.553 / 0.233 |
| NoNorm10k | 49.706 / 97.459 | 10.033 / 1.005 | 1.369 / 0.264 |
| OneShot10k | 56.929 / 98.941 | 1.352 / 0.901 | 0.356 / 0.219 |

The report records **17,000 valid / 0 invalid final poses for every arm**. Seed-based counts and error summaries are calculated per seed before averaging. Invalid poses remain failures in recall and invalid-rate denominators; TE, RE, and their tails condition on valid poses. Numerical validity does not imply accurate localization. The [absolute-metric CSV](summaries/absolute_metrics.csv) also includes the report's translation-error tails.

### Secondary endpoints

The [secondary-result CSV](summaries/qualified_pool_secondary_results.csv) includes all remaining micro endpoints under the frozen 50-frame scheme. It is a direct extraction from the uploaded source, not a new bootstrap computation.

Selected measurements complementing the strict-recall endpoint:

| Difference | Endpoint | Estimate [95% interval] |
|---|---|---:|
| D²5k − seeding5k | Mean TE, cm | +0.0021 [−0.5398, +0.5194] |
| D²5k − Random5k | Mean TE, cm | −0.4527 [−1.3489, +0.1317] |
| D²10k − seeding10k | Median RE, degrees | −0.003813 [−0.006749, −0.000642] |
| D²10k − Random10k | R@5 cm/5°, pp | +0.2314 [+0.0706, +0.4118] |

These repaired-pool estimates update the earlier 5k error analysis: the mean-TE intervals now span zero, while the displayed 10k median-RE and R@5 comparisons provide secondary support. The primary strict-recall analysis remains the main endpoint. Statistical interpretation across multiple endpoints and the source-specific availability of the catastrophic-rate threshold are documented in [methods and statistics](METHODS_AND_STATISTICS.md).

### Block-length sensitivity

All 25/50/100-frame strict-recall intervals are in [the sensitivity table](summaries/qualified_pool_block_sensitivity.csv). Seven of the eight primary contrasts retain the same zero-crossing conclusion at all three lengths. D²5k minus Random5k is the exception:

| Block length | Strict-recall difference [95% interval], pp |
|---|---:|
| 25 | +1.271 [+0.098, +2.480] |
| **50, frozen main setting** | **+1.271 [−0.100, +2.659]** |
| 100 | +1.271 [−0.249, +2.741] |

The frozen 50-frame setting remains the main result; the alternative block lengths document its sensitivity.

## 2. Candidate repair and historical comparisons

The repair replaced 1,640 candidate slots and preserved 138,360 byte-for-byte according to the uploaded reports. This follow-up was conducted after historical results had been inspected. It measures the combined effect of replacement candidates, changed initialization where applicable, and changed selection trajectories; it is not an isolated zero-descriptor intervention.

The report's eight difference-in-differences intervals all span zero. The [repair-effect summary](summaries/qualified_pool_repair_effects.csv) preserves them. Its point estimates were cross-checked by subtracting the historical and repaired contrasts in the uploaded CSV. The change intervals are transcribed from the reports: the separate difference-in-differences CSV and underlying query records have not been deposited, so those intervals were not independently recomputed. Crossing zero does not prove that the repair had no effect.

Earlier retained-pool results remain in [historical paired comparisons](summaries/historical_retained_pool_paired_results.csv) and [historical absolute metrics](summaries/historical_retained_pool_absolute_metrics.csv), with their original scope. The deposited full CSV also contains both historical and repaired versions.

## 3. Cambridge: repaired four-scene follow-up

The scope is KingsCollege (343 queries), ShopFacade (103), StMarysChurch (530), and OldHospital (182): 1,158 official queries. This evaluation is unchanged by the indoor repair.

For the displayed translation endpoint, compute each scene/seed median, average the three seed metrics for stochastic baselines, then weight the four scenes equally.

| Method | 10k scene-averaged median TE |
|---|---:|
| D² | 8.475 cm |
| Seeding | 8.654 cm |
| Lloyd representatives | 8.594 cm |

| Difference | Each method's valid queries, cm [95% interval] |
|---|---:|
| D² − seeding | −0.178 [−0.324, −0.065] |
| D² − Lloyd representatives | −0.118 [−0.268, +0.023] |
| Seeding − Lloyd representatives | +0.060 [−0.042, +0.156] |

On the 1,128-query intersection of D² and all three seeds of both baselines, D² minus seeding is −0.165 [−0.327, −0.045] cm and D² minus Lloyd is −0.106 [−0.262, +0.035] cm. The 30 queries outside that intersection are all in StMarysChurch; all 1,158 remain in recall and failure denominators. Leaving out any one scene preserved negative point estimates for both comparisons; that is a sensitivity check, not an independent replication or a win in every individual scene.

Cambridge Lloyd seeds had 12, 10, and 9 invalid poses. The earlier 322-invalid-output total belongs to the separate 80-cell Cambridge matrix, not a single pairwise comparison or the later Lloyd cells.

## 4. Source access and measurement scope

The three uploaded indoor files are preserved unchanged and cross-checked for report/statistic consistency. The [source register](SOURCES.md) specifies file availability and the checks performed. Historical construction measurements retain their original input scope; [costs](COSTS.md) reports their measurement boundaries alongside the separately measured online timing.
