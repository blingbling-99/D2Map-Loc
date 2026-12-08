# D²Map-Loc: rebuttal evidence snapshot

**Snapshot: 8 December 2026 · Status: author-reported aggregate results**

This page collects the reported comparisons, protocol corrections, and resource measurements supporting the D²Map-Loc author response. It preserves both favorable and inconclusive comparisons.

> **Evidence availability.** The original per-query records, sealed experiment reports, and source hash manifests have **not yet been deposited** in this repository. The tables and plots here are transcriptions of aggregate results supplied by the authors. Package checks validate the published files and their consistency; they do not independently reproduce the experiments.
>
> **7-Scenes qualification.** The indoor maps were rebuilt from training-image observations at fixed public training-camera poses. A later audit found **1,630 of 140,000 retained candidate rows** lacking the prescribed point-level training-support evidence. The indoor localization, correspondence, ablation, and online-cost results below concern those retained pools. Results from the final candidate-qualification repair are **pending**.

## Main findings

All differences below are **D² minus the named comparator**. Brackets show reported paired 95% intervals.

| Evaluation | Comparator | Difference [95% interval] | Interpretation |
|---|---|---:|---|
| 7-Scenes, 10k, R@1 cm/1° | k-means++ seeding | −0.135 [−0.775, +0.504] pp | No clear strict-recall advantage established on the retained pools |
| 7-Scenes, 10k, R@1 cm/1° | Lloyd representatives | −0.049 [−0.651, +0.571] pp | No clear strict-recall advantage established |
| 7-Scenes, 5k, R@1 cm/1° | k-means++ seeding | −0.102 [−1.284, +1.065] pp | No clear advantage at this budget |
| Repaired Cambridge four-scene follow-up, 10k, scene-averaged median TE | k-means++ seeding | −0.178 [−0.324, −0.065] cm | Lower error supported by this conditional paired interval |
| Same Cambridge evaluation | Lloyd representatives | −0.118 [−0.268, +0.023] cm | Interval includes zero |

Cambridge uses each method's valid poses for TE. On the **1,128 queries jointly valid for D² and all three seeds of both clustering baselines**, the differences are −0.165 [−0.327, −0.045] cm against seeding and −0.106 [−0.262, +0.035] cm against Lloyd. Recall and failure rates retain **all 1,158 queries**. These are sensitivity analyses of the same data, not independent replications.

![Reported paired differences on 7-Scenes and Cambridge](figures/paired_differences.svg)

The figure redraws reported aggregates; it does not recompute bootstrap intervals. Its two panels use different units and opposite favorable directions.

## Construction cost and deployment scope

For **80k candidates → 10k outputs**, the frozen single-core implementations took **91.49 s/scene for D²** and **158.53 s/scene for k-means++ seeding**. These are engineering measurements retaining historical candidate prefixes. Localization at that pool size has not been evaluated. The baseline explicitly materializes dense distances; its measured memory use is not an intrinsic requirement of k-means++.

For the separate **20k-pool localization comparison**, the D²-minus-seeding end-to-end latency difference on 224 paired queries was **+0.03 ms [−3.71, +3.95]**. This does not establish an online speedup. Selecting 10k instead of 20k reduced searchable-index storage by **49.99%**, and total deployment assets by approximately **4.42%**.

## Read the supporting material

| File | Contents |
|---|---|
| [Results](RESULTS.md) | Absolute metrics, paired comparisons, and Cambridge denominator sensitivity |
| [Protocol and provenance](PROTOCOL_AND_PROVENANCE.md) | Original-map withdrawal, training-observation rebuild, candidate qualification, and pending work |
| [Methods and statistics](METHODS_AND_STATISTICS.md) | Baseline definitions, aggregation, bootstrap schemes, and inference limits |
| [Construction and deployment costs](COSTS.md) | Full 20k/40k/80k timing table and implementation qualifications |
| [Mechanism and failure diagnostics](DIAGNOSTICS.md) | GT-consistent correspondences, PnP counts, component studies, and historical tail replay |
| [Current response draft](RESPONSE_DRAFT.md) | Provisional response based on this evidence snapshot |
| [Source register](SOURCES.md) | Report labels, missing underlying artifacts, and how to deposit them |
| [Paired-result CSV](summaries/paired_results.csv) | Machine-readable transcription with units, scope, and source labels |
| [Absolute-metric CSV](summaries/absolute_metrics.csv) | Selected author-reported absolute metrics |
| [Construction-cost CSV](summaries/construction_costs.csv) | Timings, peak memory, and measurement scope |
| [Evidence manifest](evidence_manifest.json) | Snapshot status and source-availability fields |
| [Checksums](SHA256SUMS) | SHA-256 hashes of the files in this public snapshot only |

The publication commit identifies a fixed snapshot. Later qualified-pool results and deposited source artifacts must be accompanied by a new version and an explicit change record. A repository link does not establish whether a conference permits supplementary rebuttal links.

