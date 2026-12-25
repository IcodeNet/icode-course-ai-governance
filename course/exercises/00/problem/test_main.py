"""Tests for Start here. They use the invented decision only."""

from main import DECISION, QUESTIONS, evidence_score, unanswered_questions

COMPLETE = {
    **DECISION,
    "owner": "Head of Lending",
    "fairness_check": {"selection_rate_gap": 0.03},
    "explanation": "Debt ratio above 0.40 lowered the score most.",
    "model_card": "model-card.md",
    "risk_category": "high",
    "impact_assessment": "dpia.md",
}


def test_the_bare_decision_answers_no_question():
    assert unanswered_questions(DECISION) == list(QUESTIONS)


def test_a_complete_record_answers_every_question():
    assert unanswered_questions(COMPLETE) == []


def test_an_empty_fact_does_not_count():
    record = {**COMPLETE, "owner": ""}
    assert unanswered_questions(record) == ["Who is accountable for this system?"]


def test_a_question_that_needs_two_facts_needs_both():
    record = {**COMPLETE}
    del record["impact_assessment"]
    assert unanswered_questions(record) == ["Which rules apply, and is it following them?"]


def test_the_order_follows_the_questions():
    record = {**DECISION, "explanation": "Debt ratio above 0.40."}
    assert unanswered_questions(record) == [q for q in QUESTIONS if q != "Why did it decide this?"]


def test_evidence_score_counts_the_answers():
    assert evidence_score(DECISION) == "0 of 5 questions answered"
    assert evidence_score(COMPLETE) == "5 of 5 questions answered"
