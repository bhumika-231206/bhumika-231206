# ML research notebook

A small, reproducible experiment collection. These are starter studies for review and extension, not claims of original published research or production performance.

## Experiment 01 — accuracy versus calibration

[Code](calibration_demo.py). A deterministic synthetic example showing why two classifiers can make exactly the same hard-label decisions but differ in probability quality. No external data, dependencies or model fitting.

Run:

```sh
python research/calibration_demo.py
```

Both sets have 80% classification accuracy; the 0.8/0.2 forecast has Brier score 0.16 and the overconfident 0.99/0.01 forecast has Brier score 0.1961. This toy example is deliberately constructed; it is not a result on real-world data. Investigate reliability diagrams and validation-set calibration next.

## Existing project research

- [QueueLess frozen evaluation](https://github.com/bhumika-231206/QueueLess/blob/main/docs/PHASE3D_REPORT.md)
- [Forecast scoring and probability calibration contribution](https://github.com/waaaaaaaowww/macro-brief-agent/pull/5)
- [ML leakage diagnostics contribution](https://github.com/sricharanreddycheruku/ml-failure-lab/pull/152)
