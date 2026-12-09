# Methods and statistical conventions

[Back to evidence index](README.md)

## Selector and baseline definitions

- **D²** selects original descriptor/XYZ rows offline. It normalizes descriptors for selection, chooses a mean-opposed initial row, and iteratively updates the largest similarity to selected rows. It retains original feature values and coordinates for localization.
- **k-means++ seeding** selects real candidate centers in descriptor space. Its stochastic objective differs from maximum-distance coverage.
- **Lloyd representatives** adds full Euclidean Lloyd clustering after seeding and projects each final cluster to a real landmark representative. The earlier study reported on 7 December produced exactly 10,000 nonempty clusters and 10,000 unique real representatives per cell.
- **Random** and **XYZ-FPS** are reported as additional reference methods where available. They are not substitutes for descriptor-space clustering baselines.

The earlier Lloyd study reported on 7 December, before the final indoor candidate repair, involved 33 clusterings, converging in 5–12 iterations. After representative projection, its pool-wide nearest-representative squared-distance objective decreased by 9.08%–17.24% relative to seeding. Its localization comparisons concern the historical indoor pools and the separate Cambridge follow-up; they are not results of the newly repaired indoor pools.

The exact experimental source commits, package versions, k-means++ local-trial setting, seed identifiers, and run receipts are not included in this snapshot. Public-core code is available at [selector.py](../d2map_loc/selector.py); it is not automatically a certificate of the experimental implementation revision.

## Relationship to farthest-first

For unit vectors, minimizing the maximum selected-vector dot product is equivalent to maximizing the distance to the nearest selected vector. This is an application of the classical farthest-first rule. The mean-opposed first center and fixed tie-breaking make a particular implementation reproducible under fixed numerical conditions; they do not establish a new k-center approximation theorem.

The public core keeps zero descriptors at zero. Those rows are not unit vectors. The unit-vector equivalence must not be extended to all retained rows without qualification.

Relevant original sources:

- T. F. Gonzalez, “Clustering to minimize the maximum intercluster distance,” Theoretical Computer Science 38, 293–306, 1985. [Paper](https://www.cs.columbia.edu/~verma/classes/uml/ref/clustering_minimize_intercluster_distance_gonzalez.pdf)
- D. Arthur and S. Vassilvitskii, “k-means++: The Advantages of Careful Seeding,” SODA 2007. [Paper](https://theory.stanford.edu/~sergei/papers/kMeansPP-soda.pdf)

## 7-Scenes aggregation and intervals

**9 December update:** The supplied final-run summary establishes all-query recall, three-seed metric averaging for seeding, and paired 95% intervals. The 50-frame/10,000-resample scheme below was the previously frozen protocol; its implementation in the newly sealed output has not yet been independently checked here. Current CSVs therefore label the new intervals as author-reported rather than claiming raw recomputation.

- All 17,000 official queries enter the primary strict-recall denominator.
- The displayed primary endpoint is query-weighted R@1 cm/1°.
- Each stochastic seed's metric is computed first; the three fixed seed metrics are then averaged.
- The previously frozen and historical reporting protocol uses common resampled queries across comparison arms, 50-frame blocks within sequences, and 10,000 bootstrap repetitions. The new output configuration remains to be checked from its sealed files.
- These intervals are conditional on the evaluated scenes, maps, candidate pools, and fixed seeds. They do not integrate uncertainty over all possible rebuilt maps or selector seeds.
- Invalid poses and complete-query coverage are reported separately. A valid numerical pose is not necessarily an accurate pose.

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

A smaller descriptor-space clustering objective is not automatically a smaller pose error. PnP inliers are also distinct from correspondences verified against ground-truth reprojections.

Figures and CSVs in this repository redraw or transcribe reported aggregates. They do not recompute a bootstrap distribution from raw query records.
