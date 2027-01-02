<p align="center"><img src="assets/survival-guide-for-the-ai-apocalypse-cover.png" alt="Survival Guide for the AI Apocalypse by Adrian Dunkley book cover" width="310" /></p>

# Survival Guide for the AI Apocalypse

By [Adrian Dunkley](https://adriandunkley.net/)

## Table of contents

[Install a skill](#start-here) · [Review a task](#try-one-real-task) · [How the meter works](#how-the-method-works) · [Evidence and limits](#evidence-and-limits)

### [Which deadline should a student trust?](field-course/README.md)

An assistant turns an optional scholarship document check into a closing date. Trace the error through two AI replies and give the editor enough evidence to hold, correct or release the notice.

[Worksheet](field-course/worksheet.md) · [Notebook](field-course/practice.ipynb) · [Python](field-course/practice.py) · [Worked answers](field-course/answers.md)

The meter examines evidence, understanding, ownership, challenge, goal fidelity and downstream burden. It reports the observations, missing evidence and action required alongside any number.

## Start here

| Your next step | Open |
|---|---|
| Use the Claude version | [Setup and complete package](platforms/claude/) |
| Use the Gemini version | [Setup and complete package](platforms/gemini/) |
| Use the ChatGPT version | [Setup and complete package](platforms/chatgpt/) |
| Inspect the core method | [Canonical skill](skills/anti-ai-apocalypse/) |
| Read the backstory and worked example | [Article](https://adriandunkley.net/blog/anti-ai-apocalypse-skill.html) · [Preserved article source](articles/anti-ai-apocalypse-skill.html) |
| Inspect the evidence and tests | [Evaluation record](evaluation/) |

Clone the repository or choose **Code → Download ZIP**. Keep each platform skill folder intact: its reference files and scripts are part of the method.

```bash
git clone https://github.com/adriandunkley/Survival-Guide-for-the-AI-Apocalypse.git
cd Survival-Guide-for-the-AI-Apocalypse
```

## Try one real task

> Use Anti-AI Apocalypse on the work and conversation I provide below. The purpose is [learn, decide, produce or mechanical]. Name exactly what you reviewed. Assess the six dimensions with evidence, retain benefits, and withhold a headline score where evidence is missing. Show critical findings and one targeted repair, then ask for a fresh check.

Supply only material you are authorised to use. Identify the outcome, relevant evidence and decisions that remain yours. Ask the assistant to distinguish what it observed from what it inferred.

## How the method works

Each task episode receives its own evidence-linked ratings. Unknown evidence remains unknown, interval ratings preserve disagreement, and critical findings override an attractive average. A repair addresses the observed failure, then a new example or independent evidence checks whether the repair worked. The methods paper derives arithmetic properties; the prospective protocol specifies human testing that remains to be done.

![Overview of Survival Guide for the AI Apocalypse](assets/anti-ai-apocalypse-overview.svg)

The [review process diagram](assets/anti-ai-apocalypse-review-process.svg) shows how findings lead to the next action.

### Reference material

- [rubric.md](skills/anti-ai-apocalypse/references/rubric.md)
- [input-contract.md](skills/anti-ai-apocalypse/references/input-contract.md)
- [history-review.md](skills/anti-ai-apocalypse/references/history-review.md)
- [methodology.md](skills/anti-ai-apocalypse/references/methodology.md)
- [evidence-base.md](skills/anti-ai-apocalypse/references/evidence-base.md)

## Run the calculator

Python 3.10 or later is sufficient. The calculator uses the standard library and makes no network calls.

```bash
python3 skills/anti-ai-apocalypse/scripts/apocalypse_meter.py examples/anti-ai-apocalypse/decision-review.json
```

The examples are constructed inputs. Replace them with evidence reviewed for your own task; do not treat their ratings as defaults.

## Research drafts

- [AI Apocalypse Meter: methods](papers/ai-apocalypse-meter-methods.md)
- [Prospective validation protocol](papers/ai-apocalypse-meter-validation-protocol.md)

These are conceptual and prospective working papers. No completed human-validation study is claimed.

## Evidence and limits

The 0–100 number is a proposed workflow concern index, not an apocalypse probability, intelligence score or diagnosis. Weights and bands are design choices awaiting human validation. The skill can review supplied conversations or authorised accessible records; installation does not expose your full account history.

The [evaluation record](evaluation/README.md) separates preserved development observations from the reproducible verification performed for this release. Calculator tests establish defined software behaviour; they do not establish reliable model compliance, equivalent results across hosts or measured human benefits. Claude, Gemini and ChatGPT execution must be checked in the account and workspace where you intend to use the skill.

## Related skills

- [Kill My Startup](https://github.com/adriandunkley/Kill-My-Startup)
- [AI Chief of Staff](https://github.com/adriandunkley/AI-Chief-of-Staff)
- [Survival Guide for the AI Apocalypse](https://github.com/adriandunkley/Survival-Guide-for-the-AI-Apocalypse)
- [Caribbean AI Framework](https://github.com/adriandunkley/Caribbean-AI-Framework)

## Licence

[MIT](LICENSE). Referenced research and third-party quotations retain their original rights and attribution.

<p align="center">
  <img src="assets/ai-apocalypse-survival-guide-banner.jpg" alt="Folded-paper people checking a warning meter beside an AI system" width="100%" />
</p>

## Citation and editions

[Cite this book](CITATION.cff) · [Attribution and integrity checks](ATTRIBUTION.md) · [DUNKLEY book directory](https://github.com/caribbeanai/The-AI-Playbook/blob/main/BOOKS.md)
