# AI governance: fairness, explainability and compliance

An AI system can work well on average and still treat some people unfairly, and nobody can say why. This course teaches you to find out, fix what you can, and keep the evidence.

**The goal:** test an AI system for unfair results, reduce a bias that you have measured, explain one decision, and write the records that a regulator or a client asks for. You finish with an evidence pack for one invented system, checked automatically in CI (continuous integration, the checks that run on every change), which you can repeat for your own.

**Who it is for:** developers, data scientists and technical leads who can read simple Python and need to release an AI system with evidence. You need no machine learning and no legal training. The course explains what the rules ask in plain English, and it is **not legal advice**.

**Free and offline.** There is no account, no API key, no model download and no charge. Every lesson uses [scikit-learn](https://scikit-learn.org/stable/), a free Python library for classic machine learning, on small datasets that the course generates in code. Every applicant is invented, so no row describes a real person.

Every lesson connects a concept, the theory with links to official sources, check questions with explained answers, and a coding task with tests, in [Icode Workshop](https://github.com/IcodeNet/Icode-workshop), the course engine.

## The lessons

The examples follow an invented lender, called Example Lender, and its model that approves or refuses personal loans.

| # | Lesson | The idea | You build | Status |
|---|---|---|---|---|
| 0.1 | Start here | The goal, the main terms and the path | A check of which questions one decision can answer | Written |
| 1.1 | What AI governance is, and why it matters | Risk levels, owners and accountability | A risk register as code, with a check for gaps | Written |
| 1.2 | Measuring bias | Fairness metrics: demographic parity and equal opportunity | A fairness report on invented loan decisions | Written |
| 1.3 | Reducing bias | Reweighting and adjusting the decision threshold | The same report before and after each fix | Written |
| – | Explaining decisions | Global and local explanations | Permutation importance and a one-applicant explanation | Coming next |
| – | Model cards and datasheets | A one-page record of a model and its limits | A model card generated from code | Coming next |
| – | The EU AI Act and UK rules in practice | Risk categories and required documents | A system mapped to its categories, with official sources | Coming next |
| – | Privacy | UK GDPR basics and a data protection impact assessment (DPIA) | A filled-in DPIA and personal-data redaction | Coming next |
| – | Governance in the pipeline | A release gate | A CI check that fails when fairness or documents fail | Coming next |

The # column is the step number that the workshop shows: the module, a dot, and the step's place in the module. Planned lessons get theirs when they are written. Each module ends with a recap step: [Module 0's](course/exercises/04/README.md) is step 0.2 and [Module 1's](course/exercises/13/README.md) is step 1.4. Each goes back over what each step solved and what changes in production, and has no hands-on.

## Where this course fits

It comes late on the path to becoming an AI engineer, because it checks the systems that the earlier courses teach you to build:

1. [Prompt engineering with local models](https://github.com/IcodeNet/icode-course-prompt-engineering): ask a model well, and measure the answers.
2. [LangChain and LangGraph](https://github.com/IcodeNet/langchain-langgraph-course): build agents that use tools.
3. [AI Agents and Evals](https://github.com/IcodeNet/icode-course-agents-evals): test an agent with golden sets (cases with trusted answers), judges and traces.
4. A planned course on classic machine learning and text analysis.
5. **This course:** risk, fairness, explanations and the records that the rules ask for.

None of them is required first.

## What you need

- **Python 3.12 or later**, from [python.org](https://www.python.org/downloads/).
- **Node.js 22.13 or later**, with npm. You write Python; Node.js runs Icode Workshop.
- **Git.**

## Start

```sh
git clone https://github.com/IcodeNet/icode-course-ai-governance.git
cd icode-course-ai-governance/course
npm run help     # shows the set-up step by step; it only looks, so run it whenever you are unsure
npm run setup    # installs the course engine and a private Python environment in course/.venv
npm run doctor   # checks the engine, Node.js, Python and the pinned packages
npm start        # opens the workshop at http://127.0.0.1:5173
```

Run every `npm` command in the `course` folder. `npm run setup` installs the exact package versions from [`requirements.lock`](requirements.lock) into a virtual environment, a private folder of Python packages, so nothing is installed system-wide. If another program already uses one of the workshop's ports, `npm start` uses the next free port and prints the address to open.

Pick a lesson, edit **Your code**, then choose **Run tests**. Your work is saved in `course/.workshop/`, which git ignores. **Reset your code to the starter** brings the starter back and keeps a backup.

Each lesson ends with a program to run yourself:

```sh
cd course
source .venv/bin/activate                          # Windows: .venv\Scripts\activate
cd .workshop/tracks/python/playgrounds/10          # the step's folder: 10 for step 1.1
python main.py
```

### Run it in the cloud (GitHub Codespaces)

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/IcodeNet/icode-course-ai-governance)

The dev container comes with Node.js 22, Python 3.12 and Git. When the codespace is created it runs `cd course && npm run setup`; each time a client attaches, the workshop starts and opens in a browser tab (port 5173). Keep the forwarded ports private, the default. A codespace runs under your own GitHub account and uses its monthly allowance ([how Codespaces use is measured](https://docs.github.com/en/billing/concepts/product-billing/github-codespaces)). Stop it when you take a break. Your progress in `course/.workshop/` lives in the codespace, not in git, so pushing does not save it, and deleting the codespace deletes your progress. Before you delete it, download that folder or copy the files you want to keep.

## Course commands

From `course/`:

| Command | What it does |
|---|---|
| `npm run help` | A set-up tutorial in the terminal: shows what is done, explains each step and gives the next command. It changes nothing |
| `npm run setup` | Installs the engine and the Python environment |
| `npm run doctor` | Checks the engine, Node.js, Python and the packages |
| `npm start` | Starts the workshop |
| `npm run validate` | Checks the course structure and the check questions |
| `npm test` | Checks that every starter fails and every solution passes |
| `npm run test:tools` | Unit tests for the course's runner scripts |
| `npm run certificate -- --name "Your name"` | Issues a certificate once every coding task passes |

From the repository root, with the course's environment active:

| Command | What it does |
|---|---|
| `python -m pytest` | Tests the invented datasets in `src/course_support/` |
| `ruff check .` and `ruff format --check .` | Lint (finds likely mistakes) and checks the code layout |

## Continuous integration

[`.github/workflows/ci.yml`](.github/workflows/ci.yml) runs on every push and pull request: the link checker's unit tests and a JSON check of the manifests (`verify`), then set-up, lint, the dataset tests, the runner scripts' tests, `validate` and the engine acceptance (`course`). [`.github/workflows/links.yml`](.github/workflows/links.yml) checks external links in changed Markdown files on pull requests, and every link once a week.

## Reporting a problem

In the workshop, the flag in each step header (**Report a problem with this step**) opens a new issue with the step and versions filled in. You can also open one from [Issues](https://github.com/IcodeNet/icode-course-ai-governance/issues/new/choose). Never include keys, tokens or personal data.

## Licence

[MIT](LICENSE), copyright iCode.net Limited.
