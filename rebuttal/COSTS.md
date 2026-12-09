# Construction and deployment costs

[Back to evidence index](README.md)

**Historical measurement scope, updated 9 December 2026.** The latest repaired-pool localization run is reported complete, but no new cost measurements were supplied. Every numerical cost below retains its original input and implementation scope; it is not a measurement of the newly repaired pools.

## 1. CPU construction scaling: engineering measurements

**Fixed output: 10,000 landmarks.** Same single-core implementations and seven scenes. For each configuration, the reported summary takes the median of three timing repetitions, averages fixed-seed metrics, and then weights scenes equally.

| Method | 20k candidates | 40k candidates | 80k candidates | Peak memory at 80k |
|---|---:|---:|---:|---:|
| D² | 6.45 s | 36.66 s | 91.49 s | 0.77 GiB |
| Random | 0.066 s | 0.115 s | 0.213 s | 0.72 GiB |
| k-means++ seeding | 9.91 s | 39.48 s | 158.53 s | 48.53 GiB |
| Seeding + Lloyd + real representatives | 41.74 s | 171.09 s | 518.03 s | 48.53 GiB |

The authors reported 630 valid constructions: seven scenes, 90 constructions per scene, 210 configurations with three valid repetitions. Three resource-contention measurements were retained and repeated. All resulting indices reportedly passed uniqueness and row-alignment checks.

### Qualifications

1. All pools retain historical 20k prefixes. The original 140,000 prefix rows contain 1,630 rows lacking prescribed support evidence across all seven scenes; all 420,000 added rows reportedly have training-support evidence. A completely qualified seven-scene scaling curve is therefore not available.
2. The k-means++ baseline in these measurements explicitly builds a dense distance matrix. The 48.53 GiB figure describes that implementation; it is **not** an inherent memory requirement of k-means++.
3. These are **construction tests**. No 80k→10k localization result is supplied.
4. Random is cheaper than D² in these measurements. The comparison does not establish that D² is the cheapest selector.
5. The observed timings do not justify an empirical near-linear scaling claim.
6. CPU model, exact library versions, detailed memory accounting, and the original timing log are still to be deposited.

## 2. Earlier CPU build/quality bridge: separate measurement series

For the earlier 20k→10k comparison, the reported total build time across seven scenes was 55.66 s for D² and 80.31 s for seeding, with a reported difference of −24.64 s. The displayed rounded totals can differ by 0.01 s when subtracted.

The CPU and GPU D² outputs had row-order differences in all seven scenes. In the author's replay, 454 queries had changed candidate-pool row-ID sequences, while all 17,000 sparse and final poses agreed. This is a reported comparison; the replay receipts are not deposited here.

The earlier totals and the later per-scene scaling averages are different measurement series. Do not replace one by the other without reconciling timing boundaries, versions, repetition aggregation, and inputs.

The Lloyd study also reported a 1.55–3.44 s **incremental** clustering/representative/export cost per cell from cached initial centers. This is not the complete single-core build time in the scaling table and must not be treated as the same benchmark.

## 3. Online localization and storage: 20k candidate pools

| Comparison | Reported values | Interpretation |
|---|---|---|
| CPU D²10k vs seeding10k, end-to-end, RTX 5090 | 245.02 vs 244.98 ms; paired difference +0.03 ms [−3.71, +3.95] on 224 distinct queries | No online speedup established; not a noninferiority test |
| Full20k to D²10k searchable index | 140.473 to 70.244 MiB; −49.99% | Index storage is nearly halved |
| Full20k to D²10k complete deployment assets | approximately −4.42% | Full Gaussian and fixed backend assets remain |
| Separate unified-backend Full20k vs GPU D²10k timing series | 229.35 vs 249.87 ms | Different comparator and implementation series; not the CPU D²-versus-seeding measurement |

These indoor online measurements concern the historical retained candidate pools. They are not relabelled as measurements on the newly repaired pools.

The [CSV](summaries/construction_costs.csv) contains the construction table as reported. Missing peak-memory figures at 20k/40k are left empty, not inferred or set to zero. The expanded-pool localization field is empty for 20k (not applicable) and false for 40k/80k; it does not deny the separate 20k localization evaluations.
