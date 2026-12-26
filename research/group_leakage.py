"""Deterministic synthetic leakage demonstration; no external datasets.

A memorization baseline uses group identity to predict a group-specific binary
label. Random-row splitting leaks identity across train/test; group holdout
measures performance on unseen groups. Not an empirical benchmark.
"""
from collections import defaultdict
from random import Random
from statistics import mean


def dataset(groups=120, rows_per_group=10, seed=42):
    rng = Random(seed)
    labels = [0, 1] * (groups // 2)
    if groups % 2:
        labels.append(0)
    rng.shuffle(labels)
    return [(group, labels[group]) for group in range(groups)
            for _ in range(rows_per_group)]


def split(rows, held_groups, seed=17):
    rng = Random(seed)
    if held_groups:
        groups = sorted({g for g, _ in rows})
        rng.shuffle(groups)
        test_groups = set(groups[:len(groups) // 5])
        return ([row for row in rows if row[0] not in test_groups],
                [row for row in rows if row[0] in test_groups])
    shuffled = list(rows)
    rng.shuffle(shuffled)
    n = len(shuffled) // 5
    return shuffled[n:], shuffled[:n]


def evaluate(train, test):
    by_group = defaultdict(list)
    for group, label in train:
        by_group[group].append(label)
    fallback = mean(label for _, label in train)
    probs = [mean(by_group[g]) if g in by_group else fallback for g, _ in test]
    return {"accuracy": mean(int(p >= .5) == y for p, (_, y) in zip(probs, test)),
            "brier": mean((p-y)**2 for p, (_, y) in zip(probs, test)),
            "test_rows": len(test),
            "overlap_groups": len(set(by_group) & {g for g, _ in test})}


def experiment():
    rows = dataset()
    return {name: evaluate(*split(rows, held)) for name, held in
            (("random row split", False), ("held-group split", True))}


if __name__ == "__main__":
    for name, metrics in experiment().items():
        print(name, metrics)
