# What AI governance is, and why it matters

## Concept

Start here ended with one decision that could answer none of the questions people ask about it. The first of them is the simplest and the one most often left blank: **who is accountable for this system?** Before anyone can test for bias or explain a decision, someone has to own the system, know what could go wrong with it, and decide what is done about each thing.

The tool for that is a **risk register**: a list of the things that could go wrong, how likely and how harmful each one is, who owns it, and what is done about it. Most organisations keep one in a spreadsheet. In this lesson you keep it in code, beside the system it describes, so that a test can check it on every change: a risk with no owner, or a serious risk with nothing done about it, fails the build instead of waiting for someone to notice.

## Theory

**A risk** is something that could go wrong, and the harm it would do. "The model is biased" is too vague to act on. A useful risk says who is hurt and how: "applicants from a protected group lose access to credit they would repay". That sentence tells you what to test (step 1.2) and who to ask whether a fix worked.

**Likelihood and impact.** Each risk gets two scores, each from 1 to 5:

| Score | Likelihood | Impact |
|---|---|---|
| 1 | Rare | Negligible |
| 2 | Unlikely | Minor |
| 3 | Possible | Moderate |
| 4 | Likely | Major |
| 5 | Almost certain | Severe |

Multiplying them gives a **risk score** from 1 to 25, and the score falls into a **band**: high, medium or low. Where each band starts is a decision of the team, not a law of nature. This lesson uses 15 and 8, written once as `HIGH_FROM` and `MEDIUM_FROM` in `main.py`, so that every risk is rated the same way and the choice can be reviewed. A five-by-five table like this is called a **risk matrix**, and it is the most common way to do this. It is rough, and that is fine: its job is to sort the list so the serious risks are dealt with first.

**Controls.** A **control** is something you do that makes a risk less likely or less harmful: a test, a review, a limit in code, a person who checks. The rule in this lesson is that a high risk must have at least one control before release. A medium or low risk without one is allowed, and its owner decides.

**Owners.** Every risk has one **accountable owner**: a single person or role who answers for it, decides what is done and can stop the system. The owner does not have to do the work, but they make sure it is done. A team that writes "the data team" or leaves the owner blank has a risk that nobody is watching.

**Risk tiers in the rules.** Laws and standards sort AI systems by risk too, at the level of the whole system rather than each thing that could go wrong:

- The [EU AI Act](https://eur-lex.europa.eu/eli/reg/2024/1689/oj) has four levels: **unacceptable** uses that are banned, **high-risk** uses with strict duties, uses with duties to tell people they are dealing with AI, and **minimal-risk** uses with no extra duties. Its Annex III lists checking a person's creditworthiness as high-risk, so Example Lender's model is in the strictest permitted level. The Act was amended in 2026 by the [Digital Omnibus on AI](https://eur-lex.europa.eu/eli/reg/2026/1744/oj), so always read the current consolidated text for dates. The planned lesson on the EU AI Act and UK rules maps a system to these levels properly.
- The UK has no single AI law. Existing regulators apply existing law, such as UK GDPR and the Equality Act 2010, to AI in their own areas.
- The [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework), from the US standards institute, is a free and widely used guide. Its first function, **Govern**, is about exactly this lesson: roles, accountability and a culture of managing risk.

A system's tier decides how much evidence you need. The risk register is where that evidence starts.

**Why in code?** A spreadsheet register is read when someone remembers to open it. A register in code is checked by a test every time the system changes, its history is in version control, and later lessons generate documents from it. The checks you write today, `problems(register)`, are the first part of the release gate, in the planned lesson on governance in the pipeline.

## Check questions

```question
id: useful-risk
prompt: Which of these is the most useful way to write a risk?
options:
  - The model is biased
  - Applicants from a protected group are refused credit they would repay
  - Bias, high
answer: Applicants from a protected group are refused credit they would repay
explanation: >-
  A useful risk says who is harmed and how. That tells you what to measure, and lets the owner judge whether a control
  works.
```

```question
id: score-band
prompt: A risk is "possible" (3) and "severe" (5). With this lesson's bands, what is its rating?
options:
  - Medium, because 3 is in the middle
  - High, because 3 times 5 is 15, which is where the high band starts
  - Low, because it is only possible
answer: High, because 3 times 5 is 15, which is where the high band starts
explanation: >-
  The score is likelihood times impact. A severe harm that is only possible still needs a control, which is why
  impact counts as much as likelihood.
```

```question
id: owner-not-team
prompt: Why does each risk have one owner, and not "the data team"?
options:
  - Because a team cannot read a register
  - Because when a group owns a risk, each person can assume someone else is dealing with it
  - Because the law forbids teams from owning risks
answer: Because when a group owns a risk, each person can assume someone else is dealing with it
explanation: >-
  One named owner answers for the risk and decides what is done. They can ask a team to do the work.
```

```question
id: why-a-test
prompt: In your own words, what does a test on the risk register catch that a spreadsheet does not?
answer: The test runs on every change, so a new risk with no owner, or a high risk with no control, fails the build at once instead of waiting until someone opens the spreadsheet.
explanation: >-
  The register still needs people to think of the risks. The test makes sure the basic rules are kept every time:
  every risk owned, every serious risk controlled.
```

## Hands-on

`main.py` holds the dataclass `Risk` and Example Lender's register of five invented risks. Write four functions, and read `test_main.py` first, because the tests are the specification:

- `score(risk)` multiplies likelihood by impact, and rejects values outside 1 to 5 with a clear error.
- `rating(risk)` turns the score into `"high"`, `"medium"` or `"low"`, using `HIGH_FROM` and `MEDIUM_FROM`.
- `problems(register)` lists what is wrong: a risk with no owner, a high risk with no control, and ids used more than once.
- `top_risks(register, n)` returns the `n` highest scores, highest first.

Press **Run tests**, and use **Compare** when you are stuck.

**Then run it.** In a second terminal, from the `course` folder:

```sh
source .venv/bin/activate
cd .workshop/tracks/python/playgrounds/10
python main.py
```

The table is sorted by score, and the check finds one problem: R4, using the model for a purpose it was not built for, has no owner. **Experiment:** give R4 an owner and run it again. Then raise R2's likelihood to 4. Its score becomes 16, it turns high, and the check now asks for a control, because nobody can explain a refusal yet. The planned lesson on explaining decisions is that control.

## Recap and next

You wrote a risk register as code: each risk has a harm, a score, a band, an owner and its controls, and a check finds the gaps. The top risk, R1, says that good applicants in one group may be refused more often, and its control is "a fairness test on every release". **Next:** step 1.2 writes that test, on Example Lender's invented applications.
