"""Start here: one automated loan decision, and the questions it cannot answer yet.

Run it with `python main.py`. Everything in it is invented.
"""

# The questions that a client, a regulator or the applicant can ask about one automated decision. Each question names
# the facts that a record must hold to answer it, and the lesson of this course that teaches how to produce them.
QUESTIONS = {
    "Who is accountable for this system?": ("owner",),
    "Is it fair to every group of applicants?": ("fairness_check",),
    "Why did it decide this?": ("explanation",),
    "What is the model for, and what are its limits?": ("model_card",),
    "Which rules apply, and is it following them?": ("risk_category", "impact_assessment"),
}

# One decision, as a typical first system records it: the inputs, the score and the outcome, and nothing else.
DECISION = {
    "applicant": "applicant-0042",
    "inputs": {"income_k": 27.5, "debt_ratio": 0.41, "missed_payments": 1},
    "score": 0.38,
    "outcome": "refused",
}


def unanswered_questions(record: dict) -> list[str]:
    """Return the questions in QUESTIONS that `record` cannot answer, in the order of QUESTIONS.

    A question is answered only when every fact it names is in the record and is not empty (not None, "" or {}).
    """
    missing = []
    for question, facts in QUESTIONS.items():
        if not all(record.get(fact) not in (None, "", {}, []) for fact in facts):
            missing.append(question)
    return missing


def evidence_score(record: dict) -> str:
    """Return how many questions the record answers, as "<answered> of <total> questions answered"."""
    answered = len(QUESTIONS) - len(unanswered_questions(record))
    return f"{answered} of {len(QUESTIONS)} questions answered"


def main() -> None:
    print(f"Decision: {DECISION['applicant']} was {DECISION['outcome']} with a score of {DECISION['score']}.")
    print(evidence_score(DECISION))
    for question in unanswered_questions(DECISION):
        print(f"  cannot answer: {question}")


if __name__ == "__main__":
    main()
