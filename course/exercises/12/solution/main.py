"""Lesson 3: reduce the bias in Example Lender's loan model, and measure each fix.

Run it with `python main.py`. Every applicant is invented (see course_support/loans.py).
"""

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from course_support.loans import Applications, make_applications, split

# The same tolerance as lesson 2: the largest gap between two groups' rates that this team accepts.
TOLERANCE = 0.10

# The probability from which the model approves, when one threshold is used for everyone. 0.5 is scikit-learn's
# default for `predict`: approve when approval is more likely than refusal.
DEFAULT_THRESHOLD = 0.5


def train_model(train: Applications, weights: np.ndarray | None = None):
    """Train a model on the past decisions. `weights` gives each training row its weight; None weighs all rows as 1."""
    model = make_pipeline(StandardScaler(), LogisticRegression())
    model.fit(train.X, train.approved, logisticregression__sample_weight=weights)
    return model


def fairness_report(decisions: np.ndarray, would_repay: np.ndarray, group: np.ndarray) -> dict:
    """Lesson 2's report: selection and true positive rates per group, and the two differences."""
    names = sorted(str(name) for name in np.unique(group))
    selection = {name: float(decisions[group == name].mean()) for name in names}
    positive = {name: float(decisions[(group == name) & (would_repay == 1)].mean()) for name in names}
    return {
        "selection_rate": selection,
        "true_positive_rate": positive,
        "demographic_parity_difference": max(selection.values()) - min(selection.values()),
        "equal_opportunity_difference": max(positive.values()) - min(positive.values()),
    }


def reweighting_weights(group: np.ndarray, label: np.ndarray) -> np.ndarray:
    """Return one weight per row, so that the label no longer depends on the group in the weighted data.

    The weight of a row in group g with label y is P(g) * P(y) / P(g and y): the share of rows in group g, times the
    share of rows with label y, divided by the share of rows that have both. Every combination that appears in the data
    gets a weight; the weights of all rows add up to the number of rows.
    """
    weights = np.zeros(len(label), dtype=float)
    for name in np.unique(group):
        for value in np.unique(label):
            both = (group == name) & (label == value)
            if both.any():
                weights[both] = (group == name).mean() * (label == value).mean() / both.mean()
    return weights


def threshold_for_rate(scores: np.ndarray, rate: float) -> float:
    """Return the threshold that approves the share `rate` of these scores.

    Sort the scores from highest to lowest and count k = round(rate * number of scores). The threshold is the k-th
    highest score, so that `scores >= threshold` approves k of them (more only when scores are tied). When k is 0,
    return a value above the highest score, `float("inf")`, so that nobody is approved.
    Raise `ValueError("rate must be between 0 and 1")` when `rate` is outside 0 to 1.
    """
    if not 0 <= rate <= 1:
        raise ValueError("rate must be between 0 and 1")
    k = round(rate * len(scores))
    if k == 0:
        return float("inf")
    return float(np.sort(scores)[::-1][k - 1])


def decide_with_thresholds(scores: np.ndarray, group: np.ndarray, thresholds: dict[str, float]) -> np.ndarray:
    """Return 1 (approve) for each row whose score is at least its own group's threshold, otherwise 0.

    Raise `KeyError` naming the group when a group in `group` has no threshold.
    """
    decisions = np.zeros(len(scores), dtype=int)
    for name in np.unique(group):
        name = str(name)
        if name not in thresholds:
            raise KeyError(name)
        in_group = group == name
        decisions[in_group] = (scores[in_group] >= thresholds[name]).astype(int)
    return decisions


def show(label: str, decisions: np.ndarray, test: Applications) -> None:
    report = fairness_report(decisions, test.would_repay, test.group)
    rates = ", ".join(f"{name} {rate:.0%}" for name, rate in report["selection_rate"].items())
    print(
        f"{label:<22} approved: {rates}; parity gap {report['demographic_parity_difference']:.3f};"
        f" opportunity gap {report['equal_opportunity_difference']:.3f};"
        f" right about who repays {(decisions == test.would_repay).mean():.1%}"
    )


def main() -> None:
    train, test = split(make_applications())
    model = train_model(train)
    show("Before", model.predict(test.X), test)

    reweighted = train_model(train, reweighting_weights(train.group, train.approved))
    show("Reweighted", reweighted.predict(test.X), test)

    # The thresholds are chosen on the training rows and checked on the test rows, which the choice never saw.
    # One target for every group: the share that the first model approves overall, so the lender lends about as much.
    train_scores = model.predict_proba(train.X)[:, 1]
    target = float((train_scores >= DEFAULT_THRESHOLD).mean())
    thresholds = {
        str(name): threshold_for_rate(train_scores[train.group == name], target) for name in np.unique(train.group)
    }
    test_scores = model.predict_proba(test.X)[:, 1]
    show("Threshold per group", decide_with_thresholds(test_scores, test.group, thresholds), test)
    print("Thresholds: " + ", ".join(f"{name} {value:.2f}" for name, value in thresholds.items()))


if __name__ == "__main__":
    main()
