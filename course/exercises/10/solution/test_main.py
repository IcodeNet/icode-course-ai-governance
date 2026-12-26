"""Tests for step 1.1. They use invented risks only."""

import pytest

from main import HIGH_FROM, MEDIUM_FROM, REGISTER, Risk, problems, rating, score, top_risks


def risk(id="X1", owner="Owner", likelihood=1, impact=1, controls=()):
    return Risk(id, "A risk", "Someone is harmed", owner, likelihood, impact, controls)


def test_score_is_likelihood_times_impact():
    assert score(risk(likelihood=4, impact=5)) == 20
    assert score(risk(likelihood=1, impact=1)) == 1


@pytest.mark.parametrize("likelihood, impact", [(0, 3), (3, 6), (-1, 1)])
def test_score_rejects_values_outside_the_scale(likelihood, impact):
    with pytest.raises(ValueError, match="X1: likelihood and impact must each be 1 to 5"):
        score(risk(likelihood=likelihood, impact=impact))


def test_the_bands_start_where_the_constants_say():
    assert (HIGH_FROM, MEDIUM_FROM) == (15, 8)
    assert rating(risk(likelihood=3, impact=5)) == "high"  # 15, the lowest high score
    assert rating(risk(likelihood=5, impact=5)) == "high"  # 25, the highest score
    assert rating(risk(likelihood=2, impact=4)) == "medium"  # 8, the lowest medium score
    assert rating(risk(likelihood=3, impact=4)) == "medium"  # 12, the top score below 15 on this scale
    assert rating(risk(likelihood=1, impact=5)) == "low"  # 5
    assert rating(risk(likelihood=1, impact=1)) == "low"  # 1, the lowest score


def test_a_risk_without_an_owner_is_a_problem():
    assert problems([risk(id="A", owner="")]) == ["A: no accountable owner"]
    assert problems([risk(id="B", owner="   ")]) == ["B: no accountable owner"]


def test_a_high_risk_needs_a_control():
    assert problems([risk(id="H", likelihood=4, impact=4)]) == ["H: high risk with no control"]
    assert problems([risk(id="H", likelihood=4, impact=4, controls=("A test",))]) == []


def test_a_medium_risk_without_a_control_is_allowed():
    assert problems([risk(likelihood=3, impact=3)]) == []


def test_both_problems_of_one_risk_are_listed_owner_first():
    assert problems([risk(id="Z", owner="", likelihood=5, impact=5)]) == [
        "Z: no accountable owner",
        "Z: high risk with no control",
    ]


def test_duplicate_ids_are_listed_once_after_the_other_problems():
    register = [risk(id="D"), risk(id="E", owner=""), risk(id="D"), risk(id="D")]
    assert problems(register) == ["E: no accountable owner", "D: duplicate id"]


def test_top_risks_are_highest_first_and_ties_keep_their_order():
    register = [risk(id="low", likelihood=1, impact=2), risk(id="tie1", likelihood=3), risk(id="top", likelihood=5)]
    register.append(risk(id="tie2", impact=3))
    assert [r.id for r in top_risks(register, 3)] == ["top", "tie1", "tie2"]


def test_the_example_register_finds_the_risk_with_no_owner():
    assert problems(REGISTER) == ["R4: no accountable owner"]
    assert [r.id for r in top_risks(REGISTER, 2)] == ["R1", "R2"]
