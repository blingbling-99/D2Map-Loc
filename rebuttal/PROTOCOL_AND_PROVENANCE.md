# Shared evaluation protocol and candidate qualification

[Back to evidence index](README.md)

**Updated 9 December 2026.** The final indoor evaluation uses training-observation maps, shared qualified candidate pools, a frozen localization backend, and all official queries. The deposited report documents 140 complete scene/arm units and 340,000 new solves. The protocol below records how this comparison was established; [source availability and checks](SOURCES.md) are documented separately.

## Evidence lineage

| Stage | Reported state | Current use |
|---|---|---|
| Original joint-SfM initialization | Test-image observations contributed geometry; original run remains BLOCKED_SPLIT_LEAKAGE | Withdrawn as training-observation-only evidence |
| Seven maps rebuilt from training observations | Empty point sets; fixed public training-camera PGT/calibration; training-only triangulation and colors | Map basis for subsequent indoor evaluations |
| Unified dense backend | Finite positive rendered-depth filtering applied across arms | PRE_DENSE_FIX values remain separate |
| Historical candidate audit | 1,630 retained rows lacked prescribed support evidence | Historical qualification gap |
| Final candidate repair | 1,630 B rows plus 10 C rows replaced; 138,360 original slots retained | Shared repaired pools for all new arms |
| Final evaluation | 140/140 units, 340,000 new records, no old-pose reuse | Eight deposited primary indoor comparisons |
| Uploaded-source checks | Three files copied unchanged; report/statistic consistency checked | Does not certify pointwise provenance or independently recompute raw queries |
| Cambridge repair | Separate ShopFacade/OldHospital candidate repairs | Four-scene follow-up unchanged here |

## 1. Original initialization and reconstruction

The original audit reported 1,558,718 initialization points, including 317,018 supported only by test-image observations (20.34%). Sharing that map across selectors does not establish a training-observation-only protocol.

The rebuilt seven-scene maps reportedly used 26,000 training images disjoint from 17,000 official test queries. They started from empty point sets at fixed public training-camera PGT, produced 1,291,271 points, and underwent 30,000 Gaussian training steps per map.

The protocol conditions on public training-camera PGT and calibration. It does not independently establish the provenance of every upstream process used to generate those public poses.

## 2. Candidate repair documented in the uploaded files

The earlier scaling audit identified 1,630 unsupported retained rows. The final repair additionally identified 10 rows with native training visibility but no valid positive-depth positive-weight fusion observation.

| Scene | B: no qualifying support | B zero / nonzero features | C: no valid forward fusion | C nonzero | Replaced | Retained | Qualified unique pool |
|---|---:|---:|---:|---:|---:|---:|---:|
| Heads | 683 | 555 / 128 | 5 | 1 | 688 | 19,312 | 20,000 |
| Chess | 46 | 1 / 45 | 0 | 0 | 46 | 19,954 | 20,000 |
| Fire | 77 | 16 / 61 | 1 | 0 | 78 | 19,922 | 20,000 |
| Office | 8 | 0 / 8 | 0 | 0 | 8 | 19,992 | 20,000 |
| Pumpkin | 51 | 1 / 50 | 0 | 0 | 51 | 19,949 | 20,000 |
| RedKitchen | 31 | 1 / 30 | 1 | 1 | 32 | 19,968 | 20,000 |
| Stairs | 734 | 53 / 681 | 3 | 3 | 737 | 19,263 | 20,000 |
| **Total** | **1,630** | **627 / 1,003** | **10** | **5** | **1,640** | **138,360** | **140,000** |

Thus 632 replaced rows had exactly zero features, while 1,008 had nonzero features. The repair must not be described as replacing 1,630 zero descriptors.

The report states that A and D classes were both zero. Replacement candidates were the first qualifying, unused native Gaussians in the same frozen training-only extension order. The source rule and added descriptor condition apply to all methods. Each repaired pool reportedly contains 20,000 distinct real landmarks with finite coordinates, nonzero normalizable descriptors, and positive-depth positive-weight training-fusion evidence; the descriptor floor is float32 tiny.

The seven-scene totals and classification agree between the uploaded report and English facts. The cited POOL_REPLACEMENTS.csv, support_rows.npz files, and input hashes have not been deposited, so this publication does not independently rerun their pointwise checks.

## 3. Evaluation completeness and numerical validity

| Layer | Complete / scheduled units | New records | Reused records |
|---|---:|---:|---:|
| 10k main comparisons | 77 / 77 | 187,000 | 0 |
| 5k comparisons | 49 / 49 | 119,000 | 0 |
| Component comparisons | 14 / 14 | 34,000 | 0 |
| **Total** | **140 / 140** | **340,000** | **0** |

The report records zero missing, duplicated, or extra admitted queries and zero query-execution exceptions. Its absolute-results table records 17,000 valid and zero invalid final poses for every arm. These absolute counts are report-derived; zero invalid-rate differences in the paired CSV alone would not establish absolute validity.

All 340,000 adopted records were newly solved. The report also records zero unadopted/retried non-warmup query solves. Its checkpoint-audit file is referenced but not deposited here.

## 4. What this follow-up measures

The final repair occurred after the historical results were inspected. Its comparisons measure the overall repaired-input intervention, including replacement content and any changed initialization/selection trajectory. They do not isolate an effect caused solely by zero features. The unit-norm farthest-first equivalence is applicable to nonzero descriptors after normalization; the generic public core still leaves arbitrary zero inputs at zero.

No repaired-pool result is claimed in this run for XYZ-FPS, RandomInit, Native-KC, or Cambridge.

## 5. Cambridge and historical boundaries

Eight ShopFacade and 24 OldHospital candidate replacements were reported under frozen support rules. OldHospital's original 2,184 records remain audit-only; its repaired 20-cell evaluation added 3,640 records. The four-scene follow-up remains distinct from the old unavailable four-scene statistic.

The indoor repair does not retroactively validate original blocked-map results, PRE_DENSE_FIX results, historical correspondence counts, online costs, or prefixes used in the 80k construction benchmark. New quality and old timing are not represented as one measured configuration.

[Source files and upload receipt](sources/qualified_pool_20261209/README.md) distinguish unchanged received-file hashes from original run-seal verification.
