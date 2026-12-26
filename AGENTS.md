# AGENTS.md: repository rules for AI coding agents

## Mission
Build **AI governance: fairness, explainability and compliance** as an Icode Workshop course in `course/`, for people who can read simple Python and need to release an AI system with evidence that it is fair, explainable and within the rules. A learner builds a risk register, measures and reduces a bias, explains decisions, writes a model card and an impact assessment, and ends with a release gate that checks them in CI. Every step connects a concept, check questions, working code and automated tests, and every claim in a lesson is backed by a source or a test.

## The course plan
- **Problem:** a system can work well on average and still treat some people unfairly, and nobody can explain why.
- **Goal:** test a system for unfair results, reduce a measured bias, explain one decision, and write the records that a regulator or client asks for.
- **Main terms:** AI governance, accountability, bias, explainability, compliance.
- **Before:** simple Python. The planned course on classic machine learning helps and is not required.
- **Lessons:** Start here (one decision and the questions it cannot answer) → 1 risk register → 2 measuring bias → 3 reducing bias → 4 explaining decisions → 5 model cards → 6 EU AI Act and UK rules → 7 privacy and a DPIA → 8 a release gate in CI.
- **Ends with:** an evidence pack for one invented system, checked by CI.
- **Next:** the systems from the earlier courses on the path, released with evidence.

