# Contribution and supporting evidence

[Back to evidence index](README.md) · [Responses by reviewer](REVIEWER_RESPONSES.md)

## Research contribution

D²Map-Loc provides offline selection of existing descriptor/XYZ pairs for a fixed searchable-landmark budget. It preserves the Gaussian representation and localization backend and requires no additional model training for selection. With fixed inputs, row order, and numerical environment, the public implementation is reproducible.

The normalized-descriptor selection rule applies classical farthest-first. The contribution is its use in budgeted Gaussian-map localization, together with controlled evidence for its design choices, localization behavior, and implementation cost.

## 1. The design choices have measured effects

The repaired pools contain only nonzero, normalizable descriptors with the training-fusion support documented in the deposited report. On all 17,000 official 7-Scenes queries:

| Component comparison | Strict-recall gain [95% paired interval], pp |
|---|---:|
| D²10k over NoNorm10k | +8.694 [+6.988, +10.459] |
| D²10k over OneShot10k | +1.471 [+0.482, +2.482] |

Both intervals remain positive with 25-, 50-, and 100-frame blocks. These comparisons substantiate descriptor normalization and iterative coverage updates within the evaluated selector.

[Source statistics](sources/qualified_pool_20261209/PAIRED_COMPARISONS.csv) · [Component analysis](DIAGNOSTICS.md)

## 2. Strong same-pool baselines define the observed operating point

At 10k landmarks, strict recall is 58.400% for D², 58.539% for k-means++ seeding, and 58.639% for Lloyd representatives. D²'s point estimate lies within 0.24 percentage points of both clustering baselines:

| D² minus comparator | Strict-recall difference [95% paired interval], pp |
|---|---:|
| Seeding10k | −0.139 [−0.722, +0.441] |
| Lloyd10k | −0.239 [−0.857, +0.384] |
| Seeding5k, comparing both methods at 5k | −0.010 [−1.094, +1.092] |

The point-estimate gaps describe the observed results; the intervals describe their conditional uncertainty. No equivalence or noninferiority margin was tested. All methods use the same qualified candidate pool and the same frozen localization backend within each scene.

[Complete comparisons and secondary endpoints](RESULTS.md)

## 3. The budget comparison identifies a useful selectable setting

D²10k uses half as many searchable landmarks as Full20k. Their reported R@5 cm/5° point estimates are both 99.259%; the paired difference is 0.000 [−0.153, +0.159] pp. At the primary, stricter 1 cm/1° threshold, D²10k is lower by 2.682 pp [1.917, 3.471].

Together, these endpoints show the observed budget tradeoff directly. They let a reader assess the 10k setting against the accuracy threshold relevant to the intended use. R@5 is a secondary endpoint and does not replace the primary strict-recall analysis.

[Absolute metrics](summaries/absolute_metrics.csv) · [Paired endpoints](summaries/qualified_pool_secondary_results.csv)

## 4. The outdoor follow-up broadens the empirical evidence

On the separate repaired four-scene Cambridge evaluation, D²10k has a scene-averaged median TE of 8.475 cm, versus 8.654 cm for seeding and 8.594 cm for Lloyd representatives.

The D²-minus-seeding difference is −0.178 cm [−0.324, −0.065], and remains negative on the common-valid query set: −0.165 cm [−0.327, −0.045]. The corresponding Lloyd comparisons are −0.118 [−0.268, +0.023] and −0.106 [−0.262, +0.035] cm. The reduction against seeding persists under both valid-query definitions, supporting the same conclusion under the two evaluated denominator choices.

TE uses each method's valid poses or the explicitly labelled 1,128-query intersection. All 1,158 official queries remain in recall and failure denominators. These are four-scene follow-up results using the same localization backend.

[Cambridge results and denominator sensitivity](RESULTS.md)

## 5. Offline construction is a separately measured implementation benefit

In the historical retained-pool single-core benchmark, constructing 10k-landmark indices from 80k candidates took 91.49 s/scene for D² versus 158.53 s for the measured seeding implementation. This is a 42.3% reduction in the measured build time. The comparison concerns the specified implementations; the seeding implementation explicitly constructs dense distances.

Historical 20k-to-10k selection reduced searchable-index storage by 49.99% and complete deployment assets by 4.42%. The full Gaussian and fixed backend assets remain, consistent with the method's target of reducing the searchable index.

These construction and storage measurements use historical inputs. They are reported separately from the newly repaired-pool localization results. Online timing has its own comparator, query subset, and uncertainty interval.

[Full construction, storage, and online measurements](COSTS.md)

## Evaluation protocol and source access

The indoor headline results use maps rebuilt from training-image observations at fixed public training-camera poses and calibration, replacing the original joint-SfM initialization that included test-image geometry. The final candidate repair applies the same support and descriptor rules to every selector. The report documents 140 complete scene/arm units and 340,000 new query solves.

The deposited final report, English facts, and 4,608-row paired-statistics CSV are available unchanged. The [source register](SOURCES.md) describes file availability and verification scope; the [statistical conventions](METHODS_AND_STATISTICS.md) distinguish point estimates, conditional intervals, component effects, and method comparisons.
