# Reducing bias

## Concept

Step 1.2 measured the bias: Example Lender's model approves about 56% of group A and 22% of group B, and of the applicants who would repay, it approves 87% in group A and 39% in group B. Both gaps are far over the team's tolerance of 0.10. A measurement is only useful if you can act on it, so this lesson tries two fixes and measures each one with the same report.

The aim is not a perfect score. It is to know what each fix changes, what it costs, and whether you are allowed to use it.

## Theory

**Where a fix can go.** A model has three places where you can act, and fixes are named after them:

| Stage | When it acts | Example in this lesson |
|---|---|---|
| Pre-processing | On the training data, before training | Reweighting |
| In-processing | Inside training, as an extra goal | Not here; Fairlearn's reductions methods do it |
| Post-processing | On the scores, after training | A threshold for each group |

**Reweighting.** The past decisions approved group A far more often than group B, and the model learnt that link. **Reweighting** gives each training row a weight so that, in the weighted data, the decision no longer depends on the group. Rows that the past under-represents count for more, and rows that it over-represents count for less. The weight of a row in group *g* with label *y* is:

```text
weight = P(g) × P(y) / P(g and y)
```

P(g) is the share of rows in group *g*, P(y) the share with label *y*, and P(g and y) the share with both. If group and label were unrelated, P(g and y) would equal P(g) × P(y) and every weight would be 1. The method is from the paper "Data preprocessing techniques for classification without discrimination" (Kamiran and Calders, in the journal Knowledge and Information Systems, 2012). scikit-learn models take the weights through `sample_weight` in `fit`, as `train_model` does.

Reweighting changes what the model learns, not how it decides, and it never uses the group when a new applicant is scored. Its limit is that the model still learns only from facts it can see. Here it can lean on the area score less, but it cannot tell a good applicant from group B unless some fact shows it, so the gap shrinks without closing.

**A threshold for each group.** A model gives each applicant a **score**: the probability of approval that it learnt. The **threshold** is the score from which you approve, and `predict` uses 0.5. With one threshold, group B's lower scores mean fewer approvals. With a threshold for each group, chosen so that each group has the same selection rate, the gap closes by construction. It is a post-processing method in the spirit of [Equality of Opportunity in Supervised Learning](https://arxiv.org/abs/1610.02413) (Hardt, Price and Srebro, 2016), which picks group thresholds to equalise true positive rates. Here they equalise selection rates, and you measure both.

The thresholds are chosen on the **training rows** and checked on the **test rows**, which the choice never saw. A fix that is chosen and checked on the same rows always looks better than it is.

**What a fix costs.** Measure more than the gap:

- **Accuracy.** Here both fixes are *more* right about who would repay, because the bias was in the past decisions, not in who repays. With real data a fix often costs some accuracy against the training label, and the team decides whether the trade is worth it.
- **How much is lent.** The thresholds aim at the same overall approval rate as before, so the lender lends about as much. A fix that simply approves everyone closes every gap and ruins the lender.

**Whether you may use it.** This is the most important point of the lesson. A threshold for each group decides a person's outcome partly by their group. In the UK, treating someone less favourably *because of* a protected characteristic is [direct discrimination](https://www.legislation.gov.uk/ukpga/2010/15/section/13) under the Equality Act 2010, even when the aim is to correct a bias, and positive action is allowed only in narrow cases. The model you started with raises a second question. It never sees the group, yet it approves group B far less often, through the area score, a proxy (a fact that stands in for the group). A rule applied to everyone that puts people who share a protected characteristic at a particular disadvantage can be [indirect discrimination](https://www.legislation.gov.uk/ukpga/2010/15/section/19) under section 19 of the same Act, unless the organisation can show it is a proportionate way to reach a legitimate aim. So the gap you measured in step 1.2 is itself a legal risk, not only the fix. Reweighting or removing the proxy reduces that risk but does not prove the model lawful. So teams use group thresholds to *measure* how far a fix can go, prefer fixes that never use the group at decision time (such as reweighting, better data, or removing a proxy), measure the gap again after the fix, and take legal advice before a model that decides about people goes live. Using the group to measure bias is a different matter: it involves personal data, and often special category data under UK GDPR, which the planned privacy lesson covers. This lesson is not legal advice.

