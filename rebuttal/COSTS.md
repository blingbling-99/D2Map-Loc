# Offline construction and deployment measurements

[Back to evidence index](README.md)

## Main finding and measurement scope

The measured D² implementation builds indices faster than the measured seeding implementation at all three candidate-pool sizes in the single-core construction study. At 80k candidates and 10k outputs, build times are **91.49 versus 158.53 s/scene**, a **42.3% reduction**.

These are engineering measurements on historical retained-pool inputs. The seeding implementation explicitly constructs a dense distance matrix. The comparison describes those implementations; repaired-pool localization results and online timing are documented separately.

## 1. Complete CPU construction results

**Fixed output: 10,000 landmarks.** Same single-core implementations and seven scenes. For each configuration, take the median of three timing repetitions, average fixed-seed metrics, then weight scenes equally.

| Method | 20k candidates | 40k candidates | 80k candidates | Peak memory at 80k |
|---|---:|---:|---:|---:|
| D² | 6.45 s | 36.66 s | 91.49 s | 0.77 GiB |
| Random | 0.066 s | 0.115 s | 0.213 s | 0.72 GiB |
| k-means++ seeding | 9.91 s | 39.48 s | 158.53 s | 48.53 GiB |
| Seeding + Lloyd + real representatives | 41.74 s | 171.09 s | 518.03 s | 48.53 GiB |

The study reported 630 valid constructions: seven scenes, 90 constructions per scene, and 210 configurations with three valid repetitions. Three resource-contention measurements were retained and repeated. The resulting indices reportedly passed uniqueness and row-alignment checks.

### How to interpret these measurements

| Item | Measurement definition |
|---|---|
| Inputs | Historical 20k prefixes retained at every pool size; 1,630 of 140,000 prefix rows lacked the prescribed support evidence. All 420,000 added rows reportedly had training-support evidence. |
| Memory | The 48.53 GiB baseline result belongs to the explicit dense-distance implementation. It is not an inherent memory requirement of k-means++. |
| Reference methods | Random is included and has the lowest construction time in this table. |
| Scaling | Timings are measured at 20k, 40k, and 80k; they do not establish empirical near-linear scaling. |
| Quality at expanded pools | These measurements evaluate construction. Localization with 40k/80k candidate pools is not evaluated here. |
| Additional source records | CPU model, library versions, detailed memory accounting, and original timing logs remain to be deposited. |

The repaired indoor localization run does not change the original inputs or measurement scope of this construction study.

## 2. Earlier CPU build/quality bridge

A separate 20k→10k series reported total build times across seven scenes of **55.66 s for D²** and **80.31 s for seeding**, with a reported paired difference of −24.64 s. The displayed rounded totals can differ by 0.01 s when subtracted.

The CPU and GPU D² outputs had row-order differences in all seven scenes. In the reported replay, 454 queries had changed candidate-pool row-ID sequences, while all 17,000 sparse and final poses agreed. The replay receipts are not deposited.

These earlier totals and the later per-scene scaling averages have separate timing boundaries, versions, repetition aggregation, and input scopes. The Lloyd study's additional 1.55–3.44 s per cell starts from cached initial centers and measures clustering, representative extraction, and export. It is a different timing boundary from the complete single-core construction table.

## 3. Searchable index and complete deployment assets

| Historical Full20k→D²10k measurement | Reported value |
|---|---:|
| Searchable-index storage | 140.473→70.244 MiB |
| Searchable-index reduction | 49.99% |
| Complete deployment-asset reduction | Approximately 4.42% |

The method targets the searchable descriptor/landmark index. The full Gaussian representation and fixed backend assets remain, so the full deployment reduction is smaller than the index reduction. These storage measurements concern the historical inputs.

## 4. Online timing, reported separately

| Comparison | Reported values | Scope |
|---|---|---|
| CPU D²10k vs seeding10k, RTX 5090 | 245.02 vs 244.98 ms; paired difference +0.03 ms [−3.71, +3.95] | 224 distinct paired queries, historical retained pools |
| Full20k vs GPU D²10k | 229.35 vs 249.87 ms | Separate unified-backend measurement series and comparator |

The measured construction benefit concerns the offline stage. The paired online interval spans zero, so these measurements do not establish an online speedup or a noninferiority margin. The Full20k comparison reports the additional end-to-end time directly. None of these timings is relabelled as a measurement of the newly repaired pools.

[Construction CSV](summaries/construction_costs.csv) · [Localization results](RESULTS.md)

Missing peak-memory values at 20k/40k remain empty. The expanded-pool localization field is empty for 20k (not applicable) and false for 40k/80k; separate 20k localization evaluations are documented in the results.
