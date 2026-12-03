# Method and interpretation

## Purpose

The AI Apocalypse Meter is a task-level review aid. It converts six explicit observations about an AI-assisted workflow into a visible concern index. It aims to help users decide what to check before relying on an output. Its name is a metaphor. It cannot estimate existential catastrophe, diagnose cognitive decline or certify that a person is thinking.

Adrian Dunkley proposed the skill as a contrarian check on AI slop, passive approval, goal drift and reduced independent thought. Version 1.0.0 combines established concerns from human–automation research with an original rating and reporting procedure. The combination, weights, bands and interventions are design proposals. They have not been empirically validated.

## What is being measured

The unit is one task episode with a defined objective and evidence boundary. Each applicable dimension receives a rating from 0 to 4. The dimensions are formative: each records a different potential weakness. A workflow may have excellent factual checks and poor decision ownership. The method does not assume a single hidden psychological trait causes all six ratings.

Use the word “concern” for the index. Risk also depends on the consequence, exposure and probability of a failure, which this score does not estimate. Record task stakes separately in the narrative. Do not translate 70 points into a 70% probability of failure or harm.

## Formula

Let A be the applicable dimensions and K the dimensions with assessed evidence. Let wᵢ be the fixed weight and rᵢ the rating. The default weights are 25, 20, 15, 15, 10 and 15 for evidence, understanding, ownership, challenge, goal and burden. They sum to 100.

For a complete point-rated assessment:

**S = 25 × Σᵢ∈A(wᵢrᵢ) / Σᵢ∈A(wᵢ).**

For a full default profile this reduces to Σ(wᵢrᵢ)/4. The factor 25 maps the ordinal 0–4 anchors onto 0–100. Treating adjacent anchors as equal increments is an explicit simplification; an increase from 10 to 20 has no demonstrated relationship to an increase from 60 to 70 in real harm.

For an interval rating [lᵢ, uᵢ], replace rᵢ with the interval. For an unknown dimension use [0, 4]. Calculate:

**L = 25 × Σ(wᵢlᵢ) / Σ(wᵢ)** and **U = 25 × Σ(wᵢuᵢ) / Σ(wᵢ).**

**Coverage = Σᵢ∈K(wᵢ) / Σᵢ∈A(wᵢ).**

The denominator includes unknown applicable dimensions. Their absence must not improve the score. Show the range [L, U] and coverage. Withhold the headline point whenever any active dimension is unknown. When every dimension is assessed but some ratings are disputed, show the midpoint (L+U)/2 as provisional, with the full interval beside it. This midpoint is a display convention; it is not an expected value.

These ranges describe what the rubric permits under the supplied information. They are not statistical confidence intervals and do not cover every possible source of error. A mistaken observation can still lead to a narrow but wrong range.

## Why these weights

Evidence receives 25 because a material falsehood can invalidate an otherwise useful output. Understanding receives 20 because the skill is intended to preserve the ability to supervise and learn. Ownership, challenge and burden receive 15 each; goal receives 10. These are author choices, not estimates from the cited studies or a claimed expert consensus.

Every report should retain the six-dimensional profile so readers can see what drives the total. Research should compare these weights with equal weights, alternate stakeholder weights and a profile-only report. A score that changes the recommended action under reasonable weighting changes needs an explicit sensitivity note.

Only understanding and challenge may be excluded for a mechanical transformation, such as verified reformatting of a known table, when no new learning or decision is required. The record must state why. Evidence, ownership, goal and burden still apply. Renormalisation allows that task to be reviewed without pretending every delegated action requires a quiz. Scores from different applicability profiles are not directly comparable.

## Bands and action

| Score | Display band | Suggested response |
|---|---|---|
| 0 to below 25 | Maintain checks | Preserve the demonstrated checks and address any specific minor defect. |
| 25 to below 50 | Strengthen review | Resolve the weakest evidenced dimension before wider use. |
| 50 to below 75 | Rework before reliance | Repair the output and recheck the consequential choices. |
| 75 to 100 | Stop and rebuild review | Pause reliance on the affected workflow and reconstruct its evidence and human review. |

The boundaries are provisional interface choices. They are not clinical, educational or regulatory cut-offs. A low score is not a safety certificate. Any critical finding overrides the aggregate action. A dimension whose lower bound is at least 3 requires targeted review; an upper bound at least 3 requires resolving the uncertainty.

## Benefits remain visible

Record specific gains: an independently checked calculation completed sooner, an accessible translation, a clearer first draft, or a learner who solved a fresh problem. The index should not punish successful delegation. Report gains beside the concern profile, but do not subtract time saved from exposed private data or a fabricated source.

## What the method adds

The proposed contribution is the combination of an evidence ledger, purpose-sensitive applicability, missing-data bounds, a non-compensatory critical-finding rule and an intervention followed by a fresh check. The underlying concerns are established. No claim is made that this is the first review method to use any individual component. The literature search was targeted and narrative, not a systematic novelty review.

## Improvement and comparison

Keep the original review, the repair, the new evidence and the revised ratings. Compare like tasks with the same rubric version, purpose and applicability. If the transcript grew, explain that the change may reflect new visibility. A reduced score after the reviewer supplies more favourable wording is not evidence of improved work.

For a history review, report episodes individually and describe repeated mechanisms with counts and denominators. Do not merge learning, creative work, routine conversion and consequential decisions into a single personal label. Audit corrections as well as errors: an earlier bad draft that was caught before use may demonstrate a working review process.

## Evidence and limits

The cited studies motivate verification, appropriate reliance, learning checks and task-specific evaluation. They do not establish the validity of this score or a universal rule that AI assistance harms thinking. The companion validation protocol specifies prospective reliability, usability and outcome tests. Until those tests are completed, present the meter as an experimental review aid.
