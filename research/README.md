# ML research notebook

A small, reproducible experiment collection. These are starter studies for review and extension, not claims of original published research or production performance.

## Experiment 01 — accuracy versus calibration

[Code](calibration_demo.py). A deterministic synthetic example showing why two classifiers can make exactly the same hard-label decisions but differ in probability quality. No external data, dependencies or model fitting.

Run:

```sh
python research/calibration_demo.py
```

Both sets have 80% classification accuracy; the 0.8/0.2 forecast has Brier score 0.16 and the overconfident 0.99/0.01 forecast has Brier score 0.1961. This toy example is deliberately constructed; it is not a result on real-world data. Investigate reliability diagrams and validation-set calibration next.

## Experiment 02 — group leakage and evaluation splits

[Code](group_leakage.py) · [Regression tests](../tests/test_research_leakage.py). A deterministic synthetic study with 1,200 observations across 120 groups. Each group has a fixed binary label; a memorization baseline learns group-specific labels and falls back to the training prevalence for unfamiliar groups.

Run:

```sh
python research/group_leakage.py
python -m unittest discover -s tests -v
```

| Evaluation | Test observations | Overlapping groups | Accuracy | Brier score |
| --- | ---: | ---: | ---: | ---: |
| Random row split | 240 | 106 | 100% | 0.000 |
| Held-group split | 240 | 0 | 50% | 0.250 |

This deliberately constructed example shows why repeated measurements from the same entity must be separated when generalization to unseen entities is the goal. It is not a real-world benchmark or a claim about QueueLess performance. No external dependencies or datasets are required.

## Existing project research

- [QueueLess frozen evaluation](https://github.com/bhumika-231206/QueueLess/blob/main/docs/PHASE3D_REPORT.md)
- [Forecast scoring and probability calibration contribution](https://github.com/waaaaaaaowww/macro-brief-agent/pull/5)
- [ML leakage diagnostics contribution](https://github.com/sricharanreddycheruku/ml-failure-lab/pull/152)
