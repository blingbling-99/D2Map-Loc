# Protocol and provenance

[Back to evidence index](README.md)

This record distinguishes mapping provenance, final-candidate qualification, and query execution. Success in one check does not automatically establish the others.

## Evidence stages

| Stage | Reported state | Use in this snapshot |
|---|---|---|
| Original joint-SfM initialization | Test-image observations contributed to initial geometry; original run remained BLOCKED_SPLIT_LEAKAGE | Withdrawn as evidence for training-observation-only mapping; historical tail replay used only as diagnosis |
| Seven maps rebuilt from training observations | Empty initial point sets; fixed public training-camera PGT and calibration; training-only triangulation and color recomputation | Source of the indoor retained-pool measurements |
| Unified dense backend | Finite positive rendered-depth filtering applied consistently across comparison arms | Source of the final unified 5k values; PRE_DENSE_FIX values are not mixed in |
| Subsequent final-candidate audit | 1,630 of 140,000 retained indoor candidate rows lacked prescribed point-level support evidence, across all seven scenes | Indoor qualification limitation explicitly retained |
| Final indoor candidate repair | Results not yet available to this snapshot | No claims of completed repair or unchanged outcomes |
| Cambridge candidate repair | Eight replacements in ShopFacade; 24 in OldHospital; repaired pools reported to pass positive-depth training-support checks | Four-scene follow-up results, with invalid poses retained in failure/recall denominators |

## 1. Original-map withdrawal

The original audit reported 1,558,718 initialization points, including 317,018 supported only by test-image observations (20.34%). Sharing that map across selectors does not establish a training-observation-only protocol. The original blocked run was retained for audit rather than repurposed as clean training-only evidence.

## 2. Training-observation reconstruction

The seven rebuilt maps reportedly used 26,000 training images and 17,000 official test queries with disjoint image lists. Triangulation started from empty point sets at fixed public training-camera PGT. The reported reconstruction contained 1,291,271 points, and each Gaussian map was trained from scratch for 30,000 steps.

The conditioning on public training-camera PGT and calibration is explicit. This snapshot does not claim that every upstream process used to produce those public poses was itself independent of all test data.

## 3. Final-candidate qualification is a separate check

The later scaling audit covered 140,000 retained prefix rows and 420,000 additional rows across seven scenes. It reported support evidence for all additional rows and a prescribed-support evidence gap for 1,630 retained rows.

The 1,630 rows must not all be labelled zero descriptors, absent training observations, or newly discovered test leakage without the individual classifications. A stored zero visibility count, reconstructed lack of positive-depth support, and a zero fused descriptor are different conditions.

The public selector explicitly leaves zero descriptor rows at zero after normalization. The familiar unit-vector identity connecting dot products and Euclidean distance does not apply to those rows. Candidate qualification can therefore affect more than the source label of a selected landmark.

The final repair needs to distinguish metadata recovery from actual candidate replacement. No repair classification or new accuracy result has been received for this public snapshot.

## 4. Cambridge follow-up

The repaired four-scene evaluation includes KingsCollege, ShopFacade, StMarysChurch, and OldHospital. The reported repairs replaced eight ShopFacade candidates and 24 OldHospital candidates using frozen support rules, and rebuilt aligned indices and features as required.

OldHospital's earlier 2,184 records on the old pool remain audit-only. The repaired 20-cell evaluation generated 3,640 records. Repaired-pool results are not retroactively labelled as a completed result on the original blocked pool.

## 5. Version boundaries

Do not combine:
- original-map outputs and rebuilt-map outputs;
- PRE_DENSE_FIX and unified-backend results;
- historical retained-pool outputs and future qualification-repair outputs;
- 20k-pool localization quality and 80k-pool construction times as one measured configuration;
- a different index's build time with an old index's localization quality without verifying the effective ordered inputs.

Source row numbers alone do not establish input equality after candidate replacement. Effective identities, row order, descriptor and XYZ arrays, map, frontend, backend, and randomness must match before reuse is claimed.

The source report hashes and run-level receipts are not deposited here. The public [SHA256SUMS](SHA256SUMS) covers the current summary files only.

