# Reviewer-addressed author response

[Evidence index](README.md) · [Detailed reviewer responses](REVIEWER_RESPONSES.md) · [Plain-text submission copy](RESPONSE_SUBMISSION.txt)

**Working author response, updated 9 December 2026; not submitted.**

**Body length: 396 whitespace-delimited words**, including the reviewer labels and GitHub URL. The plain-text file contains only the submission body. Check the private form's own counter when pasting.

The response prioritizes the clarity/statistics questions from 85AD and groups the shared contribution, baseline and outdoor-validation questions from 284F, 0D18 and 661E. The [detailed page](REVIEWER_RESPONSES.md) maps the remaining initialization, geometry, tail and resource questions to their evidence. Original review screenshots and verbatim review text are not deposited.

The essential findings are stated in the response itself; the linked GitHub evidence supplies the detailed tables and explanations.

---

**85AD, 284F — Clarity.** Our aim is to estimate a query camera's pose using a smaller searchable map. We retain K existing descriptor/XYZ pairs offline, preserving the Gaussian scene and localization backend. M denotes the searchable map; M_{S_K} contains its K selected pairs. Public-code ε_d=float32-tiny and ε_μ=10^-12 protect descriptor/mean normalization against division by zero. We will expand the introduction and Fig.3 caption with definitions, axes, units, thresholds and interpretation.

**All reviewers — Protocol and uncertainty.** We replaced joint-SfM initialization containing test-image geometry with training-observation maps at fixed public training-camera poses. All selectors share qualified pools with positive-depth training support. Indoor results cover all 17,000 queries; stochastic metrics are computed per seed, then averaged across three seeds. Indoor brackets give paired 95% intervals from 10,000 within-sequence, 50-frame block resamples.

**284F, 0D18, 661E — Contribution and baselines.** D² applies classical farthest-first to normalized descriptors. Our contribution is a training-free selection module for budgeted localization, preserving original descriptor/geometry identities. Normalization and iterative updates improve strict R@1cm/1° by +8.694 [6.988, 10.459] and +1.471 [0.482, 2.482] percentage points against their ablations; intervals remain positive at 25/50/100-frame blocks. At 10k, D² reaches 58.400%; differences versus same-pool k-means++ seeding and full Lloyd representatives are −0.139 [−0.722, +0.441] and −0.239 [−0.857, +0.384] points. D²'s point estimate is within 0.24 points of both. Mean-based initialization supplies a fixed starting rule; accuracy effects are reported separately.

**284F, 0D18, 661E — Outdoor validation.** The separate repaired four-scene Cambridge follow-up gives D²-minus-seeding median TE −0.178 [−0.324, −0.065] cm, and −0.118 [−0.268, +0.023] versus Lloyd, using scene-averaged medians and whole-sequence resampling. The seeding result persists on 1,128 jointly valid queries; all 1,158 remain in recall/failure denominators. Outdoor validation uses the same backend.

**661E — Mechanism and positioning.** Historical diagnostics separate matches within 5 pixels of GT projection (D²/seeding: 618.2/625.3) from PnP inliers (1345.7/1334.8), distinguishing geometric correctness from solver consensus. SplatLoc combines learned descriptors with landmark selection; SceneSqueezer learns selection and quantization; D² selects existing pairs without additional training.

**4C1F, 284F, 0D18, 661E — Budgets and cost.** At 5k, D²-minus-seeding strict recall is −0.010 [−1.094, +1.092] points; versus Random, +1.271 [−0.100, +2.659]. Per-scene errors, tails and failures are reported. Historical 20k-to-10k storage reductions are 49.99% for the searchable index and 4.42% overall. Historical single-core 80k-to-10k construction takes 91.49 seconds/scene for D² versus 158.53 for the measured dense-distance seeding implementation. Online timing is reported separately.

Evidence and detailed reviewer responses: [https://github.com/blingbling-99/D2Map-Loc/tree/rebuttal-evidence-20261208/rebuttal](https://github.com/blingbling-99/D2Map-Loc/tree/rebuttal-evidence-20261208/rebuttal)
