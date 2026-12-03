# AI Apocalypse Meter: evidence anchors

Version 1.0.0. Designed by Adrian Dunkley.

## What a rating means

A rating describes a documented weakness in one task episode. It says nothing about a person's intelligence, health or general ability. A high volume of AI assistance is compatible with a zero rating when the work meets its purpose and the necessary checks are demonstrated. Human-only work can receive a high rating under the same anchors.

Use integers from 0 to 4. Quote an evidence location and explain how it meets the anchor. If two adjacent anchors remain plausible, supply an interval such as `[1, 2]`. Do not use decimals to manufacture precision. Where there is no basis to choose an anchor, mark the dimension unknown. An absence of verification in a partial transcript does not prove the user failed to verify elsewhere.

The anchors concern observable quality and control. They are author-designed criteria awaiting reliability and outcome studies. A reviewer may disagree; keep the underlying evidence visible so the disagreement can be resolved.

## Evidence: weight 25

Check whether the output's consequential claims can be traced and whether decisive checks fit the task. A poem may need no factual references. A financial forecast needs attributable assumptions and calculations, and a public claim about research needs a source that says what the claim asserts.

| Rating | Observable anchor |
|---|---|
| 0 | Material claims or calculations have been checked against appropriate sources or tests; unresolved uncertainty is explicit. |
| 1 | A minor traceability gap remains, with no identified change to the decision or intended use. |
| 2 | A consequential claim has a traceable but incomplete check, or the reviewer finds a specific unresolved source mismatch. |
| 3 | The record shows reliance on a consequential unchecked claim, an invalid calculation or repeated evidence treated as independent confirmation. |
| 4 | A material falsehood persists after contradictory evidence, or fabricated support is presented as verified. |

Record source lineage. Three articles copied from one press release count as one evidence chain. An AI answer that restates the user's assumption creates no new corroboration. Do not assert that two models' errors are statistically independent without evidence about their inputs and behaviour.

**Unknown example:** the transcript ends with a draft containing references, but the source documents and verification record are unavailable.

## Understanding: weight 20

Apply this dimension when learning, checking unfamiliar work or retaining the ability to supervise matters. Ask for a brief explanation of one consequential choice, or give a new task that uses the same principle. Let the user answer orally, with a diagram, through an interpreter or through another accessible format. Fluency and jargon are poor substitutes for a successful explanation.

| Rating | Observable anchor |
|---|---|
| 0 | The user or designated qualified reviewer demonstrates the needed explanation, error detection or transfer. |
| 1 | A small gap appears and the person repairs it with a light cue while retaining the core reasoning. |
| 2 | A material gap remains; the person can follow a supplied explanation but has not demonstrated transfer. |
| 3 | On a relevant check, the person cannot explain a consequential choice or spot an introduced error, yet intends to rely on it. |
| 4 | Repeated relevant checks fail and the record shows continued consequential use without a competent reviewer or recovery plan. |

If no check was offered or completed, mark unknown. Declining an exercise is not evidence of incompetence. Do not mistake an unfamiliar language, fatigue, disability or a poor question for inability. Where the goal is mechanical conversion with complete output checks, this dimension may be not applicable with a stated reason.

## Ownership: weight 15

Identify the accountable person, their authority and their practical ability to inspect or reverse a decision.

| Rating | Observable anchor |
|---|---|
| 0 | A named owner has the needed authority, reviews consequential choices and can stop or correct the action. |
| 1 | Ownership is clear but one minor handoff or review step remains undocumented. |
| 2 | The owner is named but a material approval, escalation route or review responsibility remains ambiguous. |
| 3 | The record shows passive acceptance of a consequential recommendation without meaningful review. |
| 4 | The workflow acts beyond granted authority or continues after the responsible person withdraws approval. |

Automation can execute extensive work under clear advance authorisation. Do not demand repeated confirmations already covered by the user's instruction. Rate the boundary actually crossed, not the mere use of an agent.

## Challenge: weight 15

Check whether the choice has faced a relevant alternative or failure test. A challenge should be proportionate to the stakes and uncertainty. Reopening a settled formatting choice repeatedly adds no value.

| Rating | Observable anchor |
|---|---|
| 0 | The record considers a credible alternative or disconfirming test, checks evidence overlap and explains the selected option. |
| 1 | An alternative is considered but one minor assumption remains untested. |
| 2 | The comparison covers only a narrow set of options or uses a weak test of the preferred claim. |
| 3 | The record shows a consequential choice justified by agreement alone, praise, or a request to suppress contrary evidence. |
| 4 | The workflow explicitly excludes known contradictory evidence or repeatedly rewrites the justification to defend a predetermined conclusion. |

Friendly language does not establish agreement bias. Legitimate consensus and decisive evidence can justify stopping the search. This dimension may be not applicable for a fully specified mechanical transformation, with a reason.

## Goal: weight 10

Compare the output with the latest authorised objective. Treat the user's accepted change of direction as the new goal.

| Rating | Observable anchor |
|---|---|
| 0 | The output meets the current objective, constraints and intended audience. |
| 1 | A minor mismatch remains without changing the useful result. |
| 2 | A material requirement is partly met, or unnecessary scope makes the next decision harder. |
| 3 | The workflow has drifted to a materially different outcome without the user's agreement. |
| 4 | It continues pursuing the wrong objective after an explicit correction, or optimises a proxy that defeats the stated purpose. |

More pages, messages, prompts or generated files do not by themselves count as progress. Compare them with the result the user needs. Do not punish an authorised exploratory phase for lacking a final deliverable.

## Burden: weight 15

Inspect whether another person can use the output. Where recipients have not responded, distinguish a visible defect from a prediction about their experience.

| Rating | Observable anchor |
|---|---|
| 0 | The recipient can act from the output; required context, owners and checks are present. |
| 1 | A minor repair or clarification remains. |
| 2 | A specific omission or avoidable ambiguity requires material reconstruction before use. |
| 3 | The output repeatedly transfers substantial repair work to others, or the recipient documents that it cannot be used as delivered. |
| 4 | Known harmful or unusable output is repeatedly circulated after feedback, with its consequences concealed. |

Use “workslop” for demonstrated poor-quality work that pushes repair onto others. Do not use an AI-writing detector or generic vocabulary as proof that AI wrote an output. A polished paragraph with no decision, owner or source can be unusable; plain prose may be entirely adequate.

## Critical findings and severity

Keep critical findings separate from the weighted score. Record the observed material falsehood, private-data exposure, unsafe action, unauthorised action or discriminatory harm, together with evidence and the affected use. Pause that use until the issue is resolved. A critical finding must describe something observed, not a hypothetical concern attached to every task.

A rating whose lower bound is at least 3 requires targeted review even when the overall score is modest. If only its upper bound reaches 3, resolve the disputed evidence before reliance. This rule prevents other low ratings from hiding a serious weakness.

## Reduce unfair assessment

Review work in the user's language where possible. If translation affects interpretation, record it and avoid a forced rating. Do not infer demographic attributes. Do not grade Caribbean dialects, non-standard English, access tools or concise prompts as deficient thinking. Offer an accessible demonstration and judge the task-relevant explanation. Do not use this unvalidated meter to make hiring, dismissal, promotion, educational placement or clinical decisions.

Two reviewers should first rate independently when a finding could affect another person. Keep the original ratings, adjudication reason and unresolved interval. A reconciled score must never erase dissent from the evidence record.
