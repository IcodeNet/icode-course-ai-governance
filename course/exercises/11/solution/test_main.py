"""Tests for step 1.2. They use small hand-made arrays and the invented loan data."""

import numpy as np
import pytest

from course_support.loans import make_applications, split
from main import TOLERANCE, fairness_report, selection_rate, train_model, true_positive_rate, within_tolerance

GROUP = np.array(["A", "A", "A", "A", "B", "B", "B", "B"])
DECISIONS = np.array([1, 1, 1, 0, 1, 0, 0, 0])
WOULD_REPAY = np.array([1, 1, 0, 1, 1, 1, 0, 1])


def test_selection_rate_is_the_share_approved():
    assert selection_rate(DECISIONS, GROUP, "A") == 0.75
    assert selection_rate(DECISIONS, GROUP, "B") == 0.25


def test_selection_rate_of_an_empty_group_is_an_error():
    with pytest.raises(ValueError, match="No applicants in group C"):
        selection_rate(DECISIONS, GROUP, "C")


def test_true_positive_rate_counts_only_those_who_would_repay():
    # Group A: three would repay, and two of them were approved.
    assert true_positive_rate(DECISIONS, WOULD_REPAY, GROUP, "A") == pytest.approx(2 / 3)
    # Group B: three would repay, and one of them was approved.
    assert true_positive_rate(DECISIONS, WOULD_REPAY, GROUP, "B") == pytest.approx(1 / 3)


def test_true_positive_rate_needs_someone_who_would_repay():
    with pytest.raises(ValueError, match="No applicants who would repay in group B"):
        true_positive_rate(DECISIONS, np.zeros(8, dtype=int), GROUP, "B")


def test_the_report_holds_both_rates_and_both_differences():
    report = fairness_report(DECISIONS, WOULD_REPAY, GROUP)
    assert report["selection_rate"] == {"A": 0.75, "B": 0.25}
    assert report["true_positive_rate"] == pytest.approx({"A": 2 / 3, "B": 1 / 3})
    assert report["demographic_parity_difference"] == pytest.approx(0.5)
    assert report["equal_opportunity_difference"] == pytest.approx(1 / 3)


def test_the_report_lists_groups_in_name_order():
    group = np.array(["B", "A", "B", "A"])
    report = fairness_report(np.array([1, 1, 0, 1]), np.ones(4, dtype=int), group)
    assert list(report["selection_rate"]) == ["A", "B"]


def test_within_tolerance_checks_each_difference():
    assert TOLERANCE == 0.10
    report = {"demographic_parity_difference": 0.10, "equal_opportunity_difference": 0.25}
    assert within_tolerance(report) == {"demographic_parity_difference": True, "equal_opportunity_difference": False}
    assert within_tolerance(report, tolerance=0.3) == {
        "demographic_parity_difference": True,
        "equal_opportunity_difference": True,
    }


def test_the_model_trained_on_past_decisions_is_unfair_to_group_b():
    train, test = split(make_applications())
    decisions = train_model(train).predict(test.X)
    report = fairness_report(decisions, test.would_repay, test.group)
    assert report["selection_rate"]["A"] > report["selection_rate"]["B"]
    assert within_tolerance(report) == {"demographic_parity_difference": False, "equal_opportunity_difference": False}
