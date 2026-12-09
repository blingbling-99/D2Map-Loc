# Uploaded qualified-pool source files

[Back to evidence index](../../README.md)

These three author-uploaded files are preserved **byte-for-byte**, without editing or newline conversion. The checks below establish consistency of the received reports and statistics; they do not independently verify candidate support or recompute localization.

| File | Bytes | Role |
|---|---:|---|
| [FINAL_REPORT.md](FINAL_REPORT.md) | 6,480 | Final report, candidate repair, primary/absolute results, and run scope |
| [REBUTTAL_FACTS_EN.md](REBUTTAL_FACTS_EN.md) | 3,022 | English facts and stated statistical protocol |
| [PAIRED_COMPARISONS.csv](PAIRED_COMPARISONS.csv) | 693,020 | 4,608 paired-statistic rows, historical/repaired pools, scopes and block lengths |
| [UPLOAD_RECEIPT.json](UPLOAD_RECEIPT.json) | — | Received/public file hashes and exact verification scope |

## SHA-256 of the unchanged received files

```text
a93530abf192e2276c45574e5a74dc1b91f0a5d3b0a5de3f5cd32ff7729e89b4  FINAL_REPORT.md
1caf3f520d47a886c8774405b5de135f1aa2704ba62508e9e0d52baa14ab5ccf  REBUTTAL_FACTS_EN.md
444bf6372cbcc18463245841af0fd2e26a8ebbc73d867f6f101a91bbf31426ed  PAIRED_COMPARISONS.csv
```

These are hashes computed for the received files. The original run seal has not been uploaded, so matching these files to that seal has not been independently verified here.

## Reading the paired CSV

The main indoor comparison selects pool_version=repaired, scope=micro, block_frames=50, and metric=r1_pct. This yields eight comparisons. Other rows include scene-equal/per-scene results, 25/100-frame sensitivity, historical pools, and secondary endpoints.

The CSV contains contrast estimates and intervals, not per-query pose records or raw bootstrap samples. Its invalid-rate differences cannot independently determine absolute invalid counts; those counts are supplied in the final report.

The reports provide difference-in-differences intervals, but the separately named REPAIR_DIFFERENCE_IN_DIFFERENCES.csv is absent from this deposit. Only their point estimates were independently cross-checked against the historical/repaired contrasts.

## Scheduling wording

The final report uses “正式截止” for 10 December at 07:00 Beijing time and also lists a 15:00 statistics/materials deadline. In this experiment schedule, 07:00 is the internal computation cutoff and 15:00 is the materials-delivery target. These report timestamps are not independent evidence of a conference submission deadline.

## Missing underlying material

This deposit does not contain the full evidence ZIP, per-query records, pointwise support/selection files, the completed input matrix, environment records, or the original run seal. Those referenced filenames are not represented as deposited files.
