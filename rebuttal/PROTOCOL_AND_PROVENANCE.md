# Protocol and provenance

[Back to evidence index](README.md)

**Updated 9 December 2026.** The final indoor candidate-repair run is reported complete. Original scientific files have not been deposited, so run completion and independent verification remain separate states.

## Evidence lineage

| Stage | Reported state | Current use |
|---|---|---|
| Original joint-SfM initialization | Test-image observations contributed geometry; original run remained BLOCKED_SPLIT_LEAKAGE | Withdrawn as training-observation-only evidence; retained for historical diagnosis |
| Seven maps rebuilt from training observations | Empty point sets; fixed public training-camera PGT/calibration; training-only triangulation and color recomputation | Map basis for subsequent indoor evaluations |
| Unified dense backend | Finite positive rendered-depth filtering applied consistently across arms | PRE_DENSE_FIX values are not mixed with unified values |
| Historical final-candidate audit | 1,630 of 140,000 retained rows lacked prescribed point-level support evidence | Qualification gap of the historical retained pools |
| Final indoor candidate-repair run | Authors report 140/140 cells and 340,000 new solutions completed and archived on 9 December | Two supplied D²-versus-seeding comparisons form the current indoor main table |
| Raw verification of final repair | Original reports, pointwise audit, indices, and sealed hashes not deposited here | Pending file transfer and verification; no independent certification |
| Cambridge repair | Reported replacements in ShopFacade and OldHospital, with training-support checks | Separate repaired four-scene follow-up, unchanged by the indoor update |

## 1. Original mapping problem and reconstruction

The original audit reported 1,558,718 initialization points, including 317,018 supported only by test-image observations (20.34%). A shared contaminated map is insufficient to establish a training-observation-only evaluation.

The reconstructed seven-scene maps reportedly used 26,000 training images, disjoint from 17,000 official test queries. Triangulation started from empty point sets at fixed public training-camera PGT, produced 1,291,271 points, and was followed by 30,000 Gaussian training steps per map.

This protocol conditions on the supplied public training-camera poses and calibration. It does not assert that every upstream process generating those public poses was independently isolated from all test data.

## 2. Historical candidate gap and latest repair status

The later scaling audit reported support for all 420,000 added rows, while 1,630 of 140,000 retained prefix rows lacked the prescribed evidence. Map-initialization provenance and final-candidate support are distinct audits.

The newest completion report states that the seven-scene candidate pools were repaired and all three scheduled evaluation layers completed. It does not supply:

- how many of the 1,630 rows were resolved by metadata recovery versus replacement;
- how many had zero descriptors or lacked positive-depth observations;
- pointwise support tables or final pool hashes;
- invalid-final-pose counts;
- all new arm-level estimates.

Accordingly, this snapshot does not claim that all 1,630 rows were replaced, were zero descriptors, had no training observations, or represented new test-image leakage.

The public selector leaves zero descriptors at zero after normalization. They are not unit vectors; standard dot-product/Euclidean farthest-first equivalence must be conditioned on unit norm.

## 3. Completion report received

| Field | Author-reported value |
|---|---:|
| Scheduled cells completed | 140 / 140 |
| Newly solved query records | 340,000 |
| Old-pose reuse | 0 |
| Missing / duplicate / extra queries | 0 / 0 / 0 |
| Execution exceptions | 0 |
| Invalid final poses | Not supplied |
| Solve completion | 2026-12-09 10:52, Asia/Shanghai |
| Statistics and archive completion | 2026-12-09 10:53, Asia/Shanghai |

Completeness and numerical pose validity are different properties. The reported zero execution-exception count does not imply zero invalid or inaccurate final poses.

## 4. Cambridge scope

The repaired follow-up contains four named scenes only. Eight ShopFacade and 24 OldHospital candidate replacements were reported under frozen support rules. OldHospital's original 2,184 records remain audit-only; the repaired 20-cell evaluation added 3,640 records.

The four-scene follow-up is not relabelled as the originally unavailable old-pool statistic. Its values and validity denominators remain unchanged in the present update.

## 5. Preserve version boundaries

The final indoor repair does not retroactively change:

- original BLOCKED_SPLIT_LEAKAGE records;
- PRE_DENSE_FIX results;
- historical retained-pool Lloyd, ablation, correspondence, or timing results;
- the provenance of prefixes used in the 80k construction benchmark;
- the separate Cambridge evaluation.

New accuracy cannot be paired with old construction or online timing as one measured configuration without matching effective inputs and implementation. Source row numbers alone cannot establish equality after candidate replacement.

The [8 December snapshot](https://github.com/blingbling-99/D2Map-Loc/tree/e66bdf6f8d088defaf3e6c22aaf51e55b6e42714/rebuttal) remains available. Public-file checksums identify the current publication bytes, not the source experiment seals.
