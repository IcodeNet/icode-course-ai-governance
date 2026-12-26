"""Tests for step 1.3. They use small hand-made arrays and the invented loan data."""

import numpy as np
import pytest

from course_support.loans import make_applications, split
from main import (
    DEFAULT_THRESHOLD,
    TOLERANCE,
    decide_with_thresholds,
    fairness_report,
    reweighting_weights,
    threshold_for_rate,
    train_model,
)

# Group A: three approved, one refused. Group B: one approved, three refused.
GROUP = np.array(["A", "A", "A", "A", "B", "B", "B", "B"])
LABEL = np.array([1, 1, 1, 0, 1, 0, 0, 0])


def test_weights_follow_the_formula():
    # P(A) = P(B) = 0.5 and P(1) = P(0) = 0.5. P(A and 1) = 3/8, so its rows weigh 0.25 / (3/8) = 2/3.
    weights = reweighting_weights(GROUP, LABEL)
    assert weights == pytest.approx([2 / 3, 2 / 3, 2 / 3, 2, 2, 2 / 3, 2 / 3, 2 / 3])


def test_weights_add_up_to_the_number_of_rows():
    assert reweighting_weights(GROUP, LABEL).sum() == pytest.approx(len(LABEL))


def test_after_weighting_both_groups_have_the_same_weighted_approval_rate():
    weights = reweighting_weights(GROUP, LABEL)
    rate = {g: (weights * LABEL)[GROUP == g].sum() / weights[GROUP == g].sum() for g in ("A", "B")}
    assert rate["A"] == pytest.approx(rate["B"])


def test_data_that_is_already_balanced_keeps_weight_one():
    group = np.array(["A", "A", "B", "B"])
    assert reweighting_weights(group, np.array([1, 0, 1, 0])) == pytest.approx([1, 1, 1, 1])


def test_threshold_for_rate_approves_that_share():
    scores = np.array([0.9, 0.2, 0.7, 0.4, 0.6])
    assert threshold_for_rate(scores, 0.4) == 0.7  # k = 2: the two highest are 0.9 and 0.7
    assert threshold_for_rate(scores, 1.0) == 0.2
    assert threshold_for_rate(scores, 0.0) == float("inf")


def test_threshold_for_rate_rejects_a_rate_outside_zero_to_one():
    with pytest.raises(ValueError, match="rate must be between 0 and 1"):
        threshold_for_rate(np.array([0.5]), 1.5)


def test_each_group_is_judged_against_its_own_threshold():
    scores = np.array([0.6, 0.4, 0.3, 0.1])
    group = np.array(["A", "A", "B", "B"])
    decisions = decide_with_thresholds(scores, group, {"A": 0.5, "B": 0.2})
    assert decisions.tolist() == [1, 0, 1, 0]


def test_a_group_without_a_threshold_is_an_error():
    with pytest.raises(KeyError, match="B"):
        decide_with_thresholds(np.array([0.5, 0.5]), np.array(["A", "B"]), {"A": 0.5})


def test_both_fixes_reduce_the_gap_on_the_invented_loans():
    train, test = split(make_applications())
    model = train_model(train)
    before = fairness_report(model.predict(test.X), test.would_repay, test.group)

    reweighted = train_model(train, reweighting_weights(train.group, train.approved))
    after_weights = fairness_report(reweighted.predict(test.X), test.would_repay, test.group)
    assert after_weights["demographic_parity_difference"] < before["demographic_parity_difference"]
    assert after_weights["equal_opportunity_difference"] < before["equal_opportunity_difference"]

    train_scores = model.predict_proba(train.X)[:, 1]
    target = float((train_scores >= DEFAULT_THRESHOLD).mean())
    thresholds = {g: threshold_for_rate(train_scores[train.group == g], target) for g in ("A", "B")}
    decisions = decide_with_thresholds(model.predict_proba(test.X)[:, 1], test.group, thresholds)
    after_thresholds = fairness_report(decisions, test.would_repay, test.group)
    assert after_thresholds["demographic_parity_difference"] <= TOLERANCE
    assert after_thresholds["equal_opportunity_difference"] <= TOLERANCE
