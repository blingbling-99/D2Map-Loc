# D²Map-Loc: evidence for budgeted Gaussian-map localization

**Updated 10 December 2026 · Repaired-pool results and source statistics**

D²Map-Loc selects existing descriptor/XYZ pairs offline to meet a searchable-landmark budget while preserving the Gaussian representation and localization backend. The additional evidence supports its normalization and iterative coverage design, measures its accuracy against descriptor-space clustering, and documents a separate implementation benefit in offline construction.

**Evaluation protocol.** The indoor results use maps rebuilt from training-image observations at fixed public training-camera poses and calibration, replacing the original joint-SfM initialization that included test-image geometry. All selectors within each scene share the repaired, qualified candidate pool.

## Responses by reviewer

The [398-word author response](RESPONSE_DRAFT.md) begins by thanking reviewers for the strengths they recognized, then connects controlled comparisons to the concerns it addresses for 85AD, 284F, 0D18, 661E and 4C1F. The [detailed reviewer guide](REVIEWER_RESPONSES.md) connects each question to the corresponding answer and evidence. A [plain-text submission copy](RESPONSE_SUBMISSION.txt) includes the GitHub evidence URL.

## Evidence at a glance

| Research question | Measured evidence | Contribution supported |
|---|---|---|
| Do the design choices matter? | NoNorm comparison **+8.694 pp**; OneShot comparison **+1.471 pp**; both paired intervals are positive | Normalization and iterative updates contribute on the repaired pools |
| How close are the strong baseline point estimates? | D²10k **58.400%**, seeding **58.539%**, Lloyd **58.639%** strict recall | D²'s point estimate is within **0.24 pp** of both same-pool clustering baselines |
| What is the budget tradeoff? | D²10k and Full20k both report **99.259% R@5**; D²10k is **2.682 pp lower in primary R@1** | A measured operating point with half the searchable landmarks |
| Does the outdoor evaluation add support? | Cambridge D²−seeding median TE **−0.178 cm [−0.324, −0.065]** | Lower scene-averaged median TE in the separate four-scene follow-up |
| What is the measured construction benefit? | Historical single-core 80k→10k build: **91.49 vs 158.53 s/scene** | Lower build time for the measured D² implementation versus the frozen dense-distance seeding implementation |

[Contribution and evidence guide](CONTRIBUTION_AND_EVIDENCE.md) · [English author response](RESPONSE_DRAFT.md) · [All results](RESULTS.md) · [Original uploaded reports and statistics](sources/qualified_pool_20261209/README.md)

## 1. Design evidence after candidate qualification

All repaired-pool candidates have nonzero normalizable descriptors and positive-depth, positive-weight training-fusion support according to the deposited report. On the same 17,000 official queries:

| D²10k minus ablation | Strict-recall gain, pp [paired 95% interval] |
|---|---:|
| NoNorm10k | +8.694 [+6.988, +10.459] |
| OneShot10k | +1.471 [+0.482, +2.482] |

The gains remain positive at 25-, 50-, and 100-frame block lengths, supporting both design choices in this evaluated setting.

![Repaired-pool component comparisons](figures/qualified_component_ablations.svg)

## 2. Localization with an explicit landmark budget

The primary endpoint is query-micro R@1 cm/1°. Every arm uses all 17,000 official queries. Stochastic metrics are computed per seed for seeds 0, 1, and 2, then averaged. The frozen main intervals use 10,000 common resamples of 50-frame blocks within sequences.

| D² minus comparator | Strict-recall difference, pp [paired 95% interval] |
|---|---:|
| D²10k − k-means++ seeding10k | −0.139 [−0.722, +0.441] |
| D²10k − Lloyd representatives10k | −0.239 [−0.857, +0.384] |
| D²10k − Random10k | +0.214 [−0.594, +1.024] |
| D²10k − Full20k | −2.682 [−3.471, −1.917] |
| D²5k − k-means++ seeding5k | −0.010 [−1.094, +1.092] |
| D²5k − Random5k | +1.271 [−0.100, +2.659] |

D² achieves **58.400% strict recall at 10k** and **54.900% at 5k**. The table quantifies the small observed gaps to the clustering baselines and the uncertainty around them; equivalence was not tested.

At half the landmark budget, D²10k and Full20k have identical reported **secondary R@5 cm/5° point estimates of 99.259%**, with paired difference 0.000 [−0.153, +0.159] pp. The primary strict-recall tradeoff is shown explicitly above. The [complete results](RESULTS.md) retain every comparison, secondary endpoint, and block-length sensitivity, including the 5k-versus-Random sensitivity to block size.

## 3. Outdoor evidence and denominator robustness