## Source of truth
- This file holds durable repository rules, not chat history.
- `README.md` states what the course is and how to run it; `course/course.json` defines its modules and step order; each lesson (`course/exercises/<NN>/README.md`) defines a step's scope.
- `docs/learner-review-rubric.md` is the review the course passes before it is listed. [`docs/authoring.md`](docs/authoring.md) holds the step-numbering rule; the full authoring guide is in [icode-course-template](https://github.com/IcodeNet/icode-course-template).
- Do not invent decisions. When instructions conflict, ask rather than silently changing scope.

## Rules that never change
1. **Python first.** The one track is `python`. Lessons, starters, tests and solutions are Python. Other languages are a later, separate decision.
2. **Invented data only.** Every dataset is generated in code with a fixed seed (`course_support.loans` and the lessons' own generators). No real person, customer, employer or organisation appears in any row, example or name.
3. **Offline and free.** No lesson needs a network, an API key, a model download or a paid service. CI has none of them. Keep CI small: it runs on every pull request.
4. **British English** in every learner-facing word: colour, behaviour, organisation, catalogue, licence (noun), artefact. Code identifiers keep the libraries' own spelling.
5. **Present tense only.** Lessons, READMEs, docs, code comments, test names and UI text describe what exists now and why, as if written fresh today. Never mention history: no "was step NN", "formerly", "renamed", "replaces", "moved from", "previously", "now does X instead of Y", and no references to old commits. Name planned work only as a plan ("A later module covers the release gate"). History belongs in commit messages and PR descriptions.
6. **Explain every term** the first time a lesson uses it, in plain English: bias, protected characteristic, selection rate, true positive rate, DPIA and the rest. Keep the technical term; add the explanation beside it.
7. **Public repository, learner-facing content.** Course files carry no internal project names, ticket numbers, tooling names or planning references. A learner can read every word.
8. **Not legal advice.** Lessons explain what laws and guidance ask in plain English, link the official text (EUR-Lex, legislation.gov.uk, the ICO), quote nothing long, and say that they are not legal advice. Dates and duties change: point to the current consolidated text.
9. **No unexplained numbers.** Every threshold, band or tolerance is a named constant with a comment saying what it means and that it is a choice.

## Course structure
- `course/` is a standalone npm project that runs the Python course. The engine is pinned by commit in `course/icode/engine.json`; change the pin only in its own reviewed PR, after `npm test` passes on the new commit.
- The Python code of the course lives at the repository root: `pyproject.toml` pins the direct dependencies exactly, `requirements.lock` pins everything (regenerate it with `uv pip compile pyproject.toml --universal --python-version 3.12 -o requirements.lock`), and `src/course_support/` is the package the lessons import (the invented datasets). `tests/` holds the repository's own tests.
- Modules are listed in `course/course.json`. Module 0 is the introduction (step 0.1, folder `00`): it states the goal, defines the main terms and places the course on the learning path. Folder IDs: a block per module, ascending, recap last; never reuse an ID a published course has used, so gaps are fine. Each module owns the block `M0`–`M9`, where M is its number (Module 1 owns `10`–`19`, Module 2 owns `20`–`29`), and every module ends with exactly one recap step. Learners see module and step numbers (`0.1`, `1.2`), never folder IDs, so lessons and docs write a step as step 1.2. Once a course is published, keep its step IDs. Step IDs rise in order within a module; only the recap may sit out of order. Never reuse an ID a published course has used. To add a step later, pick an unused ID that keeps the order. Numbering steps with spare IDs between them (for example `10`, `12`, `14`) leaves room. See [`docs/authoring.md`](docs/authoring.md).
- Each step folder holds `lab.json` (`"runtime": "python"`, `"entry": "main.py"`), `README.md`, `problem/` (failing starter and tests) and `solution/` (passing). The test files are identical in both. Step logic stays inside its step. A step's tests are named `test_*.py`.
- Dependencies are exact versions in `pyproject.toml`. Check the versions on PyPI before each lesson that needs a new package, and update `requirements.lock` in the same PR.

## Lab lifecycle
Every hands-on step is written in this order:
1. **Lesson:** Concept, then Theory, written for someone meeting the idea for the first time.
2. **Check questions:** 3–5 questions in the format of the engine's `docs/check-questions.md`, each with an explanation of why the answer is right.
3. **Failing starter:** `problem/` with each function raising `NotImplementedError("Not implemented: <name>")`.
4. **Tests:** the specification, identical in `problem/` and `solution/`, on invented data.
5. **Solution:** `solution/` passes every test.
6. **Recap:** the module's recap step (`"isRecap": true`): what each step solved, what changes in production, check questions and Further reading.

## Data, cost and secrets
- Lessons use numpy and scikit-learn on the CPU, with small invented datasets (a few thousand rows at most) so that a test runs in seconds on a laptop.
- No lesson uses a paid provider, a cloud account or the network.
- Never commit credentials, API keys, tokens, connection strings or private data. Commit `.env.example` placeholders only.
- Use synthetic data only in examples, fixtures and tests. No real people, customers, employers or phone numbers. Groups are named "A" and "B", never a real group.
- All lesson text, examples and code are original. Never copy another course.

## Evidence-first delivery
- No statement without evidence. Never claim something is implemented, tested, reviewed, merged or complete without a verifiable artefact: a commit SHA, a CI run, test output or a PR.
- Distinguish planned, implemented, committed locally, pushed, CI verified and complete. A local commit is not a push; a green check proves only what it ran.
- Report the commands you ran and their results, what is untested, and any limitations.
- Check every API name against the installed version before it goes into a lesson (`python -c "import sklearn; ..."`, or the package source), and link the official documentation for it.

## Pull requests and review
- Small PRs: one lesson, one fix or one tooling change each, with CI green (`verify`, `course`, link health).
- **Independent review:** the author never reviews their own PR. An agent cannot self-certify its work; a review names who or what ran it and records its output.
- Every review includes a human-reader check of learner-facing text: no unexplained ids, numbers or codes; technical terms kept and explained in simple English.
- Every change updates the documentation it affects (README lesson table, `docs/`).
- Before a course is listed, it passes the learner review in `docs/learner-review-rubric.md`, with every finding fixed or recorded as a decision.

## Definition of done
A step is done when its lesson, check questions, starter, tests, solution and recap entry exist; `npm run validate` and `npm test` pass in `course/`; `python -m pytest`, `ruff check .` and `ruff format --check .` pass at the root; its links pass the link check; and any cost is documented.
