# Recap: what we learned

Module 0 started from one invented loan decision and asked five questions about it: who is accountable, is it fair, why did it decide this, what is the model for, and which rules apply. The record held the inputs, the score and the outcome, and it answered none of them. The rest of the course produces the facts that answer each one, in code, so that they are checked on every change.

There is no hands-on in this step. `notes.md` is yours to fill in.

## What each step solved

| Step | The problem | What you built | What changes in production |
|---|---|---|---|
| 0.1 Start here | A decision record answers none of the questions people ask | A check of which questions a record can answer, and a score such as `0 of 5 questions answered` | Record the owner, the checks and the documents beside every decision, and run the same check before each release |

## Check questions

```question
id: record-is-not-enough
prompt: A team keeps the inputs, the score and the outcome of every decision. Why is that not enough for governance?
options:
  - It is enough; the score explains the decision
  - It names no owner, no fairness check, no explanation, no model card and no risk category, so it answers none of the five questions
  - Only because the inputs are invented
answer: It names no owner, no fairness check, no explanation, no model card and no risk category, so it answers none of the five questions
explanation: >-
  Step 0.1's decision scored 0 of 5. Each question needs its own facts, and a score on its own is not an
  explanation or a fairness check.
```

```question
id: five-terms
prompt: Which term answers "who answers for it when something goes wrong?"
options:
  - Accountability
  - Compliance
  - Explainability
answer: Accountability
explanation: >-
  Accountability names one person or role who answers for the system and can stop it. Compliance is about following
  the rules, and explainability is about why one decision was made.
```

```question
id: checks-in-code
prompt: In your own words, what does a check such as evidence_score give a team that a written policy does not?
answer: It runs every time the system changes, so a decision record that is missing an owner or a fairness check is caught before release, not found later in a review.
explanation: >-
  A policy says what should exist. A check in code shows, on every change, whether it does.
```

## Further reading

- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework): a free, widely used guide to governing and managing AI risks.
- [The ICO's guidance on AI and data protection](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/artificial-intelligence/guidance-on-ai-and-data-protection/): what the UK's data protection regulator expects of AI systems.
- [Equality Act 2010](https://www.legislation.gov.uk/ukpga/2010/15/contents): the UK law that lists the protected characteristics.

**Next:** step 1.1 starts with the first question, who is accountable, and builds a risk register in code.
