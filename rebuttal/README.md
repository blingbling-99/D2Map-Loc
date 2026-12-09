# D²Map-Loc: rebuttal evidence

**Updated: 9 December 2026 · Qualified-pool run complete, as reported by the authors · Source artifacts pending deposit**

This page summarizes reported localization comparisons, mapping corrections, and resource measurements. It retains both favorable and inconclusive findings.

> **Latest run.** The authors report completion of all **140/140 scheduled cells and 340,000 newly solved query records** on the repaired seven-scene candidate pools. Solving finished at **10:52 on 9 December 2026 (Asia/Shanghai)**; statistics and archival packaging finished at **10:53**. Old-pose reuse, missing queries, duplicate queries, extra queries, and execution exceptions were each reported as zero.
>
> **Evidence availability.** This update transcribes the supplied completion report and two new paired comparisons. Original per-query outputs, sealed reports, candidate audit details, and run hashes have **not yet been deposited** here. Completion is author-reported; it has not been independently certified from raw artifacts by this repository. The invalid-final-pose count was not supplied in this update.

## 1. Current 7-Scenes results: repaired candidate pools

Each budget covers all 17,000 official queries. k-means++ metrics are computed separately for each of three fixed seeds and then averaged.

| Landmark budget | D² R@1 cm/1° | k-means++ seeding R@1 cm/1° | D² − seeding, pp [paired 95% interval] |
|---|---:|---:|---:|
| 10k | 58.400% | 58.539% | −0.139 [−0.722, +0.441] |
| 5k | 54.900% | 54.910% | −0.010 [−1.094, +1.092] |

Both intervals include zero: **strict-recall superiority over same-pool seeding remains unestablished**. These results do not prove equivalence or that repairing the pool had no effect.

The completed three-layer schedule also included Full20k, Random, Lloyd representatives, and component ablations. Their new arm-level estimates have not yet been supplied to this public snapshot. Their calculations are reported complete; only the numerical source-file transfer and verification remain outstanding. **Historical Lloyd or ablation values are not carried into this repaired-pool comparison.**

## 2. Cambridge: repaired four-scene follow-up

This evaluation is unchanged by the indoor update. The metric is the equal-scene average of per-scene median TE; lower differences favor D².

| D²10k minus comparator | Each method's valid-query set, cm [95% interval] | Common-valid-query set, cm [95% interval] |
|---|---:|---:|
| k-means++ seeding | −0.178 [−0.324, −0.065] | −0.165 [−0.327, −0.045] |
| Lloyd representatives | −0.118 [−0.268, +0.023] | −0.106 [−0.262, +0.035] |

The common-valid intersection contains 1,128 of 1,158 official queries across D² and all three seeds of both baselines. All 1,158 queries remain in recall and failure denominators. The seeding comparison is supported by a negative conditional interval; the Lloyd comparison remains inconclusive.

![Reported paired differences](figures/paired_differences.svg)

The figure redraws reported point estimates and intervals. It does not recompute experiments or bootstrap distributions. The seven-scene panel contains only the two repaired-pool comparisons supplied so far; the Cambridge panel retains its separate follow-up protocol.

## 3. Historical construction and deployment evidence

The previous 80k→10k single-core construction measurements were 91.49 s/scene for D² and 158.53 s/scene for seeding. These remain **engineering measurements on historical retained prefixes**. The new indoor localization run does not retroactively qualify those timing inputs or establish 80k-pool localization accuracy.

Historical online timing, storage, GT-consistent-correspondence counts, PnP counts, and component results remain in their original input scope. See [costs](COSTS.md) and [diagnostics](DIAGNOSTICS.md).

## Evidence navigation

| File | Contents |
|---|---|
| [Results](RESULTS.md) | New repaired-pool comparisons, Cambridge results, and historical-result pointers |
| [Protocol and provenance](PROTOCOL_AND_PROVENANCE.md) | Mapping lineage and separate run-completion / raw-verification states |
| [Methods and statistics](METHODS_AND_STATISTICS.md) | Definitions, aggregation, and limits of the supplied statistics |
| [Costs](COSTS.md) | Historical construction, storage, and timing with explicit input scope |
| [Diagnostics](DIAGNOSTICS.md) | Historical mechanisms and component studies; updated values pending transfer |
| [Response draft](RESPONSE_DRAFT.md) | Working response using currently supplied results |
| [Source register](SOURCES.md) | Original artifact availability and deposit requirements |
| [Current paired-result CSV](summaries/paired_results.csv) | Two repaired-pool indoor comparisons plus five Cambridge comparisons |
| [Current absolute-metric CSV](summaries/absolute_metrics.csv) | Four supplied repaired-pool recall values plus Cambridge metrics |
| [Historical indoor paired-result CSV](summaries/historical_retained_pool_paired_results.csv) | Earlier retained-pool comparisons, excluded from the current indoor main table |
| [Historical indoor absolute metrics](summaries/historical_retained_pool_absolute_metrics.csv) | Earlier retained-pool values |
| [Construction-cost CSV](summaries/construction_costs.csv) | Historical engineering measurements |
| [Change record](CHANGELOG.md) | Exact update scope and missing values |
| [Manifest](evidence_manifest.json) | Reported completion, available comparisons, and source verification fields |
| [Checksums](SHA256SUMS) | Hashes of this public snapshot, not original run seals |

[Previous fixed snapshot, 8 December 2026](https://github.com/blingbling-99/D2Map-Loc/tree/e66bdf6f8d088defaf3e6c22aaf51e55b6e42714/rebuttal). Git history preserves that snapshot. A repository link does not establish conference permission to submit external rebuttal material.
