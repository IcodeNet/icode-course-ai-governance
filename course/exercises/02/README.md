# Measuring bias

## Concept

Lesson 1 ended with Example Lender's top risk, R1: good applicants in one group may be refused more often. Its control was "a fairness test on every release", and nobody has written it yet. A risk you cannot measure is a risk you cannot manage, so this lesson turns R1 into numbers.

Example Lender has only one source of training data: its own past decisions. Those decisions were made by people, and they were harder on group B than on equally good applicants from group A. The model you train never sees the group. You will find out whether it is fair anyway.

## Theory

**The data.** `course_support/loans.py` makes 2,000 invented applications with a fixed seed, so everyone gets the same rows. Each has five facts that the model may use: income, the share of income already spent on debt (`debt_ratio`), missed payments, years at the address, and a score for the applicant's area. Each also has a **group**, "A" or "B", standing for a protected characteristic such as age band or ethnicity. And it has two answers:

| Column | What it means | What it is for |
|---|---|---|
| `approved` | What the lender's staff decided in the past | Training: it is all a real lender would have |
| `would_repay` | Whether the applicant would in fact have repaid | Checking: who deserved a loan |

In real life you rarely know `would_repay` for people who were refused, because they never got the loan. An invented dataset lets you see the truth, which makes the lesson clear.

**The model.** `train_model` is three lines: a `StandardScaler` puts every fact on the same scale, a `LogisticRegression` learns a weight for each fact and turns their sum into a probability of approval, and `fit` learns from the past decisions. See scikit-learn's [logistic regression guide](https://scikit-learn.org/stable/modules/linear_model.html#logistic-regression). The group is not one of the facts. That is called **fairness through unawareness**, and it does not work, because other facts can stand in for the group. Here the area score is lower on average in group B, so the model can rebuild the group from it. A fact like that is a **proxy**.

**Selection rate.** The share of a group that is approved. If 56 of every 100 applicants in group A are approved and 22 in group B, the selection rates are 0.56 and 0.22.

**Demographic parity.** A model meets demographic parity when every group has the same selection rate. The **demographic parity difference** is the highest selection rate minus the lowest: 0 is equal, and 0.34 means one group's approvals are 34 percentage points higher. It ignores whether applicants would repay, which is its strength and its weakness: it shows unequal outcomes even when you have no trusted answers, and it can call a model unfair when the groups really differ.

