"""Deterministic teaching example; not an empirical ML benchmark."""
from statistics import mean


def scores(confidence):
    labels = [1]*8 + [0]*2 + [0]*8 + [1]*2
    probabilities = [confidence]*10 + [1-confidence]*10
    accuracy = mean(int(p >= 0.5) == y for p,y in zip(probabilities,labels))
    brier = mean((p-y)**2 for p,y in zip(probabilities,labels))
    return accuracy,brier


if __name__ == "__main__":
    for c in (0.8, 0.99):
        accuracy, brier = scores(c)
        print(f"confidence={c:.2f} accuracy={accuracy:.2f} Brier={brier:.4f}")
