# D²Map-Loc: rebuttal evidence

**Updated 9 December 2026 · Qualified-pool reports and paired statistics deposited**

The final seven-scene candidate-repair evaluation comprises **140 completed scene/arm units and 340,000 newly solved records**. This update adds the authors' uploaded final report, English facts, and complete paired-statistics CSV. Their headline values have been cross-checked against one another.

**Source availability:** The three uploaded files are preserved byte-for-byte in [the source directory](sources/qualified_pool_20261209/README.md). Per-query outputs, pointwise support records, and the original run seal are not included in this deposit, so the checks here do not independently reproduce the experiments.

## 1. Repaired-pool 7-Scenes comparisons

All methods within a scene use the same repaired 20,000-candidate pool. Each arm evaluates all 17,000 official queries. Stochastic methods use seeds 0, 1, and 2; their metrics are calculated per seed before averaging.

| D² minus comparator | Strict-recall difference, pp [paired 95% interval] |
|---|---:|
| D²10k − k-means++ seeding10k | −0.139 [−0.722, +0.441] |
| D²10k − Lloyd representatives10k | −0.239 [−0.857, +0.384] |
| D²10k − Random10k | +0.214 [−0.594, +1.024] |
| D²10k − Full20k | −2.682 [−3.471, −1.917] |
| D²5k − k-means++ seeding5k | −0.010 [−1.094, +1.092] |
| D²5k − Random5k | +1.271 [−0.100, +2.659] |

D²'s strict recall is **58.400% at 10k** and **54.900% at 5k**. The comparisons with seeding, Lloyd, and Random do not establish superiority on this endpoint. The Full20k comparison quantifies a strict-recall loss when the landmark budget is halved. Intervals crossing zero do not establish equivalence or noninferiority.

The frozen main interval uses 10,000 common resamples of 50-frame blocks within sequences. The 25- and 100-frame sensitivity results are also deposited. In particular, the 5k-versus-Random interval excludes zero at 25 frames but crosses zero at 50 and 100 frames; the main conclusion retains the frozen 50-frame setting.

## 2. Component evidence on the repaired pools

| D²10k minus ablation | Strict-recall difference, pp [paired 95% interval] |
|---|---:|
| NoNorm10k | +8.694 [+6.988, +10.459] |
| OneShot10k | +1.471 [+0.482, +2.482] |

These comparisons support row normalization and iterative updates within the evaluated selector. They do not establish superiority over the clustering baselines or isolate the cause of the overall candidate-repair effect.

![Repaired-pool component comparisons](figures/qualified_component_ablations.svg)

## 3. Cambridge: separate repaired four-scene follow-up

This outdoor evaluation is unchanged by the indoor update. The endpoint is the equal-scene average of per-scene median TE; lower differences favor D².

| D²10k minus comparator | Each method's valid queries, cm [95% interval] | Common-valid queries, cm [95% interval] |
|---|---:|---:|
| k-means++ seeding | −0.178 [−0.324, −0.065] | −0.165 [−0.327, −0.045] |
| Lloyd representatives | −0.118 [−0.268, +0.023] | −0.106 [−0.262, +0.035] |

The common-valid intersection contains 1,128 of 1,158 official queries across D² and all three seeds of both baselines. All 1,158 remain in recall and failure denominators. The seeding comparison has a negative conditional interval; the Lloyd comparison remains inconclusive. The underlying Cambridge source files have not yet been deposited.

![Reported baseline comparisons](figures/paired_differences.svg)

## 4. What the repair and deposit establish

The reports identify **1,630 unsupported rows plus 10 rows without valid forward fusion**. The authors replaced all 1,640 slots and retained the remaining 138,360 byte-for-byte. Each repaired pool reportedly contains 20,000 distinct real landmarks with finite coordinates, nonzero normalizable features, and positive-depth positive-weight training-fusion evidence. See [protocol and provenance](PROTOCOL_AND_PROVENANCE.md).

The uploaded report records 17,000 valid and zero invalid final poses for every arm, with zero query exclusions or execution exceptions. These absolute counts come from the report; zero pairwise invalid-rate differences in the CSV do not independently prove them.

Historical CPU, online timing, storage, and correspondence measurements retain their original input scope. The repaired-pool accuracy results do not retroactively qualify the historical timing inputs or establish 40k/80k-pool localization accuracy.

## Evidence navigation

| File | Contents |
|---|---|
| [Results](RESULTS.md) | All eight repaired-pool primary contrasts, absolute metrics, sensitivity, and Cambridge |
| [Protocol and provenance](PROTOCOL_AND_PROVENANCE.md) | Mapping lineage, replacement classification, and verification scope |
| [Methods and statistics](METHODS_AND_STATISTICS.md) | Selector definitions, seed aggregation, and conditional intervals |
| [Costs](COSTS.md) | Historical construction, storage, and timing with explicit scope |
| [Diagnostics](DIAGNOSTICS.md) | Current component evidence and separately scoped historical diagnostics |
| [English response draft](RESPONSE_DRAFT.md) | Under-400-word working response using deposited indoor statistics |
| [Uploaded source files and receipt](sources/qualified_pool_20261209/README.md) | Three unchanged files, hashes, and checks performed |
| [Source register](SOURCES.md) | Availability of all cited experiment sources |
| [Current primary comparisons](summaries/paired_results.csv) | Eight indoor and five Cambridge paired comparisons |
| [Absolute metrics](summaries/absolute_metrics.csv) | Ten indoor arms, with report-rounded errors/counts, and Cambridge |
| [Secondary indoor comparisons](summaries/qualified_pool_secondary_results.csv) | Other 50-frame micro endpoints, extracted without numerical rounding |
| [Block sensitivity](summaries/qualified_pool_block_sensitivity.csv) | 25/50/100-frame strict-recall comparisons |
| [Candidate repair table](summaries/qualified_pool_candidate_repair.csv) | Seven-scene replacement and retention counts |
| [Repair effects](summaries/qualified_pool_repair_effects.csv) | Reported difference-in-differences; point estimates cross-checked |
| [Historical indoor paired results](summaries/historical_retained_pool_paired_results.csv) | Earlier retained-pool values |
| [Historical indoor absolute results](summaries/historical_retained_pool_absolute_metrics.csv) | Earlier retained-pool values |
| [Construction costs](summaries/construction_costs.csv) | Unchanged historical engineering measurements |
| [Change record](CHANGELOG.md) | Version boundaries and deposit history |
| [Manifest](evidence_manifest.json) | Source availability and validation fields |
| [Checksums](SHA256SUMS) | Public-copy hashes; original run-seal verification is separate |

[Previous summary-only version](https://github.com/blingbling-99/D2Map-Loc/tree/db13b344b774f5fe8391f24285a72f8653126ced/rebuttal). A repository link does not establish conference permission to submit external rebuttal material.
