# Start here: the goal, the ideas and the path

## Concept

An AI system can work well on average and still treat some people unfairly, and nobody can say why. A model that approves loans can be right nine times out of ten and still refuse good applicants from one group far more often than from another. When the applicant, a client or a regulator asks "why was I refused?" or "is it fair?", a team that only kept the score and the outcome has no answer.

**The goal.** By the end of this course, you can test an AI system for unfair results, reduce a bias that you have measured, explain one decision, and write the records that a regulator or a client asks for. You finish with an evidence pack for one invented system, which you can repeat for your own.

**How it runs.** The examples follow an invented lender, called Example Lender, and its model that approves or refuses personal loans. Every applicant is made up by a program with a fixed seed, so no row describes a real person. Everything runs on your own computer, offline and at no cost, with [scikit-learn](https://scikit-learn.org/stable/), a free Python library for classic machine learning.

```text
Module 0      start here: one decision, and the questions it cannot answer
Module 1      what governance is: risks, owners, a register (step 1.1)
              fairness: measure a bias, then reduce it (steps 1.2 and 1.3)
Planned       explain a decision; write a model card
Planned       the rules: EU AI Act, UK GDPR, an impact assessment
Planned       governance in the pipeline: a release gate in CI
```

Modules 0 and 1 are written. The later lessons are planned, and their modules are numbered when they are written.

**What you need to know first:** simple Python (functions, lists, dictionaries and small classes). You need no machine learning: step 1.2 trains its one model in three lines and explains each one. You need no legal training either. This course explains what the rules ask in plain English, and it is not legal advice.

**New to Icode Workshop?** Watch how it works before you go on: the [short video](https://cdn.jsdelivr.net/gh/IcodeNet/Icode-workshop@bd0797be1fec09676fd2e42664b6fc4026d1062d/docs/video/workshop-how-it-works-90s.mp4) (1 minute 24 seconds) or the [full tour](https://cdn.jsdelivr.net/gh/IcodeNet/Icode-workshop@bd0797be1fec09676fd2e42664b6fc4026d1062d/docs/video/workshop-how-it-works-3min.mp4) (3 minutes 20 seconds). Both show how to read a lesson, run the tests, reset your code and compare it with the solution. They are filmed in another iCode course, so the lessons look different and the buttons are the same. The voice is AI-generated, and [captions](https://github.com/IcodeNet/Icode-workshop/tree/main/docs/video) are available.

## Theory

**The main terms.** Five terms come up in every lesson. They sound alike, and they answer different questions.

| Term | The question it answers | For Example Lender |
|---|---|---|
| AI governance | Who decides how the system is built, checked and used, and how do they know it is safe? | A named owner, a list of risks, and checks before each release |
| Accountability | Who answers for it when something goes wrong? | The Head of Lending, not "the model" or "the data team" |
| Bias | Are the results worse for some groups of people? | Good applicants in one group are refused more often |
| Explainability | Why did it decide this? | "Your debt was a high share of your income" |
| Compliance | Does it follow the rules that apply to it? | The EU AI Act lists credit scoring as high-risk |

**AI governance** is the whole set of decisions, roles and checks around an AI system: who may build it, what it may be used for, what is tested before it goes live, and who watches it afterwards. It is not a document written once. It is a habit, and the best place for most of it is in code and tests, where it runs every time.

**Accountability** means one named person or role answers for the system. A model cannot be accountable, and neither can "everyone". Step 1.1 gives every risk an owner.

**Bias** here means results that are systematically worse for some groups of people. The groups that matter most are those defined by a **protected characteristic**: a fact about a person, such as age, sex, race or disability, that the law says must not be the reason for worse treatment. In the UK, the [Equality Act 2010](https://www.legislation.gov.uk/ukpga/2010/15/contents) lists them. Bias usually arrives through the data, not through anyone's intention: a model trained on past human decisions learns their habits, unfair ones included. Steps 1.2 and 1.3 measure it and reduce it.

**Explainability** is being able to say why a model reached a decision, both in general (which facts matter most) and for one person (what changed this score). The planned lesson on explaining decisions teaches both.

**Compliance** is following the rules that apply. For AI in the UK and Europe, the main ones are:

- the [EU AI Act](https://eur-lex.europa.eu/eli/reg/2024/1689/oj), the European Union's law on AI. It sorts systems by risk, and a system that judges whether a person can have credit is one of its **high-risk** uses. The planned lesson on the EU AI Act and UK rules maps a system to its categories.
- [UK GDPR](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/), the UK's data protection law, which covers any system that uses personal data. The UK's regulator for it, the Information Commissioner's Office (ICO), publishes [guidance on AI and data protection](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/artificial-intelligence/guidance-on-ai-and-data-protection/). The planned lesson on privacy fills in a data protection impact assessment (DPIA), the record of what could go wrong with people's data and what you do about it.

**Why it matters.** Three reasons, from the least to the most important:

- **Clients ask.** A buyer of an AI system increasingly asks for evidence: a risk register, fairness results, a model card. A team that has them wins the work.
- **The law asks.** For high-risk uses, the rules require records, testing and human oversight, and they apply to the organisation that uses the system as well as the one that builds it.
- **People are affected.** A refused loan, a rejected job application or a wrong benefit decision changes someone's life. Checking for unfair results is part of building the system well.

**Where this course fits.** An AI engineer builds products on top of models, and governance is what lets those products be released with evidence. This course comes late on the path, because it checks systems that the earlier courses teach you to build:

| Step on the path | What it adds |
|---|---|
| [Prompt engineering with local models](https://github.com/IcodeNet/icode-course-prompt-engineering) | Asking a model well, and measuring the answers |
| [LangChain and LangGraph](https://github.com/IcodeNet/langchain-langgraph-course) | Agents: models that use tools, remember and act |
| [AI Agents and Evals](https://github.com/IcodeNet/icode-course-agents-evals) | Testing an agent with golden sets (cases with trusted answers), judges and traces |
| A planned course on classic machine learning and text analysis | Classifiers, the kind of model that this course tests for fairness |
| **This course** | Risk, fairness, explanations and the records that the rules ask for |

None of them is required first. This course teaches the little machine learning that it needs, and points back to the others when they help. At the end, the evidence pack that you build is what you repeat for the systems from those courses.

**What this course does not promise.** No test proves that a system is fair in every sense. Different definitions of fairness can conflict, and step 1.2 shows why. You will learn to choose a definition on purpose, measure it, write down the choice, and repeat the check on every release.

## Check questions

```question
id: accountable-owner
prompt: Example Lender's model refuses a loan that it should have approved. Who should be accountable?
options:
  - The model, because it made the decision
  - A named person or role, such as the Head of Lending
  - Everyone who worked on the system, equally
answer: A named person or role, such as the Head of Lending
explanation: >-
  A model cannot answer for anything, and when everyone is responsible nobody acts. Governance names one owner who
  answers for the system and can stop it.
```

```question
id: where-bias-comes-from
prompt: Nobody at Example Lender meant to treat any group unfairly. How can its model still be biased?
options:
  - It cannot, because a model has no intentions
  - It learnt from past decisions, and those decisions were harder on one group
  - Only if someone added the group as a feature
answer: It learnt from past decisions, and those decisions were harder on one group
explanation: >-
  A model copies the patterns in its training data, unfair ones included. It can even rebuild a group it never sees,
  from other facts that are linked to the group. Step 1.2 shows this happening.
```

```question
id: explain-or-comply
prompt: An applicant asks why their loan was refused. Which term is this about?
options:
  - Bias
  - Explainability
  - Accountability
answer: Explainability
explanation: >-
  Explainability answers "why this decision?". It also helps with the others: an explanation can show a bias, and the
  owner needs it to answer for the system.
```

```question
id: governance-in-code
prompt: In your own words, why does this course put governance checks in code and tests, and not only in a document?
answer: A document is written once and goes out of date. A check in code runs on every change, so a new model that is less fair, or a missing record, is caught before it is released.
explanation: >-
  Documents still matter, because people read them. The best records are generated from the same code that the
  checks run, so the two cannot drift apart. The planned lessons on model cards and the release gate do exactly that.
```

## Hands-on

Your first job is to see the gap. `main.py` holds one invented decision, as a typical first system records it: the inputs, the score and the outcome. It also holds the five questions that people ask about an automated decision, each with the facts that a record needs to answer it. Write two functions, and read `test_main.py` first, because the tests are the specification:

- `unanswered_questions(record)` returns the questions that the record cannot answer, in the order of `QUESTIONS`. A fact counts only when it is present and not empty.
- `evidence_score(record)` returns a short line such as `0 of 5 questions answered`.

Press **Run tests**. A starter fails with "Not implemented" until you write the function, so red at the start is normal. **Compare** shows your code beside the solution when you are stuck.

**Then run it.** Leave the terminal that runs `npm start` open. Open a second one, go to the `course` folder in it, and run:

```sh
source .venv/bin/activate
cd .workshop/tracks/python/playgrounds/00
python main.py
```

On Windows, activate with `.venv\Scripts\activate`. The decision answers none of the five questions. **Experiment:** add an `"owner"` to `DECISION` and run it again. One question is answered, and four are left. Each of the others needs a lesson of this course.

## Recap and next

You know the goal of the course, the five terms and where it sits on the path. You also saw that a record of inputs, score and outcome answers none of the questions people ask. **Next:** the Module 0 recap, then step 1.1, which starts with the first of them, who is accountable, and builds a risk register in code.
