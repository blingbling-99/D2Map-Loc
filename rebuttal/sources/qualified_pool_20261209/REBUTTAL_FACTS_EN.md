# Rebuttal facts for the qualified-pool follow-up

We audited 140,000 searchable rows on seven training-observation Gaussian maps, conditioned on public training-camera PGT and calibration. Across the original pools, 1,630 rows lacked qualifying training support. Of these, 627 had all-zero descriptors and 1,003 were nonzero. Ten additional rows had native training visibility but no positive-depth positive-weight fusion observation, including five with nonzero stored features.

Using the frozen training-only extension order, we replaced 1,640 original slots and preserved the other 138,360 slots byte-for-byte. Every repaired pool contains exactly 20,000 distinct real landmarks with finite coordinates, a nonzero normalizable descriptor and positive-depth positive-weight training fusion evidence. All evaluated methods within a scene share this pool.

The admitted evaluations comprise 340,000 official query records across 140 complete scene/arm units. Of these records, 340,000 were solved on the repaired inputs and 0 were reused after exact identity checks.

On the repaired pools, D²10k minus KMeansPP10k in strict recall was -0.139 [-0.722, +0.441] percentage points.
The change in this paired contrast from the historical pools was -0.004 [-0.657, +0.635] points.
On the repaired pools, D²10k minus Lloyd10k in strict recall was -0.239 [-0.857, +0.384] percentage points.
The change in this paired contrast from the historical pools was -0.190 [-0.765, +0.386] points.
On the repaired pools, D²10k minus Random10k in strict recall was +0.214 [-0.594, +1.024] percentage points.
The change in this paired contrast from the historical pools was -0.239 [-0.616, +0.157] points.
On the repaired pools, D²10k minus Full20k in strict recall was -2.682 [-3.471, -1.917] percentage points.

On the repaired pools, D²5k minus KMeansPP5k in strict recall was -0.010 [-1.094, +1.092] percentage points.
The change in this paired contrast from the historical pools was +0.092 [-0.863, +1.049] points.
On the repaired pools, D²5k minus Random5k in strict recall was +1.271 [-0.100, +2.659] percentage points.
The change in this paired contrast from the historical pools was +0.176 [-0.473, +0.851] points.

On the repaired pools, D²10k minus NoNorm10k in strict recall was +8.694 [+6.988, +10.459] percentage points.
On the repaired pools, D²10k minus OneShot10k in strict recall was +1.471 [+0.482, +2.482] percentage points.

All recall comparisons use the same 17,000 official queries per arm. Randomized methods average seed-level metrics over seeds 0, 1 and 2. Intervals are paired 95% intervals from 10,000 common resamples of 50-frame blocks within sequences. Invalid poses count as recall failures. Error summaries condition on valid poses.

This follow-up measures the overall candidate repair, including the new landmarks and any resulting changes in the selection trajectory. It does not isolate a zero-descriptor effect. No result on the repaired pool is claimed for XYZ-FPS, RandomInit or Native-KC.
