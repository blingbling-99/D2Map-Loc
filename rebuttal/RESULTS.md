# Reported localization results

[Back to evidence index](README.md)

**Source level:** author-reported aggregates. Original per-query outputs and sealed reports are not deposited in this snapshot. Sources are catalogued in [SOURCES.md](SOURCES.md).

## 1. 7-Scenes: retained candidate pools

These measurements use training-observation-rebuilt maps and the unified dense backend. They do **not** use the original initialization with test-image geometry. However, the later candidate audit identified 1,630/140,000 retained rows without the prescribed support evidence. Candidate qualification remains unresolved in this snapshot.

All methods at a given budget use the same 20,000-candidate pool in each scene. There are seven scenes and 17,000 official queries. Baseline seed metrics are computed separately and then averaged across three fixed seeds.

| Method | 10k query-weighted R@1 cm/1° |
|---|---:|
| D² | 58.441% |
| k-means++ seeding | 58.576% |
| k-means++ + Lloyd + real representatives | 58.490% |

| Difference | Estimate [paired 95% interval], pp |
|---|---:|
| D² − seeding | −0.135 [−0.775, +0.504] |
| D² − Lloyd representatives | −0.049 [−0.651, +0.571] |
| Seeding − Lloyd representatives | +0.086 [−0.290, +0.457] |

None of these intervals establishes a primary strict-recall advantage. An interval including zero does not establish equivalence or noninferiority.

### Unified-backend 5k comparison

| Metric | D²5k | Seeding5k, mean of three seed metrics | D² − seeding [paired 95% interval] |
|---|---:|---:|---:|
| R@1 cm/1° | 54.624% | 54.725% | −0.102 [−1.284, +1.065] pp |
| Mean TE | 1.546 cm | 1.835 cm | −0.290 [−1.179, +0.270] cm |
| Median TE | 0.93075 cm | 0.93112 cm | −0.00037 [−0.01806, +0.01669] cm |

These are the reported **unified-backend** values. Earlier PRE_DENSE_FIX values are not substituted. The primary recall and both displayed translation-error intervals include zero.

Differences are transcribed from the reported paired statistics, not recomputed by subtracting rounded absolute values. This can produce a last-decimal discrepancy in a displayed subtraction.

## 2. Cambridge: repaired four-scene follow-up

The scope is **KingsCollege (343 queries), ShopFacade (103), StMarysChurch (530), and OldHospital (182)**: 1,158 official queries in total. No other Cambridge scene is included.

ShopFacade and OldHospital candidate pools were repaired under the reported frozen provenance rules. This is a follow-up on repaired pools. The originally blocked four-scene statistic on the old pools remains unavailable.

The main reported endpoint first computes each scene's median translation error for each seed, averages seed metrics, and weights the four scenes equally. TE uses each method's valid final poses; recall and failure rates keep every official query.

| Method | 10k scene-averaged median TE |
|---|---:|
| D² | 8.475 cm |
| k-means++ seeding | 8.654 cm |
| Lloyd representatives | 8.594 cm |

| Difference | Estimate [paired 95% interval], cm |
|---|---:|
| D² − seeding | −0.178 [−0.324, −0.065] |
| D² − Lloyd representatives | −0.118 [−0.268, +0.023] |
| Seeding − Lloyd representatives | +0.060 [−0.042, +0.156] |

The D²-versus-seeding interval is below zero. Its magnitude is small: 0.178 cm equals 1.78 mm. The comparison with Lloyd remains inconclusive on this endpoint.

### Common-valid-query sensitivity

The intersection includes 1,128 queries valid for D², all three seeding seeds, and all three Lloyd seeds. The 30 excluded from this TE sensitivity analysis are all from StMarysChurch. They remain in full-denominator recall and failure-rate calculations.

| D² minus comparator | Each method's valid-query set | Common-valid-query set |
|---|---:|---:|
| Seeding | −0.178 [−0.324, −0.065] cm | −0.165 [−0.327, −0.045] cm |
| Lloyd representatives | −0.118 [−0.268, +0.023] cm | −0.106 [−0.262, +0.035] cm |

For both comparisons, leaving out any one scene preserved the negative point-estimate direction. This does not imply that D² wins in every individual scene, nor does it create four independent replications.

### Lloyd study and failure denominators

The reported clustering study completed 21 indoor cells and 12 outdoor cells, adding 54,474 method/seed query records. The reported checks found no missing, duplicate, extra, or execution-error records. These are the authors' run-completeness reports, not independently verified raw-log checks by this repository.

The three Cambridge Lloyd seeds returned 12, 10, and 9 invalid final poses, respectively, all in StMarysChurch. Each seed was evaluated on all 1,158 queries. The indoor Lloyd arm returned valid final poses for all scheduled queries.

The earlier 80-cell Cambridge matrix reported 322 invalid outputs across **all its method/seed cells**. That number is not the failure count of a single D²-versus-seeding comparison and does not include the later Lloyd cells.

## 3. What this snapshot does not establish

- Uniform superiority over both clustering baselines.
- Statistical equivalence when an interval includes zero.
- Generalization to another localization backend.
- Localization accuracy for 40k or 80k candidate pools.
- Fully qualified indoor candidate pools after the pending repair.
- A causal proof that descriptor coverage alone improves geometric correspondence quality.

See [methods and statistics](METHODS_AND_STATISTICS.md) for conditioning, resampling, and implementation limits.

