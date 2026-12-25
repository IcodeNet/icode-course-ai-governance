"""An invented loan-application dataset for the fairness lessons.

Every value is made up by a random-number generator with a fixed seed, so the same call always returns the same
rows. No row describes a real person.

The story behind the numbers: an invented lender, called Example Lender in this course, wants a model that
approves or refuses personal loans. Its only training data is its own past decisions, and those decisions were
harder on applicants from group B than on equally good applicants from group A. The dataset keeps two answers for
every applicant:

- ``approved``: what the lender's staff decided in the past. A model trained on it learns their habits, unfair
  ones included.
- ``would_repay``: whether the applicant would in fact have repaid. It depends only on money and history, never on
  the group. The lessons use it to ask whether the model treats equally good applicants equally.

``group`` stands for a protected characteristic, such as age band or ethnicity: a fact about a person that the law
says must not be the reason for worse treatment. It is "A" or "B" here, so no real group is described.
"""

from dataclasses import dataclass

import numpy as np

# The five facts that a model may use. `group` is kept apart and is never one of them.
FEATURES = ("income_k", "debt_ratio", "missed_payments", "years_at_address", "area_score")

# How much harder the past decisions were on group B: the score that an applicant from group B needed was this many
# points higher. The score itself is built in `make_applications` from income, debt and missed payments.
PAST_PENALTY_FOR_B = 1.0

# The share of applicants in group B. A minority group is the usual case for a fairness test.
SHARE_IN_B = 0.3


@dataclass(frozen=True)
class Applications:
    """Invented loan applications: one row per applicant."""

    X: np.ndarray  # the features, one column per name in FEATURES
    approved: np.ndarray  # 1 when the lender approved the loan in the past, otherwise 0
    would_repay: np.ndarray  # 1 when the applicant would have repaid, otherwise 0
    group: np.ndarray  # "A" or "B"

    def __len__(self) -> int:
        return len(self.approved)

    def rows(self, index: np.ndarray) -> "Applications":
        """The applicants at `index` (an array of row numbers or a true/false mask), as a new Applications."""
        return Applications(self.X[index], self.approved[index], self.would_repay[index], self.group[index])


def make_applications(n: int = 2000, seed: int = 7) -> Applications:
    """Return `n` invented applications. The same `n` and `seed` always give the same rows."""
    rng = np.random.default_rng(seed)
    in_b = rng.random(n) < SHARE_IN_B
    group = np.where(in_b, "B", "A")

    # Annual income in thousands of pounds, and the share of monthly income already spent on other debts.
    income_k = np.round(rng.lognormal(mean=np.log(32), sigma=0.35, size=n), 1)
    debt_ratio = np.round(rng.beta(2, 5, size=n), 3)
    # Missed payments on other credit in the last two years.
    missed_payments = rng.poisson(0.6, size=n)
    years_at_address = rng.integers(0, 21, size=n)
    # A score for the applicant's area. It says nothing about repaying, but it is lower on average for group B, so a
    # model can use it to tell the groups apart: a proxy (a stand-in) for the group.
    area_score = np.round(np.clip(rng.normal(np.where(in_b, 3.5, 6.5), 0.8), 0, 10), 1)

    # How strong an application really is. Repaying depends on this alone, never on the group.
    strength = (income_k - 32) / 10 - 4 * (debt_ratio - 0.3) - 0.8 * missed_payments + 0.6
    would_repay = (strength + rng.normal(0, 0.6, size=n) > 0).astype(int)

    # The past decisions: the same strength, judged by people who were harder on group B.
    approved = (strength - PAST_PENALTY_FOR_B * in_b + rng.normal(0, 0.6, size=n) > 0).astype(int)

    X = np.column_stack([income_k, debt_ratio, missed_payments, years_at_address, area_score]).astype(float)
    return Applications(X=X, approved=approved, would_repay=would_repay, group=group)


def split(applications: Applications, test_share: float = 0.3, seed: int = 7) -> tuple[Applications, Applications]:
    """Split into a training part and a test part. `test_share` is the share of rows kept back for testing."""
    order = np.random.default_rng(seed).permutation(len(applications))
    cut = int(len(applications) * (1 - test_share))
    return applications.rows(order[:cut]), applications.rows(order[cut:])
