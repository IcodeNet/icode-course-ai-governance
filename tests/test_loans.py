"""Tests for the invented loan dataset that the fairness lessons share."""

import numpy as np

from course_support.loans import FEATURES, make_applications, split


def test_the_same_seed_gives_the_same_rows():
    first, second = make_applications(300, seed=3), make_applications(300, seed=3)
    assert np.array_equal(first.X, second.X)
    assert np.array_equal(first.approved, second.approved)
    assert np.array_equal(first.group, second.group)


def test_shapes_and_values():
    applications = make_applications(500)
    assert applications.X.shape == (500, len(FEATURES))
    assert set(np.unique(applications.group)) == {"A", "B"}
    assert set(np.unique(applications.approved)) <= {0, 1}
    assert set(np.unique(applications.would_repay)) <= {0, 1}


def test_repaying_does_not_depend_on_the_group():
    applications = make_applications()
    in_b = applications.group == "B"
    gap = applications.would_repay[~in_b].mean() - applications.would_repay[in_b].mean()
    assert abs(gap) < 0.05


def test_the_past_decisions_were_harder_on_group_b():
    applications = make_applications()
    in_b = applications.group == "B"
    assert applications.approved[~in_b].mean() - applications.approved[in_b].mean() > 0.2


def test_split_keeps_every_row_once():
    applications = make_applications(100)
    train, test = split(applications, test_share=0.3)
    assert (len(train), len(test)) == (70, 30)
    together = np.concatenate([train.X, test.X])
    assert sorted(map(tuple, together)) == sorted(map(tuple, applications.X))
