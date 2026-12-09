# Reported localization results

[Back to evidence index](README.md)

**Updated 9 December 2026. Source level: author-reported aggregates; underlying experiment files are not deposited.** Results below distinguish the latest repaired seven-scene candidate pools from historical retained pools and the separate Cambridge follow-up.

## 1. Latest 7-Scenes candidate-repair run

According to the authors' completion report, all 140 scheduled cells finished, yielding 340,000 newly solved records. Old-pose reuse, missing/duplicate/extra queries, and execution exceptions were each zero. Solving finished at 10:52 and archival statistics at 10:53 on 9 December 2026 (Asia/Shanghai).

The report did not provide the invalid-final-pose count or pointwise repair classification. An absence of execution exceptions must not be interpreted as zero invalid or inaccurate poses.

Each displayed budget covers all 17,000 official queries. For seeding, compute each seed's metric independently, then average the three fixed seed metrics.

| Budget | D² R@1 cm/1° | Seeding R@1 cm/1° | D² − seeding [95% paired interval], pp |
|---|---:|---:|---:|
| 10k | 58.400% | 58.539% | −0.139 [−0.722, +0.441] |
| 5k | 54.900% | 54.910% | −0.010 [−1.094, +1.092] |

Neither comparison establishes strict-recall superiority. A point estimate close to zero is not an equivalence or noninferiority test.

### Other completed arms: numerical results pending transfer

The previously frozen three-layer schedule included:

- 10k main comparisons: Full20k, D², three Random seeds, three seeding seeds, and three Lloyd representative seeds;
- 5k comparisons: D², three Random seeds, and three seeding seeds;
- component comparisons: NoNorm10k and OneShot10k.

The supplied report states that all three layers completed. The new Lloyd, Full20k, Random, component, TE/RE, failure-rate, and repair-effect estimates are not included in the received summary. This is an **availability gap in the public evidence**, not an unfinished experiment claim.

### Historical indoor measurements

Earlier indoor localization values remain accessible in:

- [historical paired comparisons](summaries/historical_retained_pool_paired_results.csv);
- [historical absolute metrics](summaries/historical_retained_pool_absolute_metrics.csv);
- [the 8 December snapshot](https://github.com/blingbling-99/D2Map-Loc/blob/e66bdf6f8d088defaf3e6c22aaf51e55b6e42714/rebuttal/RESULTS.md).

For example, the old 10k D²-versus-Lloyd difference of −0.049 pp [−0.651, +0.571] belongs to the earlier retained pools. It is not an estimate for the newly repaired pools. No historical Lloyd value is paired with the new D² absolute recall.

The new 10k and 5k comparisons reach the same qualitative conclusion about superiority, but that does not establish that the repair itself had no effect. A paired difference-in-differences interval requires the corresponding sealed analysis.

## 2. Cambridge: repaired four-scene follow-up

The scope is KingsCollege (343 queries), ShopFacade (103), StMarysChurch (530), and OldHospital (182): 1,158 official queries. This outdoor evaluation is unchanged by the new indoor run.

The endpoint is the equal-scene average of each scene's median TE, computing each seed's metric before seed averaging. The primary TE analysis uses each method's valid poses; recall and failure rates keep all official queries.

| Method | 10k scene-averaged median TE |
|---|---:|
| D² | 8.475 cm |
| k-means++ seeding | 8.654 cm |
| Lloyd representatives | 8.594 cm |

| Difference | Estimate [95% paired interval], cm |
|---|---:|
| D² − seeding | −0.178 [−0.324, −0.065] |
| D² − Lloyd representatives | −0.118 [−0.268, +0.023] |
| Seeding − Lloyd representatives | +0.060 [−0.042, +0.156] |

Differences are transcribed from reported paired statistics, not recomputed from rounded absolute values. D²'s reported 0.178 cm advantage over seeding equals 1.78 mm. The Lloyd comparison remains inconclusive on this endpoint.

### Denominator sensitivity

The intersection of D² and all three seeds of both clustering baselines contains 1,128 queries. The 30 omitted from this TE sensitivity analysis all belong to StMarysChurch; they remain in full recall and failure denominators.

| D² minus comparator | Each method's valid queries | Common-valid queries |
|---|---:|---:|
| Seeding | −0.178 [−0.324, −0.065] cm | −0.165 [−0.327, −0.045] cm |
| Lloyd representatives | −0.118 [−0.268, +0.023] cm | −0.106 [−0.262, +0.035] cm |

Leaving out any one scene preserved negative point estimates for both comparisons. This is a sensitivity check on the same data; it neither implies a win in each individual scene nor supplies independent replications.

The reported Lloyd study added 54,474 records across 21 indoor and 12 outdoor cells before the final indoor repair. Cambridge Lloyd seeds had 12, 10, and 9 invalid poses, all in StMarysChurch; each seed evaluated all 1,158 queries. The earlier 322-invalid-output total belongs to the separate 80-cell Cambridge matrix, not a single pairwise comparison or the later Lloyd cells.

## 3. Remaining evidence limits

The public snapshot does not establish:

- an indoor strict-recall advantage over seeding;
- repaired-pool indoor performance against Lloyd or Random before those values are supplied;
- equivalence from intervals crossing zero;
- performance on another localization backend;
- localization accuracy at 40k/80k candidate pools;
- independent raw verification of the authors' completed run.
