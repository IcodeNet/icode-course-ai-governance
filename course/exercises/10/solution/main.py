"""Step 1.1: a risk register as code, for Example Lender's invented loan model.

Run it with `python main.py`.
"""

from dataclasses import dataclass, field

# Likelihood and impact are each scored on a five-point scale, the most common choice for a risk matrix:
# 1 rare or negligible, 2 unlikely or minor, 3 possible or moderate, 4 likely or major, 5 almost certain or severe.
SCALE = range(1, 6)

# Where the bands start, on the score of likelihood times impact (1 to 25). These are the team's choice, written down
# once here so that every risk is rated the same way. A score of 15 or more needs a control before release, for
# example "likely and major" (4 x 4 = 16) or "possible and severe" (3 x 5 = 15).
HIGH_FROM = 15
MEDIUM_FROM = 8


@dataclass(frozen=True)
class Risk:
    """One entry in a risk register: a thing that could go wrong, who it would hurt, and who answers for it."""

    id: str
    title: str
    harm: str  # who could be hurt, and how
    owner: str  # the one person or role accountable for this risk; "" means nobody yet
    likelihood: int  # 1 to 5, see SCALE
    impact: int  # 1 to 5, see SCALE
    controls: tuple[str, ...] = field(default=())  # what is done to make it less likely or less harmful


REGISTER = [
    Risk(
        "R1",
        "Good applicants in one group are refused more often",
        "Applicants from a protected group lose access to credit they would repay",
        "Head of Lending",
        likelihood=4,
        impact=5,
        controls=("Fairness test on every release (step 1.2)",),
    ),
    Risk(
        "R2",
        "Nobody can explain a refusal",
        "An applicant cannot challenge a decision; staff cannot spot a wrong one",
        "Head of Lending",
        likelihood=3,
        impact=4,
    ),
    Risk(
        "R3",
        "Personal data is kept longer than needed",
        "Applicants' financial details are exposed in a breach",
        "Data Protection Officer",
        likelihood=2,
        impact=4,
        controls=("Delete applications after the retention period",),
    ),
    Risk(
        "R4",
        "The model is used for a purpose it was not built for",
        "Existing customers are scored for credit-limit cuts without any test",
        "",
        likelihood=2,
        impact=3,
    ),
    Risk(
        "R5",
        "The model's accuracy falls as the economy changes",
        "More loans go to applicants who cannot repay, and fall into debt",
        "Head of Risk",
        likelihood=3,
        impact=3,
        controls=("Monthly comparison of predicted and actual repayments",),
    ),
]


def score(risk: Risk) -> int:
    """Return likelihood times impact (1 to 25).

    Raise `ValueError("<id>: likelihood and impact must each be 1 to 5")` when either is outside SCALE.
    """
    if risk.likelihood not in SCALE or risk.impact not in SCALE:
        raise ValueError(f"{risk.id}: likelihood and impact must each be 1 to 5")
    return risk.likelihood * risk.impact


def rating(risk: Risk) -> str:
    """Return "high" from HIGH_FROM, "medium" from MEDIUM_FROM, and "low" below that, on the risk's score."""
    value = score(risk)
    if value >= HIGH_FROM:
        return "high"
    if value >= MEDIUM_FROM:
        return "medium"
    return "low"


def problems(register: list[Risk]) -> list[str]:
    """Return what is wrong with the register, as one line per problem, in register order.

    For each risk, in this order:
    - `"<id>: no accountable owner"` when the owner is empty or only spaces;
    - `"<id>: high risk with no control"` when its rating is "high" and it has no controls.
    Then, once for each id that appears more than once, in order of first appearance: `"<id>: duplicate id"`.
    """
    found = []
    for risk in register:
        if not risk.owner.strip():
            found.append(f"{risk.id}: no accountable owner")
        if rating(risk) == "high" and not risk.controls:
            found.append(f"{risk.id}: high risk with no control")
    seen, repeated = set(), []
    for risk in register:
        if risk.id in seen and risk.id not in repeated:
            repeated.append(risk.id)
        seen.add(risk.id)
    found.extend(f"{risk_id}: duplicate id" for risk_id in repeated)
    return found


def top_risks(register: list[Risk], n: int) -> list[Risk]:
    """Return the `n` risks with the highest score, highest first. Equal scores keep their register order."""
    return sorted(register, key=score, reverse=True)[:n]


def main() -> None:
    print(f"{'Id':<4}{'Score':>6}  {'Rating':<8}{'Owner':<26}Risk")
    for risk in top_risks(REGISTER, len(REGISTER)):
        owner = risk.owner or "(nobody)"
        print(f"{risk.id:<4}{score(risk):>6}  {rating(risk):<8}{owner:<26}{risk.title}")
    print()
    for line in problems(REGISTER) or ["No problems found."]:
        print(line)


if __name__ == "__main__":
    main()
