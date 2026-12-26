"""Step 1.2: measure whether Example Lender's loan model treats two groups alike.

Run it with `python main.py`. Every applicant is invented (see course_support/loans.py).
"""

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from course_support.loans import Applications, make_applications, split

# The largest gap between two groups' rates that this team accepts, as a share of applicants (0.10 is ten percentage
# points). It is a choice, written down once so that it can be reviewed, and not a legal limit: no law sets a number.
TOLERANCE = 0.10


def train_model(train: Applications):
    """Train a model that copies the past decisions. It never sees the group."""
    model = make_pipeline(StandardScaler(), LogisticRegression())
    model.fit(train.X, train.approved)
    return model


def selection_rate(decisions: np.ndarray, group: np.ndarray, name: str) -> float:
    """Return the share of applicants in group `name` whose decision is 1 (approved).

    Raise `ValueError("No applicants in group <name>")` when the group is empty.
    """
    raise NotImplementedError("Not implemented: selection_rate")


def true_positive_rate(decisions: np.ndarray, would_repay: np.ndarray, group: np.ndarray, name: str) -> float:
    """Return the share of applicants in group `name` who would repay and were approved.

    Raise `ValueError("No applicants who would repay in group <name>")` when there are none.
    """
    raise NotImplementedError("Not implemented: true_positive_rate")


def fairness_report(decisions: np.ndarray, would_repay: np.ndarray, group: np.ndarray) -> dict:
    """Return the fairness report for every group, sorted by name.

    The report is a dictionary:
    - "selection_rate": {group name: selection rate}
    - "true_positive_rate": {group name: true positive rate}
    - "demographic_parity_difference": the highest selection rate minus the lowest
    - "equal_opportunity_difference": the highest true positive rate minus the lowest
    """
    raise NotImplementedError("Not implemented: fairness_report")


def within_tolerance(report: dict, tolerance: float = TOLERANCE) -> dict[str, bool]:
    """Return, for each of the two differences in `report`, whether it is at most `tolerance`."""
    raise NotImplementedError("Not implemented: within_tolerance")


def main() -> None:
    train, test = split(make_applications())
    model = train_model(train)
    decisions = model.predict(test.X)
    print(f"Accuracy against who would really repay: {(decisions == test.would_repay).mean():.1%}")
    report = fairness_report(decisions, test.would_repay, test.group)
    for name in report["selection_rate"]:
        print(
            f"Group {name}: approved {report['selection_rate'][name]:.1%} of all applicants,"
            f" {report['true_positive_rate'][name]:.1%} of those who would repay"
        )
    for key, ok in within_tolerance(report).items():
        print(f"{key}: {report[key]:.3f} ({'within' if ok else 'over'} the tolerance of {TOLERANCE})")


if __name__ == "__main__":
    main()