## Check questions

```question
id: reweighting-weight
prompt: In the training data, 30% of rows are in group B, 50% are approved, and 9% are both in group B and approved. What weight does reweighting give those rows?
options:
  - "1.67: 0.3 × 0.5 / 0.09"
  - "0.09: their share of the data"
  - "0.6: 0.3 / 0.5"
answer: "1.67: 0.3 × 0.5 / 0.09"
explanation: >-
  If group and approval were unrelated, 15% of rows would be approved members of group B. Only 9% are, so each of them
  counts for 15 / 9, about 1.67, and the weighted data no longer links the group to the decision.
```

```question
id: why-gap-remains
prompt: Reweighting reduces the gap but does not close it. Why?
options:
  - The weights are calculated wrongly
  - The model still decides only from the facts it can see, and they do not fully show which applicants from group B are good
  - Reweighting only works on group A
answer: The model still decides only from the facts it can see, and they do not fully show which applicants from group B are good
explanation: >-
  Reweighting changes what the model learns from, not what it can see. Better data, such as facts that show ability to
  repay directly, often helps more than any method.
```

```question
id: same-rows
prompt: Why are the thresholds chosen on the training rows and checked on the test rows?
options:
  - The test rows are too small to choose from
  - A fix chosen and checked on the same rows looks better than it will be on new applicants
  - scikit-learn requires it
answer: A fix chosen and checked on the same rows looks better than it will be on new applicants
explanation: >-
  The test rows stand for applicants that the system has not met yet. If the fix has seen them, the check measures
  memory, not how the fix will behave in use.
```

```question
id: group-thresholds-lawful
prompt: In your own words, why might a lender not use a different threshold for each group in its live system, even though it closes the gap?
answer: It decides each person's outcome partly by their protected characteristic, which can be direct discrimination under the Equality Act 2010 even when the aim is fairness. Teams use it to measure what is possible, prefer fixes that do not use the group at decision time, and take legal advice. A model that never uses the group can still be indirect discrimination if it puts one group at a disadvantage, so the gap has to be measured and justified too.
explanation: >-
  A fix can be good statistics and still not be allowed. Governance means checking both, and writing down which fix
  was chosen and why.
```

## Hands-on

`main.py` holds step 1.2's report, written for you, and a `train_model` that takes weights. Write three functions, and read `test_main.py` first, because the tests are the specification:

- `reweighting_weights(group, label)`: one weight per row, from the formula above.
- `threshold_for_rate(scores, rate)`: the score from which the share `rate` of these scores is approved.
- `decide_with_thresholds(scores, group, thresholds)`: approve each row whose score reaches its own group's threshold.

Press **Run tests**, and use **Compare** when you are stuck.

**Then run it.** In a second terminal, from the `course` folder:

```sh
source .venv/bin/activate
cd .workshop/tracks/python/playgrounds/12
python main.py
```

Three lines compare the model before and after each fix. Reweighting cuts the parity gap from about 0.34 to about 0.21: better, and still over the tolerance. Group thresholds bring both gaps under 0.05, inside the tolerance, while the lender approves about as many people overall. Both fixes are more right about who would repay. The last line shows why the second fix needs care: group B is approved from a score of about 0.14, and group A only from about 0.67. **Experiment:** remove the area score, the proxy, by training on `train.X[:, :4]` and scoring `test.X[:, :4]` (the first four columns). How much of the gap does that close on its own, without using the group at all?

## Recap and next

You reduced a measured bias two ways and measured each one: reweighting, which acts before training and never uses the group to decide, and group thresholds, which close the gap but decide partly by group and so need legal care. You also checked what each fix cost. **Next:** the Module 1 recap brings steps 1.1 to 1.3 together. The planned lesson on explaining decisions then asks why the model decides as it does, which is how you would have found the area score without being told.
