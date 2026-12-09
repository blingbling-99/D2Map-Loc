# Methods and statistical conventions

[Back to evidence index](README.md) · [Notation and numerical safeguards](REVIEWER_RESPONSES.md#1-to-85ad-application-definitions-numerical-safeguards-and-uncertainty)

## Selector and baseline definitions

- **D²** selects original descriptor/XYZ rows offline. It normalizes descriptors for selection, chooses a mean-opposed initial row, and iteratively updates the largest similarity to selected rows. It retains original feature values and coordinates for localization.
- **k-means++ seeding** selects real candidate centers in descriptor space. Its stochastic objective differs from maximum-distance coverage.
- **Lloyd representatives** adds full Euclidean Lloyd clustering after seeding and projects each final cluster to a real landmark representative. The earlier study reported on 7 December produced exactly 10,000 nonempty clusters and 10,000 unique real representatives per cell.
- **Random** and **XYZ-FPS** are reported as additional reference methods where available. They are not substitutes for descriptor-space clustering baselines.

The earlier Lloyd study reported on 7 December, before the final indoor candidate repair, involved 33 clusterings, converging in 5–12 iterations. After representative projection, its pool-wide nearest-representative squared-distance objective decreased by 9.08%–17.24% relative to seeding. Its localization comparisons concern the historical indoor pools and the separate Cambridge follow-up; they are not results of the newly repaired indoor pools.

The uploaded final-run facts specify stochastic selector seeds 0, 1, and 2. Exact experimental source commits, package versions, the k-means++ local-trial setting, and detailed run receipts are not included in this deposit. Public-core code is available at [selector.py](../d2map_loc/selector.py); it is not automatically a certificate of the experimental implementation revision.

## Relationship to farthest-first

For unit vectors, minimizing the maximum selected-vector dot product is equivalent to maximizing the distance to the nearest selected vector. This is an application of the classical farthest-first rule. The mean-opposed first center and fixed tie-breaking make a particular implementation reproducible under fixed numerical conditions; they do not establish a new k-center approximation theorem.

The generic public core keeps zero descriptors at zero, so they are not unit vectors. The newly repaired pools are reported to contain only nonzero normalizable descriptors. For those descriptors, the unit-vector equivalence applies after normalization; this does not make the historical zero-feature rows unit vectors.

Relevant original sources:

- T. F. Gonzalez, “Clustering to minimize the maximum intercluster distance,” Theoretical Computer Science 38, 293–306, 1985. [Paper](https://www.cs.columbia.edu/~verma/classes/uml/ref/clustering_minimize_intercluster_distance_gonzalez.pdf)
- D. Arthur and S. Vassilvitskii, “k-means++: The Advantages of Careful Seeding,” SODA 2007. [Paper](https://theory.stanford.edu/~sergei/papers/kMeansPP-soda.pdf)

## 7-Scenes aggregation and intervals

The uploaded final report, English facts, and paired-statistics CSV agree on the following conventions. These describe the received statistical output; raw query/bootstrap computation has not been independently rerun here.

- All 17,000 official queries enter the primary strict-recall denominator.
- The primary endpoint is query-micro R@1 cm/1°.
- Each stochastic method's metric is computed independently for seeds 0, 1, and 2 before equal seed averaging.
- Main intervals use 10,000 common resamples of 50-frame blocks within sequences. The uploaded CSV records bootstrap RNG seed 20261203.
- Sensitivity intervals use 25- and 100-frame blocks. The frozen 50-frame setting remains primary even when a sensitivity interval changes its zero-crossing conclusion.
- Intervals condition on the evaluated scenes, maps, candidate pools, and fixed seeds. They do not integrate uncertainty over arbitrary map reconstructions or selector seeds.
- Invalid poses remain recall failures; TE/RE and their tails use valid poses. Absolute valid/invalid counts come from the final report, not from the pairwise invalid-rate differences alone.
- The repair-effect point estimates are cross-checked against historical/repaired contrasts. Their difference-in-differences intervals are report-derived; the separately named source CSV and raw queries were not uploaded.

The uploaded paired CSV has 4,608 unique rows spanning eight contrasts, historical/repaired pools, query-micro/scene-equal/per-scene scopes, three block lengths, and the supplied endpoints. Not every tail endpoint is present at every block length; missing cells are not inferred.

## Cambridge aggregation and intervals

- The scope contains four scenes and 1,158 official queries.
- For the displayed translation endpoint, compute the median within each scene and seed, average the three seed metrics where applicable, then weight the four scenes equally.
- The primary displayed TE analysis uses each method's valid final poses.
- A sensitivity analysis uses the common-valid intersection of D² and all three seeds of both clustering baselines (1,128 queries).
- Recall and failure-rate denominators remain all 1,158 queries.
- Reported 95% intervals use 5,000 paired whole-acquisition-sequence resamples within scenes.
- The small number of sequences per scene and the repaired follow-up scope limit extrapolation beyond this evaluation.

## Interpretation

A paired interval spanning zero does not prove equality or noninferiority. The reported intervals are endpoint-specific, conditional comparisons; this snapshot makes no family-wide guarantee across all explored metrics.

Descriptor-space objectives, final pose errors, solver inliers, and ground-truth-verified correspondences measure different aspects of the pipeline and are reported separately. The uploaded statistical CSV also contains a catastrophic-rate field; the threshold is not explicitly specified in these three source files, so a threshold-specific claim requires the original protocol.

The source CSV is preserved unchanged; derived tables extract its estimates or transcribe report-rounded absolute values. Figure scripts read the deposited indoor statistics and the separately scoped Cambridge summaries. No bootstrap distribution is recomputed from raw query records.
