# Recap: what we learned

Module 1 started from one decision that could answer none of the questions people ask about it, and answered the first two: who is accountable, and is it fair? One idea sits under all three lessons. Governance works when each risk is written down, owned and measured in code, so that every change to the system is checked against it.

## What each step solved

| Lesson | The problem | What you built | What changes in production |
|---|---|---|---|
| Start here | A decision record answers none of the questions people ask | A check of which questions a record can answer | Record the owner, the checks and the documents beside every decision |
| 1. What AI governance is | Nobody owns the risks | A risk register as code, with scores, bands, owners and a gap check | Review the register with the owners, and run its check in CI |
| 2. Measuring bias | "The model never sees the group" sounds fair | A fairness report: selection and true positive rates, two differences, a tolerance | Measure on every release, and on live decisions as they come in |
| 3. Reducing bias | A measured gap with no fix | Reweighting and group thresholds, each measured, with their costs | Prefer fixes that do not use the group at decision time; remember that a gap without the group can still be indirect discrimination; take legal advice before going live |

## Check questions

```question
id: proxy-again
prompt: A team removes the protected characteristic from its data and says the model is now fair. What should it do first?
options:
  - Nothing; the model cannot use what it cannot see
  - Measure the selection and true positive rates per group, because other facts can stand in for the group
  - Remove every fact from the data
answer: Measure the selection and true positive rates per group, because other facts can stand in for the group
explanation: >-
  Lesson 2's model never saw the group and was even harder on group B than the past decisions. Only a measurement
  shows whether a proxy carries the bias.
```

```question
id: register-and-report
prompt: How do the risk register and the fairness report work together?
options:
  - The register names the risk and its owner; the report is the control that measures it on every release
  - The report replaces the register
  - They are unrelated
answer: The register names the risk and its owner; the report is the control that measures it on every release
explanation: >-
  Risk R1 in lesson 1 listed "a fairness test on every release" as its control. Lessons 2 and 3 built it. The owner
  reads the result and decides what is done.
```

```question
id: best-fix
prompt: In your own words, after lesson 3, which fix would you try first for a live lending system, and why?
answer: First, remove or replace the proxy and improve the data, then reweighting, because neither uses the group when a person is scored. A threshold for each group closes the gap, but it decides partly by group and needs legal advice before live use. Even the first two fixes need the gap measured again and legal advice, because a model that never sees the group can still be indirect discrimination.
explanation: >-
  The experiment in lesson 3 showed that removing the area score alone brings both gaps inside the tolerance.
  Good data and simple fixes often beat clever methods.
```

## Further reading

- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework): a free, widely used guide to governing and managing AI risks.
- [Equality of Opportunity in Supervised Learning](https://arxiv.org/abs/1610.02413) and [Inherent Trade-Offs in the Fair Determination of Risk Scores](https://arxiv.org/abs/1609.05807): the definitions of fairness, and why they can conflict.
- [Fairlearn](https://fairlearn.org/): a free library with the metrics and mitigation methods of this module, and many more.
- [The ICO's guidance on AI and data protection](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/artificial-intelligence/guidance-on-ai-and-data-protection/): what the UK's data protection regulator expects of fair AI systems.
