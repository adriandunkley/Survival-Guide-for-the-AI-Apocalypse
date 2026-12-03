# The AI Apocalypse Meter: an evidence-rated method for reviewing human agency and output quality in AI-assisted work

**Adrian Dunkley**  
[adriandunkley.net](https://adriandunkley.net)

**Version:** 1.0.0, 2 December 2026  
**Research type:** Conceptual methods and software verification  
**Status:** DRAFT. The composite index has not undergone empirical human validation.  
**Companion:** *Testing the AI Apocalypse Meter: a prospective protocol for reliability, usefulness and unintended effects*. The companion uses the same proposed instrument; it reports no independent empirical finding.

## Plain-language account

A finished AI-assisted document can conceal an unchecked calculation, a missing decision owner or an explanation that its user cannot apply. A large amount of AI assistance can also be useful and properly supervised. This paper proposes a way to examine the difference in a specific task. Reviewers record visible evidence, rate six aspects of the workflow and identify the smallest repair that changes the result. The name “AI Apocalypse Meter” is a public-facing metaphor. Its number represents concern under a stated rubric; it does not estimate the probability of catastrophe or measure a person's intelligence.

## Abstract

AI-assisted work creates a measurement problem: output completion, independent understanding and decision quality can diverge. Existing research identifies context-dependent benefits, overreliance, shared-evidence errors and possible costs to skill formation. These findings do not establish a general diagnostic score for an individual user. This paper specifies the AI Apocalypse Meter, a formative, task-level review aid with six dimensions: evidence, understanding, ownership, challenge, goal fidelity and downstream burden. Ratings are linked to inspectable observations. The method separates critical findings from the weighted aggregate, distinguishes unknown evidence from favourable evidence and restricts comparisons to compatible task profiles. It defines a 0–100 concern index, transparent coverage and a possibility range for missing or disputed ratings. Algebraic properties and executable software checks establish boundedness, monotonicity and reproducible calculation under the specification. They do not establish construct validity or improved decisions. The proposed contribution is a coherent workflow from evidence collection through a targeted intervention to a fresh check, with explicit limits on history access and personal inference. The accompanying protocol describes how reliability, usefulness, accessibility and unintended effects could be tested before stronger claims are made.

**Keywords:** human–AI interaction; appropriate reliance; cognitive offloading; skill formation; evidence quality; composite indicators; AI governance.

## 1. The problem is visible in the handoff

A report reaches its recipient with confident recommendations but no source trail for its decisive number. A learner submits correct code and then cannot explain its failure condition. A manager receives an action list with no accountable person. Each case needs a different repair. Treating them all as excessive AI use would conceal the mechanism that makes the work difficult to trust.

The research question is whether a transparent review of task evidence can identify actionable weaknesses without treating delegation itself as a defect. The intended users are individual practitioners, educators and teams reviewing their own authorised work. The intended decision is what to check or repair before relying on a particular output. The method is not intended for employment selection, clinical assessment, student placement or a ranking of people's mental ability.

The principal contribution is a specified procedure, not a demonstrated treatment effect. It joins purpose-sensitive review, evidence-linked ratings, missing-data bounds and an exception rule for critical findings. The paper derives properties of the calculator and defines testable implications. The efficacy of the proposed intervention remains an open empirical question.

## 2. Evidence gives reasons to separate outcomes

AI can improve completed work. Noy and Zhang's randomised professional-writing experiment found productivity benefits, while Brynjolfsson, Li and Raymond studied useful assistance in a deployed customer-service setting [S08, S07]. These results justify measuring gains alongside problems. A review instrument that penalises the fraction of a task delegated to AI would contradict its own purpose.

Effects also depend on the task. Dell'Acqua and colleagues' consulting study describes an uneven capability boundary, and Vaccaro, Almaatouq and Malone's meta-analysis distinguishes improvement over a human alone from improvement over the better of human or AI alone [S09, S10]. The method therefore begins with an objective and comparator. It cannot infer a good result from the presence of both a human and an AI.

Learning requires its own outcome. Bastani and colleagues distinguish performance with a tutor from later unaided mathematics performance [S04]. Kestin and colleagues provide a positive educational comparison using a deliberately designed tutor [S05]. These findings motivate a task-specific understanding check, while leaving open when guidance, independent practice or complete delegation is appropriate.

Shen and Tamkin's revised coding study separates completion from later comprehension and identifies exploratory interaction patterns [S02]. Lee and colleagues' survey links reported critical-thinking activity to task-specific confidence [S03]. The survey cannot establish causal decline in individuals. Neither study supplies coefficients for the meter.

Repeated agreement has a separate problem. Kong and colleagues model how overlapping human and AI evidence, combined with trust, can change classification performance [S01]. The skill uses this as a reason to inspect source lineage. Sharma and colleagues' experiments on sycophancy provide a reason to inspect whether the assistant changes an answer to match the user's preference [S11]. Agreement is evaluated through its effect on evidence and decisions, not through friendliness.

Creative outputs and neurological observations demand further care. Doshi and Hauser's short-story experiment examines both individual creativity and collective similarity [S12]. Kosmyna and colleagues' essay-writing preprint includes EEG and behavioural observations [S15]. Neither finding licenses a text-only judgement about a user's brain health. The proposed rubric contains no neurological construct.

Earlier work places external assistance within a wider history. Risko and Gilbert review cognitive offloading; Parasuraman and Riley describe use, misuse, disuse and abuse of automation [S13, S14]. Buçinca, Malaya and Gajos test interventions that require more active judgement, while also finding acceptability trade-offs [S06]. These sources motivate proportional checks rather than an assumption that additional mental effort is always beneficial.

Finally, NIST's generative-AI profile supplies a governance perspective on specific harms, while the OECD composite-indicator handbook makes transparent construction and sensitivity central to responsible interpretation [S16, S17]. The meter follows those design principles without claiming certification or validated measurement.

## 3. Construct and scope

### 3.1 A task episode is the unit

An episode consists of a current objective, material inputs, relevant interaction, final output and intended use. It may span several messages or files. The scope record names what was inspected and what was unavailable. A single transcript is a partial observation unless the user establishes that it contains the whole relevant process.

Choose one primary purpose: learning, deciding, producing an output or mechanical conversion. The label controls a narrow applicability exception. Understanding and challenge may be excluded for a mechanical task only when no new learning or decision is needed and the conversion can be checked directly. The reason must be written. The remaining dimensions always apply.

### 3.2 Six distinct weaknesses

| Dimension | Question answered by evidence | Weight |
|---|---|---:|
| Evidence | Are consequential claims and calculations checked against appropriate, independent support? | 25 |
| Understanding | Can the responsible person explain or test the choices they need to supervise or learn? | 20 |
| Ownership | Is an authorised person able and willing to inspect, stop or correct consequential action? | 15 |
| Challenge | Has a credible alternative or failure condition been examined without double-counting agreement? | 15 |
| Goal fidelity | Does the work still meet the user's current objective and constraints? | 10 |
| Downstream burden | Can the recipient act without reconstructing missing reasoning or repairing avoidable defects? | 15 |

The dimensions are formative components of a concern profile. They are not interchangeable survey items intended to reveal one latent trait. A highly consistent correlation among them would not by itself establish validity; it could indicate redundant anchors or a rater's general impression leaking into every score.

Ratings run from 0, a demonstrated adequate process, to 4, a severe documented failure. Each dimension has its own observable anchors in the package's rubric. A rating must identify a source location, explain the observation and consider a plausible alternative interpretation. Unknown evidence is recorded explicitly. Absence of an explain-back in a transcript is not equivalent to failing one.

### 3.3 Evidence states

Each dimension is assessed, unknown or permitted not applicable. An assessed dimension has an integer rating or a bounded integer interval. The latter accommodates unresolved disagreement, such as whether an omission is minor or material. It must be justified by evidence. It is not a way to disguise a missing record as a measured value.

Ratings concern the task's requirements. A poem need not carry research references. A decision memo may require a checked calculation and a review owner. Accessible dictation, translation, dialect, a short prompt and extensive automated execution cannot by themselves increase a rating. Those restrictions reduce predictable misuse but still require empirical accessibility testing.

## 4. Calculation and alert rules

### 4.1 Index and coverage

Let A denote the applicable dimensions, K the assessed dimensions and wᵢ the fixed weight. Let rᵢ ∈ {0,1,2,3,4}. For a complete point-rated profile:

\[
S = 25\frac{\sum_{i\in A}w_i r_i}{\sum_{i\in A}w_i}.
\]

The factor 25 maps the rating scale onto 0–100. The scale is a display index. It assumes equal numerical increments between ordinal anchors and does not establish an equal increment in real-world harm. The default weights reflect the author's priorities for this tool; they are not estimated from the literature or presented as expert consensus.

For an assessed interval [lᵢ,uᵢ], use its endpoints. Assign [0,4] to an unknown applicable dimension. Then:

\[
L = 25\frac{\sum_{i\in A}w_i l_i}{\sum_{i\in A}w_i},\qquad
U = 25\frac{\sum_{i\in A}w_i u_i}{\sum_{i\in A}w_i},\qquad
C = \frac{\sum_{i\in K}w_i}{\sum_{i\in A}w_i}.
\]

Report [L,U] as a possibility range and 100C as evidence coverage. Do not call the range a confidence interval. It expresses the combinations allowed by the rubric under a rectangular set of rating possibilities. It does not quantify a sampling distribution or guarantee that observations are correct.

If any applicable dimension is unknown, the headline score is withheld. If every dimension is assessed but one or more intervals remain, display (L+U)/2 as a provisional midpoint with the full range. A midpoint is a presentation choice, not an expected value. Scores may be compared only under compatible purposes, applicability and rubric versions.

### 4.2 Critical findings cannot disappear in an average

Documented material falsehood, private-data exposure, unsafe action, unauthorised consequential action or discriminatory harm triggers a separate alert. The report names the evidence and the affected use. That use should pause until the finding is resolved. The system itself takes no external action.

A dimension with a lower bound of at least 3 requires targeted review even without a critical flag. When only its upper bound reaches 3, resolve the uncertainty before reliance. This non-compensatory rule addresses an inevitable limitation of a weighted average: low concern in one area can numerically offset a serious weakness elsewhere.

### 4.3 Provisional bands

The interface uses four bands: below 25, maintain checks; 25 to below 50, strengthen review; 50 to below 75, rework before reliance; and 75 to 100, stop and rebuild review. These boundaries are author-designed prompts. They have no established clinical, educational or regulatory meaning. Evidence-linked alerts take precedence.

Benefits are recorded separately. A verified time saving or useful explanation remains visible, but it does not subtract points from an unresolved defect. This prevents a numerical exchange in which a faster draft appears to compensate for exposed private information.

## 5. Properties, counterexamples and implications

**Proposition 1: boundedness and monotonicity.** For fixed A and positive weights, 0 ≤ S ≤ 100. Increasing a single rating by Δ ≥ 0 changes S by 25wᵢΔ/Σw. This quantity is non-negative. The result follows directly from the weighted mean of values in [0,4]. It establishes calculator behaviour, not the relation between ratings and outcomes.

**Proposition 2: narrower rating intervals cannot widen the possibility range.** If every revised interval is contained in its original interval, each lower endpoint weakly increases and each upper endpoint weakly decreases. With positive fixed weights, L cannot decrease and U cannot increase. Replacing an unknown with assessed evidence should therefore reduce or preserve the admissible range. The claim assumes an unchanged applicability profile.

**Counterexample 1: equal totals can demand different action.** A profile with evidence rated 4 and all other dimensions 0 scores 25. A profile with every dimension rated 1 also scores 25. The first has a severe evidence failure; the second contains minor weaknesses throughout. The dimension-level alert separates them. The example shows why the index must never be displayed alone.

**Counterexample 2: high coverage does not establish sufficient knowledge.** If all dimensions are rated 0 except unknown understanding, coverage is 80% and the range is [0,20]. A reassuring midpoint would conceal the missing learning evidence. The headline remains unscored. This conservative display rule can create inconvenience, which the protocol will evaluate.

**Counterexample 3: identical ratings can conceal different consequences.** The same omitted check in a private brainstorming note and an operational decision can produce different real harm. The index lacks a probability and consequence model. A separate statement of stakes and intended use is therefore necessary.

The proposed method has three testable implications. Independent reviewers should be able to use the anchors with acceptable agreement. Evidence-linked repairs should improve a specified output or verification task beyond a generic warning. Any improvement should remain useful after counting review time and unintended over-warning. Failure on these tests would require revising or withdrawing the score display.

## 6. Implementation and executed verification

The reference implementation is a Python standard-library command-line calculator. It accepts evidence records rather than raw conversational prose, rejects malformed inputs and emits the method version, input hash, profile, coverage, range and action. It performs no model inference, network request or account-wide retrieval. A collection mode reviews supplied history episodes and intentionally provides no overall personal score.

The accompanying test suite checks the full 15,625-state space of complete integer-rated default profiles against the specified equation. It also checks monotonic increments, interval narrowing, unknown evidence, authorised mechanical exclusions, benefit separation, critical findings, duplicate JSON keys, invalid types, local file output and supplied-history scope. The release record contains the executed command and results. Those tests establish conformance of arithmetic and input handling for the checked cases. They cannot establish that a reviewer chose correct evidence or that users make better decisions.

Constructed demonstration records are labelled as such. They are software fixtures, with no participant measurements. The implementation preserves the original evidence record and includes a canonical input hash so a later calculation can be checked against the same inputs. Hashing is not anonymisation.

## 7. Intended use and failure modes

The shortest useful intervention should follow the specific failure: verify the consequential claim, ask for an explanation of a decision, inspect a genuinely different source, or name the owner of an action. A fresh check should use a new example or independent evidence. Repeating the assistant's own explanation is weak evidence of transfer.

A history review requires declared access and sampling. The skill can inspect supplied or authorised material, not every past conversation by default. It must separate superseded drafts from unresolved final defects and report the reviewed denominator. A count of observed patterns in a self-selected export is a description of that sample.

The meter itself can cause problems. A prominent number may increase automation bias, invite gaming or shame users. Its name may distract from a modest operational purpose. Excessive checks may waste time or discourage useful access tools. A reviewer may mistake writing style for competence. A critical finding may become a convenient excuse to block a colleague's work. The protocol therefore measures comprehension, warning fatigue, accessibility and misuse, and compares a profile-only presentation with a numeric meter.

## 8. Limitations and next research decision

The six dimensions may overlap. The evidence and challenge ratings can both respond to a duplicated source; reviewers must explain the different failure attributed to each. Weight choices, ordinal spacing and band boundaries remain contestable. Missing-data ranges exclude uncertainty about dishonest or mistaken evidence. Purpose-sensitive exclusions may make the instrument easier to use while opening a route to favourable relabelling.

The literature spans professions, education, model generations and experimental designs. It supplies mechanisms and counterexamples, not a universal causal estimate. The source search was targeted and narrative. The recent Kong paper and the coding and essay-writing preprints require version-aware interpretation. No external expert panel, ethics approval, registration or human validation is claimed.

The next research decision is whether independent reviewers can apply the anchors consistently enough to justify an intervention trial. If they cannot, revise the rubric before collecting efficacy data. If a profile-only report works as well with less misunderstanding, remove the headline number.

## Declarations

**Data and code:** The package includes the proposed rubric, local calculator, software tests and constructed inputs. No private conversation dataset or participant data is included.

**Ethics:** No human participant study was conducted for this methods draft. The prospective protocol requires actual consent and the applicable institutional review before recruitment. The instrument is unsuitable for consequential personal assessment without appropriate validation and governance.

**Funding and conflicts:** No project-specific funding or conflict declaration was supplied. The author must confirm these statements before scholarly submission. The cited institutions have not endorsed the instrument.

**AI assistance:** AI tools assisted literature discovery, drafting and code production. Source checking and software verification are documented in the release record. The author remains responsible for the public claims and any subsequent scholarly submission.

**Overlap:** The companion protocol reuses this instrument and evidence base to specify future tests. It is not a second report of completed results.

## References

S01. Kong, D., Lyu, L., Amin, S., Bennouna, A., Huttenlocher, D. and Ozdaglar, A. (2026). *AI-Assisted Classification under Correlation Neglect and Trust*. arXiv:2611.05870. [Record](https://arxiv.org/abs/2611.05870).

S02. Shen, J. H. and Tamkin, A. (2026). *How AI Impacts Skill Formation*. arXiv:2601.20245, version 3, 23 November. [Version examined](https://arxiv.org/html/2601.20245v3).

S03. Lee, H.-P. et al. (2025). The Impact of Generative AI on Critical Thinking: Self-Reported Reductions in Cognitive Effort and Confidence Effects From a Survey of Knowledge Workers. *CHI '25*, article 1121. [DOI](https://doi.org/10.1145/3706598.3713778).

S04. Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakcı, Ö. and Mariman, R. (2025). Generative AI without guardrails can harm learning: Evidence from high school mathematics. *PNAS*, 122(26), e2422633122. [DOI](https://doi.org/10.1073/pnas.2422633122). [Affiliation correction](https://doi.org/10.1073/pnas.2518204122).

S05. Kestin, G., Miller, K., Klales, A., Milbourne, T. and Ponti, G. (2025). AI tutoring outperforms in-class active learning: an RCT introducing a novel research-based design in an authentic educational setting. *Scientific Reports*, 15, 17458. [DOI](https://doi.org/10.1038/s41598-025-97652-6).

S06. Buçinca, Z., Malaya, M. B. and Gajos, K. Z. (2021). To Trust or to Think: Cognitive Forcing Functions Can Reduce Overreliance on AI in AI-assisted Decision-making. *Proceedings of the ACM on Human-Computer Interaction*. [DOI](https://doi.org/10.1145/3449287).

S07. Brynjolfsson, E., Li, D. and Raymond, L. (2025). Generative AI at Work. *The Quarterly Journal of Economics*, 140(2), 889–942. [DOI](https://doi.org/10.1093/qje/qjae044).

S08. Noy, S. and Zhang, W. (2023). Experimental evidence on the productivity effects of generative artificial intelligence. *Science*, 381, 187–192. [DOI](https://doi.org/10.1126/science.adh2586).

S09. Dell'Acqua, F. et al. (2026). Navigating the Jagged Technological Frontier: Field Experimental Evidence of the Effects of Artificial Intelligence on Knowledge Worker Productivity and Quality. *Organization Science*, 37(2), 403–423. [DOI](https://doi.org/10.1287/orsc.2025.21838).

S10. Vaccaro, M., Almaatouq, A. and Malone, T. W. (2024). When combinations of humans and AI are useful: A systematic review and meta-analysis. *Nature Human Behaviour*, 8, 2293–2303. [DOI](https://doi.org/10.1038/s41562-024-02024-1).

S11. Sharma, M. et al. (2024). Towards Understanding Sycophancy in Language Models. *ICLR*. [Author manuscript](https://arxiv.org/abs/2310.13548).

S12. Doshi, A. R. and Hauser, O. P. (2024). Generative AI enhances individual creativity but reduces the collective diversity of novel content. *Science Advances*, 10(28), eadn5290. [DOI](https://doi.org/10.1126/sciadv.adn5290).

S13. Risko, E. F. and Gilbert, S. J. (2016). Cognitive Offloading. *Trends in Cognitive Sciences*, 20(9), 676–688. [DOI](https://doi.org/10.1016/j.tics.2016.07.002).

S14. Parasuraman, R. and Riley, V. (1997). Humans and Automation: Use, Misuse, Disuse, Abuse. *Human Factors*, 39(2), 230–253. [DOI](https://doi.org/10.1518/001872097778543886).

S15. Kosmyna, N. et al. (2025). *Your Brain on ChatGPT: Accumulation of Cognitive Debt when Using an AI Assistant for Essay Writing Task*. arXiv:2506.08872, version 2. [Record](https://arxiv.org/abs/2506.08872v2).

S16. National Institute of Standards and Technology (2024). *Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile*. NIST AI 600-1. [DOI](https://doi.org/10.6028/NIST.AI.600-1).

S17. OECD/European Union/EC-JRC (2008). *Handbook on Constructing Composite Indicators: Methodology and User Guide*. OECD Publishing. [DOI](https://doi.org/10.1787/9789264043466-en).
