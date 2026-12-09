# Source register and artifact deposit

[Back to evidence index](README.md)

**Updated 9 December 2026.** Three files from the completed qualified-pool run are now deposited unchanged. The other source families remain available only as previously supplied summaries.

## Source register

| Source ID | Experiment material | Deposited material |
|---|---|---|
| S01 | Unified-backend 7-Scenes 5k, reported 6 December | Summary only |
| S02 | CPU quality/cost bridge, repaired Cambridge follow-up, sparse-to-final analysis, reported 6 December | Summary only |
| S03 | Earlier Lloyd representative study, reported 7 December | Summary only; historical indoor pools and separate Cambridge |
| S04 | CPU scaling and Cambridge validity sensitivity, reported 8 December | Summary only |
| S05 | Training-observation rebuild, original initialization audit, historical tail replay | Summary only |
| S06 | Earlier component and initialization results | Summary only; current NoNorm/OneShot use S07 |
| **S07** | **Final qualified-pool evaluation, reported 9 December** | **FINAL_REPORT.md, REBUTTAL_FACTS_EN.md, PAIRED_COMPARISONS.csv** |

Open the [S07 source directory](sources/qualified_pool_20261209/README.md) for original uploaded files, byte sizes, SHA-256 values, and the upload receipt.

## Checks performed for S07

- Preserved each received attachment byte-for-byte, including CSV line endings.
- Parsed 4,608 paired-statistic rows with 15 columns and unique comparison/scope/block/pool/metric keys.
- Checked finite estimates/endpoints and the reported 10,000 finite draws for every row.
- Matched all eight repaired-pool primary contrasts across the CSV, final report, and English facts.
- Checked candidate-classification totals across the two reports.
- Checked repair-effect point estimates by subtracting historical and repaired contrasts on the same endpoint.
- Kept report-only difference-in-differences intervals distinct from independently computed intervals.
- Inspected the deposited text for private absolute paths, local service links, and credentials.

The original run seal, pointwise support files, raw per-query outputs, source indices, full environment records, and separate difference-in-differences CSV are not part of this three-file upload. No claim is made that these checks independently reproduce the experiments or verify the original run seal.

## Public tables and figures

The files under summaries/ are derived extracts or transcriptions with explicit source labels. They are not all byte-identical copies of the experiment's own summary tables. The source CSV itself is copied unchanged under sources/qualified_pool_20261209/.

For S07, primary estimates retain CSV precision; absolute metrics and repair-effect intervals retain the precision of the final report. Cambridge values retain their previous author-reported source status. Figure scripts read the deposited CSV for indoor estimates and the existing summary CSV for Cambridge.

In derived CSVs, underlying_artifacts_available=true for S07 means the cited report/statistical source is deposited. It does not mean that per-query records or pointwise support files are available. The verification_level and manifest make that distinction explicit.

## Hash interpretation and future deposits

The uploaded-file and public-copy hashes identify those received bytes. They do not substitute for the original run's sealed manifest. No run-seal hash has been invented.

If further scientific files are deposited, record their original source names, run identifier, byte sizes, original sealed hashes where provided, public-copy hashes, and checks actually performed. Any redaction must be disclosed and must not be described as a byte-identical copy.

Original historical snapshots remain in Git history. The reviewer-addressed response and guide use anonymous reviewer codes and author-written paraphrases of their questions, as requested by the author. Full review text, original review screenshots, reviewers' real identities, editor credentials, and dataset imagery are not deposited.

The numerical-safeguard explanation links the inspected public selector revision and official PyTorch documentation. The related-work explanation links the SplatLoc authors' project and the official CVPR SceneSqueezer paper. These are external method references, not additional experiment artifacts or matched localization comparisons.