The separate Cambridge follow-up covers four repaired scenes and 1,158 official queries. The endpoint is the equal-scene average of per-scene median translation error.

| D²10k minus comparator | Each method's valid queries, cm [95% interval] | Common-valid queries, cm [95% interval] |
|---|---:|---:|
| k-means++ seeding | −0.178 [−0.324, −0.065] | −0.165 [−0.327, −0.045] |
| Lloyd representatives | −0.118 [−0.268, +0.023] | −0.106 [−0.262, +0.035] |

The seeding comparison remains favorable on the 1,128-query common-valid intersection. Both Lloyd point estimates also favor D², with intervals spanning zero. All 1,158 queries remain in recall and failure denominators. These outdoor values retain their earlier reported source scope.

![Baseline and outdoor comparisons](figures/paired_differences.svg)

## 4. Construction cost and index footprint

In the historical retained-pool single-core benchmark, D² constructs a 10k-landmark index from 80k candidates in **91.49 s/scene**, compared with **158.53 s/scene** for the specified dense-distance seeding implementation. The measured build-time reduction is **42.3%**.

Historical 20k-to-10k selection reduces the searchable-index size by **49.99%** and complete deployment assets by **4.42%**. The Gaussian and fixed backend assets remain. These engineering measurements use historical inputs and are kept separate from the repaired-pool localization results; online timing is documented independently.

[Full cost measurements, implementations, and input scope](COSTS.md)

## 5. Protocol and reproducibility materials

The final report documents **140 completed scene/arm units and 340,000 new query solves**, with no old-pose reuse or excluded queries. It records 17,000 valid and zero invalid poses for every evaluated indoor arm. The candidate repair replaced 1,640 slots and retained 138,360 slots byte-for-byte under shared rules.

The final report, English facts, and full paired-statistics CSV are preserved unchanged in [the source directory](sources/qualified_pool_20261209/README.md). Their values have been cross-checked. The [source register](SOURCES.md) records what has been deposited and which checks were performed; original per-query, pointwise-support, and run-seal files are outside this deposit.

## Evidence navigation

| File | Contents |
|---|---|
| [Contribution and evidence](CONTRIBUTION_AND_EVIDENCE.md) | Research value and supporting comparisons |
| [English response](RESPONSE_DRAFT.md) | 398-word response with reviewer-group labels and GitHub URL |
| [Plain-text response](RESPONSE_SUBMISSION.txt) | Submission body only |
| [Reviewer-specific answers](REVIEWER_RESPONSES.md) | Question-to-evidence map, definitions, initialization, related work and measurement scopes |
| [Results](RESULTS.md) | Eight indoor primary contrasts, absolute values, sensitivity, and Cambridge |
| [Protocol and provenance](PROTOCOL_AND_PROVENANCE.md) | Training-map reconstruction and candidate qualification |
| [Methods and statistics](METHODS_AND_STATISTICS.md) | Selector definitions and statistical conventions |
| [Costs](COSTS.md) | Full construction, storage, and online measurements |
| [Diagnostics](DIAGNOSTICS.md) | Current component evidence and historical geometric diagnostics |
| [Uploaded sources](sources/qualified_pool_20261209/README.md) | Three unchanged files and their receipt |
| [Source register](SOURCES.md) | Availability and verification scope |
| [Primary comparisons](summaries/paired_results.csv) | Eight indoor and five Cambridge paired comparisons |
| [Absolute metrics](summaries/absolute_metrics.csv) | Ten indoor arms and Cambridge |
| [Secondary comparisons](summaries/qualified_pool_secondary_results.csv) | Full 50-frame micro secondary endpoints |
| [Block sensitivity](summaries/qualified_pool_block_sensitivity.csv) | 25/50/100-frame strict-recall comparisons |
| [Candidate repair](summaries/qualified_pool_candidate_repair.csv) | Seven-scene replacement and retention counts |
| [Repair effects](summaries/qualified_pool_repair_effects.csv) | Reported difference-in-differences |
| [Historical paired results](summaries/historical_retained_pool_paired_results.csv) | Earlier retained-pool comparisons |
| [Historical absolute results](summaries/historical_retained_pool_absolute_metrics.csv) | Earlier retained-pool values |
| [Construction data](summaries/construction_costs.csv) | Historical engineering measurements |
| [Change record](CHANGELOG.md) | Version history |
| [Manifest](evidence_manifest.json) | Source and validation metadata |
| [Checksums](SHA256SUMS) | Public-copy hashes |

[Previous fixed evidence version](https://github.com/blingbling-99/D2Map-Loc/tree/9bf2b63b2e57b9bfac8364e8495990ac048507db/rebuttal).
