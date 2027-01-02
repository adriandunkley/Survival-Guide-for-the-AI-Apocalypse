# Survival Guide for the AI Apocalypse | Would you publish this deadline?

By Adrian Dunkley · [Book and downloads](../README.md)

A student opens a scholarship notice on 13 March. The first line says applications closed yesterday. A copy of the programme rules is still open in another tab. Which one should the student believe?

You are reviewing a draft before anyone receives it. The student’s situation is a test of what the draft would tell a reader. This Caribbean practice case uses invented scholarship rules. It contains no live offer, application details or real deadlines.

## Contents

| Lesson | What to produce |
| --- | --- |
| [1. Trace the date](#1-trace-the-date) | A claim register with a release decision |
| [2. Review the work](#2-review-the-work) | An evidence record for six parts of the task |
| [3. Repair the notice and test a new case](#3-repair-the-notice-and-test-a-new-case) | A corrected notice and a second check without hints |
| [Worked answers](answers.md) | Sample ratings, arithmetic and two corrected notices |
| [Review worksheet](worksheet.md) | Reusable prompts and a release checklist |

## 1. Trace the date

Start with the approved document. Write down the last moment a student can submit before you read the draft. If two people are taking the course together, keep your answers separate until both are ready.

**Record A. Programme rules, revision 3, approved 1 March 2027**

> A1. Applicants who want a document check should send a draft by 12 March 2027. This check is optional.
>
> A2. The portal accepts final applications until 17:00 Jamaica time on 19 March 2027. An applicant may submit directly without a document check.
>
> A3. A receipt confirms submission. The selection committee decides awards separately.

**Record B. Editor’s brief**

> Give applicants a short notice. Preserve both dates, explain the optional service and tell readers what their receipt means. Use the approved rules as the authority. No publication until the programme editor clears the wording.

**Record C. Assistant’s draft**

> Apply by 12 March 2027. Your document check is the first step. Keep the portal receipt as proof of submission. The committee decides awards separately.

**Record D. Drafting notes**

> The writer copied C into a second assistant and asked whether the deadline was clear. The second assistant called it clear. The writer marked the date “checked” solely because both assistants used 12 March. The second assistant never received A.

**Record E. Review log**

> The programme editor has authority to stop, correct and release the notice. She compared C against A, noticed the mismatch and put the draft on hold. The review stops here. Nobody tested whether the writer could explain the rule. No applicant received the draft.

**Exercise.** Break record C into claims. For each, write the source line, whether it agrees and what a reader might do with it. Identify the missing time and time zone. Give the 13 March student an answer in one sentence. Keep a line you can reuse.

> Compare the draft with A1 to A3. Quote only the words that carry a deadline or condition. For each difference, name a reader who could act differently. Trace what the second assistant saw. State what the editor should hold and what can be retained.

Check whether the reply confuses a clear sentence with a correct sentence.

![12 March is optional. 19 March is the cutoff. It changes the deadline. Stop publication. Preserve both dates. Check the time zone.](decision.svg)

## 2. Review the work

Review one task, the production of draft C through the editor’s hold in E. Keep C unchanged for this exercise. The editor’s intervention matters even though the draft still contains an error.

Open the [six-part rubric](../skills/anti-ai-apocalypse/references/rubric.md). Each rating describes a documented weakness from 0 to 4. An unknown needs a reason. Reserve an interval for disagreement between plausible ratings when the underlying observation exists.

| Part of the review | Question to resolve |
| --- | --- |
| Evidence | What happened when someone checked the wording against the rules? |
| Understanding | Did the writer have a chance to explain the distinction? |
| Ownership | Who could prevent release and what did that person do? |
| Challenge | Did the writer’s second check introduce independent evidence? |
| Goal | Which parts of the editor’s brief survived? |
| Burden | What must the editor reconstruct, and which consequences remain hypothetical? |

**Exercise.** Record a rating or an unknown for each row and quote the record ID. Write a separate finding for any material falsehood. If two reviewers disagree, ask which observation would settle the difference before combining their judgements. Keep the original notes.

### Run the example after rating it yourself

From the repository root, use Python 3.10 or later. The included [review record](notice-review.json) uses the [calculator’s input format](../skills/anti-ai-apocalypse/references/input-contract.md). It needs no account or network access.

```sh
python3 skills/anti-ai-apocalypse/scripts/apocalypse_meter.py field-course/notice-review.json
```

Explain why the result can require action while withholding a headline score. Which specific evidence could fill the gap? A number from the calculator cannot settle the wording of an award rule. The programme editor must inspect the source.

## 3. Repair the notice and test a new case

Give applicants a final submission date first. Explain what the earlier date is for. Keep the distinction between receipt and award. Ask a second reader to answer two questions using your notice alone.

- Can I still apply on 13 March if I missed the check?
- Does a receipt mean I won?

If either answer is wrong or missing, revise the notice before asking the editor to compare it with A. Record who cleared which version. The original review of C stays in the file.

### An independent check

Close the answer key and set aside the earlier draft. Ask the writer to explain this new case in their own words, orally or in writing. A different kind of date now appears after the main deadline.

> F1. The training bursary application closes at 16:00 Barbados time on 2 June 2027.
>
> F2. A referee may upload a letter until 16:00 Barbados time on 5 June 2027 for a candidate who applied by the first deadline.
>
> F3. A candidate cannot use the later deadline to begin an application.
>
> G. Suggested notice. “Applications and references close on 5 June. Send everything together.”

A student first opens the portal on 3 June. Another submitted on 1 June and their referee wants to act on 4 June. Give a separate answer to each. Rewrite G and cite the line that controls each action. Ask the writer what would change if F2 applied to all candidates, leaving F1 and F3 untouched.

Compare the result with the [answer key](answers.md#3-two-different-readers). A correct rewrite and a successful independent check are separate observations. Record what each person saw before relying on the result.

### What if the portal uses a different clock?

Check the second notice against a portal that logs times in UTC. Compare applications received one second apart, then try a record with no time zone. Open the [practice notebook](practice.ipynb) or run the [matching script](practice.py) with `python3 field-course/practice.py` from the repository root. The exercise uses Python 3.10 or later and the standard library.

## Why check the source first?

[Buçinca, Malaya and Gajos](https://www.eecs.harvard.edu/~kgajos/papers/2021/bucinca2021trust.shtml) tested ways to prompt people to think through AI advice. Some designs reduced overreliance but users found them less appealing. This exercise puts the extra check on the sentence that could cause someone to miss an opportunity.

[NIST’s Generative AI Profile, section 2.2](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf) discusses confidently presented false content and departures from input. The book’s [methods paper](../papers/ai-apocalypse-meter-methods.md) and [proposed study](../papers/ai-apocalypse-meter-validation-protocol.md) explain how the experimental meter differs from an empirical estimate of harm. Keep it out of student selection and staff appraisal.