**True positive rate and equal opportunity.** The **true positive rate** of a group is the share of applicants who *would repay* that the model approves. A model meets **equal opportunity** when good applicants in every group are approved at the same rate. The **equal opportunity difference** is the highest true positive rate minus the lowest. This definition is from [Equality of Opportunity in Supervised Learning](https://arxiv.org/abs/1610.02413) (Hardt, Price and Srebro, 2016). It needs trusted answers, and it asks a sharper question: are equally good applicants treated equally?

| | Compares | Needs trusted answers? | Asks |
|---|---|---|---|
| Demographic parity | Approval rates of all applicants | No | Are outcomes equal across groups? |
| Equal opportunity | Approval rates of applicants who would repay | Yes | Are equally good applicants treated equally? |

**The definitions can conflict.** When the groups truly differ in how many would repay, a useful model cannot always meet every definition at once. [Inherent Trade-Offs in the Fair Determination of Risk Scores](https://arxiv.org/abs/1609.05807) (Kleinberg, Mullainathan and Raghavan, 2016) proves a version of this for risk scores. So a team chooses which definition matters for its decision, writes the choice down, and reports both. In this dataset the groups repay at the same rate, so a fair model can meet both.

**A tolerance.** A difference is rarely exactly 0, so the team decides how big a gap it accepts. `TOLERANCE = 0.10` (ten percentage points) is this lesson's choice. No law sets a number: the [ICO's guidance on fairness in AI](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/artificial-intelligence/guidance-on-ai-and-data-protection/annex-a-fairness-in-the-ai-lifecycle/) asks you to assess and justify your own choices, and in the UK, a rule that puts a protected group at a disadvantage can be [indirect discrimination](https://www.legislation.gov.uk/ukpga/2010/15/section/19) under the Equality Act 2010 unless it is justified. This lesson is not legal advice.

**Libraries.** [Fairlearn](https://fairlearn.org/) is a free library that computes these metrics and many more. You write them yourself here, in a few lines of numpy, so that you know exactly what each number means.

## Check questions

```question
id: unawareness
prompt: Example Lender's model never sees the group. Why can it still treat group B worse?
options:
  - It cannot; a model that never sees the group is fair by definition
  - Other facts, such as the area score, are linked to the group, so the model can learn the past bias through them
  - Logistic regression always favours the larger group
answer: Other facts, such as the area score, are linked to the group, so the model can learn the past bias through them
explanation: >-
  Leaving the group out is called fairness through unawareness, and proxies defeat it. You even need the group to find
  the problem: you cannot measure a gap between groups without knowing who is in which.
```

```question
id: which-metric
prompt: Group A has 60 applicants who would repay, and 48 are approved. Group B has 50, and 30 are approved. What is the equal opportunity difference?
options:
  - "0.2: true positive rates of 0.8 and 0.6"
  - "18: the difference in approvals"
  - "0.1: the difference in group sizes"
answer: "0.2: true positive rates of 0.8 and 0.6"
explanation: >-
  The true positive rate is approved good applicants divided by all good applicants in the group: 48 / 60 = 0.8 and
  30 / 50 = 0.6. Counts mislead when groups differ in size, so fairness metrics compare rates.
```

```question
id: parity-without-answers
prompt: A system sorts applications, and nobody knows which past decisions were right. Which metric can it still measure?
options:
  - Equal opportunity
  - Demographic parity
  - Neither
answer: Demographic parity
explanation: >-
  Demographic parity compares outcomes only, so it needs no trusted answers. Equal opportunity needs to know who
  deserved a yes. Without trusted answers, demographic parity is often the first warning sign.
```

```question
id: why-a-tolerance
prompt: In your own words, why does the code hold TOLERANCE as a named constant with a comment, instead of writing 0.1 inside the check?
answer: The tolerance is a decision that someone must be able to find, review and defend. A named constant with its meaning written beside it shows the choice, and changing it is a visible change in review.
explanation: >-
  A bare number hides a policy decision inside code. The planned lessons write the tolerance into the model card and
  make the release gate read it from one place.
```

## Hands-on

`main.py` trains the model for you. Write four functions, and read `test_main.py` first, because the tests are the specification:

- `selection_rate(decisions, group, name)`: the share of group `name` that is approved.
- `true_positive_rate(decisions, would_repay, group, name)`: the share of the group's good applicants that is approved.
- `fairness_report(decisions, would_repay, group)`: both rates for every group, and both differences.
- `within_tolerance(report)`: whether each difference is at most `TOLERANCE`.

`decisions`, `would_repay` and `group` are numpy arrays of the same length, and `group == name` gives a true/false mask that picks out one group. Press **Run tests**, and use **Compare** when you are stuck.

**Then run it.** In a second terminal, from the `course` folder:

```sh
source .venv/bin/activate
cd .workshop/tracks/python/playgrounds/02
python main.py
```

The model is about 80% right about who would repay, and it approves group A far more often: about 56% against 22%. Worse, of the applicants who would repay, it approves 87% in group A and only 39% in group B. Both differences are over the tolerance. The model is even harder on group B than the past decisions were, because it learnt the pattern through the area score and applied it to everyone. **Experiment:** in `train_model`, train on `train.would_repay` instead of `train.approved` and run it again. Both gaps fall inside the tolerance, and accuracy rises to about 87%, because the bias was in the past decisions, not in who repays. A real lender cannot do this, because it only has its past decisions, so lesson 3 works on the training and the decision instead.

## Recap and next

You measured the bias that lesson 1 listed as risk R1: a selection rate and a true positive rate per group, the two differences, and a tolerance that makes the result pass or fail. The model never saw the group and was unfair anyway. **Next:** lesson 3 reduces the gap, by reweighting the training data and by adjusting the decision threshold, and measures each fix with today's report.
