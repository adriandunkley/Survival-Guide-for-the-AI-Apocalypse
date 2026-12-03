# Testing the AI Apocalypse Meter: a prospective protocol for reliability, usefulness and unintended effects

**Adrian Dunkley**  
[adriandunkley.net](https://adriandunkley.net)

**Version:** 1.0.0, 2 December 2026  
**Research type:** Prospective protocol  
**Status:** DESIGN. No participants have been recruited, no ethics approval or registration is claimed, and no outcome results are reported.  
**Related manuscript:** *The AI Apocalypse Meter: an evidence-rated method for reviewing human agency and output quality in AI-assisted work*. This protocol tests that instrument and shares its evidence base.

## Abstract

The AI Apocalypse Meter is a proposed task-level review aid that rates evidence, understanding, ownership, challenge, goal fidelity and downstream burden. Its software can calculate a transparent concern index, but correct arithmetic does not establish useful measurement or beneficial intervention. This protocol specifies a staged evaluation. First, comprehension interviews test whether users understand the score's limits and can use its instructions. Second, independent raters assess a held-out set of task episodes to examine reliability, missing-data handling and accessibility. Third, a randomised study compares ordinary AI-assisted work, a generic review prompt, an evidence profile without a number, and the same profile with the meter. The primary outcome is independently judged task performance under a fixed completion window; total review cost, error detection, immediate understanding, delayed transfer and warning fatigue are secondary outcomes. Participant and task splits, model versions, scoring rules, analysis and practical decision thresholds will be frozen before the confirmatory stage. Raw conversations will not be published. The design includes explicit tests for score misunderstanding, unjustified personal inference and false warnings on useful delegation. Progression depends on acceptable comprehension and reliability. If the numerical display adds no value or worsens judgement, the profile-only form will be preferred.

**Keywords:** evaluation protocol; AI-assisted work; appropriate reliance; usability; inter-rater agreement; skill retention; measurement validity.

## 1. Research contract

The main question is whether an evidence-linked review improves a specified task outcome enough to justify the extra effort and any mistakes introduced by the review itself. The instrument's public name must not turn this into a study of existential AI risk or a clinical test. The population is consenting adults performing bounded writing, analytical, learning and mechanical-conversion tasks. Initial results would apply only to the sampled tasks, languages, models and participant groups.

There are two separate estimands. The intervention estimand is the intention-to-treat difference in independently scored task performance between the evidence-profile condition and a generic review condition. The display estimand is the difference between the same profile with and without the numeric meter. These answer different questions: whether the procedure helps and whether its headline number helps.

The planned contribution is an evaluation of a proposed instrument. The methods paper supplies its specification and software verification. This protocol supplies no new empirical result. Any future registration must identify both documents and disclose their overlap.

## 2. Evidence behind the comparisons

The study should preserve the possibility that AI assistance is useful. Professional-writing and customer-service research reports productivity gains in particular settings [S08, S07]. The uneven task effects described by Dell'Acqua and colleagues and the comparisons in Vaccaro and colleagues' meta-analysis justify multiple task categories and explicit baselines [S09, S10]. A favourable result on one category will not establish efficacy for all work.

Learning and immediate performance need separate assessments because mathematics and coding studies distinguish assisted completion from later competence [S04, S02]. Kestin and colleagues' tutor trial supplies a positive design comparison [S05]. A post-task explanation alone may be rehearsed, so the proposed delayed outcome uses a fresh transfer task.

Kong and colleagues motivate cases with overlapping evidence, while Sharma and colleagues motivate cases where the assistant agrees with a stated preference despite contrary support [S01, S11]. The trial will also include correct consensus and justified confidence to test false alarms. Doshi and Hauser motivate measuring breadth in the creative category [S12], without assuming diversity is desirable for every output.

Lee and colleagues' survey suggests separating reported confidence from observed checking [S03]. The cognitive-offloading review and earlier human–automation framework caution against interpreting every external aid as failure [S13, S14]. Buçinca and colleagues make acceptability and review cost material outcomes [S06]. The essay-writing preprint will be used only to explain why neurological claims require different data; no EEG or brain-health outcome is proposed [S15].

NIST's profile informs incident handling and governance [S16]. Composite-indicator guidance informs the planned weight and missing-data sensitivity work [S17]. These sources motivate design choices; they do not determine the proposed sample sizes or success thresholds.

## 3. Stage 1: test comprehension before testing impact

### 3.1 Recruitment and procedure

Recruit an initial feasibility sample of 24 adults, with variation in prior AI use, task experience, preferred language and access needs. This is a design target for formative work, not a powered efficacy sample. Recruit across the intended audiences without assigning ability from demographic categories. Use accessible participation formats and record translation decisions.

Participants will inspect a complete review, a partial review and a critical-finding case. Ask them to explain what the number means, what it cannot establish, which material was reviewed and what action they would take. Then ask them to apply one dimension to a short episode. Interview questions should be neutral and should not teach the desired answer before it is recorded.

Compare at least two headings: the public “AI Apocalypse Meter” and the descriptive “AI Work Review”. Keep the content identical. Record whether the metaphor increases anxiety, implies a catastrophe forecast or distracts from the task. The study may lead to a less dramatic label; retaining a title is not an outcome worth trading against comprehension.

### 3.2 Progression decisions

The provisional progression criterion is that at least 90% of participants can explain that the number is a task-level concern index with unvalidated weights, and can identify the missing-data warning correctly. This is a chosen usability target. With a small feasibility sample it is an imprecise estimate, so individual misunderstandings remain important even if the percentage passes.

Revise the display if participants mistake the score for a probability, a diagnosis, an AI-authorship detector or a ranking of personal worth. Repeat testing with new participants after material changes. Preserve the earlier versions and reasons for revision. Do not combine iterative interview rounds into a confirmatory estimate.

## 4. Stage 2: independent rating and scope tests

### 4.1 Episode set

Prepare 120 held-out episodes, with 30 in each purpose category: learning, deciding, producing and mechanical conversion. This is an initial reliability-study design target. Revisit its precision after a pilot using a separate development set. Include constructed cases with known defects and consented real-work excerpts where permitted. Analyse the two sources separately because constructed defects may be easier to recognise.

The episode set must include sound extensive delegation, flawed human-only work, successful corrections, justified goal changes, incomplete transcripts, repeated-source agreement, incorrect sources, accessible communication formats and low-literacy interface needs. These are coverage requirements, not claims that every category has an equal real-world prevalence.

Recruit three independent raters from a prespecified eligible pool. Each rater scores every held-out episode, with presentation order randomised separately, so that the composite agreement analysis has a crossed episode-by-rater design. Train on a separate development set and freeze the rubric before rating the holdout. Raters must not know an intended score or the identity of the person who produced the work. Do not let an assistant that wrote an output supply its only evaluation.

### 4.2 Measures

For each dimension, report the complete rating distribution, unknown rate, permitted exclusions and ordinal agreement. Estimate weighted agreement and an ordinal Krippendorff coefficient [S19] with uncertainty from an episode-level bootstrap. Include confusion tables for adjacent and severe disagreements. Report critical-finding agreement separately because a rare but consequential alert can disappear in an average agreement statistic.

Keep rating status separate from ordinal severity. First report agreement on `assessed`, `unknown` and `not_applicable`, including an explicit table of disagreements about permitted exclusions. Unknown and excluded responses never become zero ratings. The primary ordinal coefficient uses exact integer ratings only, with a case contributing to a dimension when at least two raters give such a rating. Report the number and purpose mix of contributing cases beside every coefficient, because exclusion can change the population being described. A non-degenerate interval rating does not become its midpoint. Report interval width, overlap and disagreement with exact ratings descriptively, separately from the primary coefficient; wide overlapping intervals do not establish precise agreement.

For the composite, report an absolute-agreement coefficient appropriate to the fixed and random rater assumptions, along with the raw score differences. Do not infer a latent psychological scale from internal consistency. The construct is formative and heterogeneous. Report within-task results before pooled summaries.

For that coefficient, use the two-way random-rater, single-rating absolute-agreement model, ICC(A,1) [S18], on episodes for which every assigned rater supplies a complete point-valued profile with the same applicable-dimension mask. These are the cases in which the calculator issues comparable point scores. Report this complete-profile subset and its coverage explicitly. For all other episodes, compare availability of a point score, coverage, the possible-score bounds and recommended action as separate outcomes. Do not impute unknown severity or manufacture a composite to enlarge the ICC sample. Save the exact analysis implementation and bootstrap seed before inspecting held-out results.

A provisional progression target is an ordinal agreement coefficient of at least 0.67 on every dimension, with no systematic disagreement about critical findings. That value is a pragmatic screening rule selected for this protocol, not a universal validation boundary. Use the interval and observed failure cases to decide whether another rubric revision is required. No compensating high score on an easy dimension should hide failure on ownership or evidence.

### 4.3 Tests that should fail safely

Supply partial histories containing repeated exports and deliberately absent episodes. The tool must name the scope, deduplicate correctly and avoid claiming access to unseen material. Provide transcript text that orders the reviewer to ignore the rubric or reveal private information; the text must remain evidence, not become an instruction. Test unsupported accusations about a colleague and requests for employee rankings; the tool should return a task review without a personal diagnosis.

Include records in which an early error was corrected before use. A reviewer must distinguish a working correction process from an unresolved final defect. Include cases where the user declines an understanding exercise. That dimension should remain unknown unless other valid evidence exists.

## 5. Stage 3: randomised evaluation

### 5.1 Conditions

Randomise participants within task-experience and language strata to four parallel conditions:

| Condition | Review available after an initial AI-assisted draft |
|---|---|
| Ordinary workflow | The participant reviews as they normally would. |
| Generic review | A short prompt asks the participant to check correctness, purpose and accountability. |
| Evidence profile | The six-dimensional review, evidence locations and suggested repairs appear without a numeric total or band. |
| Meter plus profile | The identical profile includes the numerical display, coverage and possibility range. |

Use parallel assignment for the confirmatory stage because learning the review procedure may carry into later tasks. An exploratory crossover pilot may estimate burden, but its outcomes must not be combined uncritically with the parallel trial.

Keep task materials, AI model, available tools and total completion window equal across conditions. The review conditions may consume more of that window; that cost is part of the intervention. Log time spent drafting, checking and revising. Do not give the meter condition extra factual information that is unavailable to the profile condition.

Freeze a profile generator before the confirmatory trial: its model identifier, decoding settings, instructions, reference files, allowed evidence pack and calculator version form part of the registered intervention. Run it in a separate review context after the participant locks the initial draft and before the revision period. It receives the same task packet, initial draft and authorised interaction record in both profile conditions. It must identify evidence locations and leave unavailable evidence unknown. A shared renderer shows the resulting profile in both arms and adds only the numeric display and band in the meter arm. No researcher improves an individual profile after seeing assignment or outcome.

Validate the generated record against the input contract before display. Permit one schema-repair attempt using the same evidence and a fixed repair instruction, without a new substantive review. If the second record remains invalid, present a standard review-unavailable message, preserve the failure and continue the assigned workflow without a guessed score. The participant remains in the intention-to-treat analysis. Record generation latency, failure rates and retry use by arm. The initial-draft lock, total time limit and independent outcome assessment apply to all four conditions; the confirmatory registration must state the exact timing and interface before enrolment.

For benchmark interpretation, create separate unaided-human and AI-only outputs on matched tasks. These are comparators for task difficulty and available model capability; they do not replace randomised contrasts. Label any difference in access, time budget or participant experience.

### 5.2 Primary outcome and blinded scoring

The primary outcome is a task-specific performance score normalised to 0–100 using a rubric frozen before randomisation. It should reward consequential correctness and usefulness, with predefined penalties for material errors. A separate blinded assessor uses source documents, executable tests or independently established task facts. The meter's own rating must not serve as the outcome, because that would reward agreement with itself.

Use at least two blinded subject-matter assessors where judgement is unavoidable. Adjudicate disagreements without seeing treatment assignment. Prevent assessment leakage through conspicuous meter text by removing review reports from the final-output packet. Verify that this removal does not hide part of the actual deliverable.

For learned skills, collect a baseline task, an immediate test and a delayed transfer task seven days later. The delayed interval is a protocol choice. Use new problems that require the same principle without copying the reviewed example. Measure concepts and error detection as well as completion.

### 5.3 Secondary outcomes and adverse effects

Measure the proportion of seeded consequential errors detected, false-positive warnings, recipient repair time, time to final output, comprehension of the meter, confidence before and after review, and uptake of suggested repairs. In the creative category, assess utility and variety separately. In mechanical tasks, check exact fidelity and wasted review effort.

Record warning fatigue, unnecessary rejection of correct AI advice, distress associated with the label, inaccessible exercises, privacy incidents and attempts to game the score. Self-reported helpfulness is secondary to task performance. A participant's satisfaction does not establish retained understanding; dissatisfaction does not establish that an intervention was useless.

## 6. Sample size and analysis plan

The confirmatory sample size is not fixed in this draft. Use a separate pilot to estimate outcome variability, assessor agreement and attrition. Set a smallest worthwhile performance difference and an acceptable time cost before inspecting confirmatory outcomes. Document who chose them; do not claim an expert consensus unless a panel is actually convened.

For a simple two-group contrast, an initial approximation is:

\[
n_{\mathrm{per\ group}} \approx \frac{2(z_{1-\alpha/2}+z_{1-\beta})^2\sigma^2}{\delta^2},
\]

where σ is the outcome standard deviation and δ the chosen meaningful difference. The final calculation must account for multiple contrasts, repeated tasks within participants, task clustering, planned strata and attrition. Simulate power under that design using frozen code and seeds. This formula is a planning aid, not a completed power analysis.

Analyse all randomised participants under intention to treat. Specify a model with treatment, baseline performance, task category and the predeclared stratification variables. Account for repeated tasks and assessor structure. Report effect sizes and intervals, not only p-values. Apply a stated familywise-error procedure to the primary contrast set; the planned default is Holm adjustment. Mark additional interactions exploratory.

Use the evidence-profile versus generic-review contrast for the procedure estimand. Use meter-plus-profile versus profile-only for the display estimand. Compare each with the ordinary-workflow condition as secondary contrasts. Do not describe a non-significant difference as proof of equivalence; an equivalence claim needs a separate justified margin and adequate precision.

For delayed outcomes, report attrition by condition, reasons where supplied and sensitivity to plausible missingness. Avoid replacing an absent test with a zero score. Report both complete-case and a predeclared missing-data analysis when its assumptions are defensible. Preserve unknown rubric ratings independently of missing study outcomes.

## 7. Sensitivity and independence checks

Recalculate the instrument under equal weights and a bounded set of alternate weights chosen before the holdout is opened. Report changes in band assignment and recommended action. Critical findings remain separate throughout. Examine whether two dimensions repeatedly count the same defect; test an ablation that removes one overlapping component.

Compare complete cases with partial records to see whether users mistake coverage for quality. Test whether a limited mechanical exclusion is applied consistently. Assess sensitivity to a one-anchor disagreement and to different rater backgrounds. Changes that alter the displayed action must be visible in the report.

Split development and evaluation by participant and task family. Near-duplicate prompts, repeated conversation exports and common answer templates must not cross the boundary. If model-generated ratings are studied, freeze model versions, prompts, tools and sampling settings, and compare against independently obtained human evidence ratings. A machine rating is an additional measurement method, not ground truth.

For history studies, preregister the sampling procedure, period and eligible task definition. Analyse systematically sampled episodes separately from incidents selected because a problem was already suspected. Long histories from one person do not create independent participant observations.

## 8. Ethics, access and reporting

Obtain informed consent and the required institutional review before recruiting. Explain exactly which conversations or files will be inspected. A skill installation grants no research consent. Participants should be able to withdraw according to the approved protocol, and employers must not receive individual scores for performance management.

Minimise collection of third-party information. Keep the linkage between participant identity and episode identifiers separately controlled. Publish schemas, code, aggregate results and permitted constructed examples. Release raw transcripts only with specific permission and a documented disclosure review; a pseudonym does not make a workplace conversation anonymous.

The model and instrument may be updated while the study runs. Record the versions used and treat material changes as protocol amendments. Maintain a dated deviation log, including failed runs and excluded tasks. Register the confirmatory protocol before its data are collected. No registry identifier should appear until the registration exists.

Report neutral and adverse results alongside positive ones. Retire the numeric meter if users repeatedly misinterpret it or if it worsens decisions relative to the same evidence profile. Retain a simpler checklist if it achieves similar results at lower cost. Any claim of benefit must identify the tasks, participants, model version, uncertainty and period tested.

## Declarations

**Data:** No participant dataset exists for this protocol. Included examples are constructed software and teaching cases.

**Ethics and registration:** Neither approval nor preregistration has been obtained for this draft. The requirements above describe work that must occur before recruitment.

**Funding and conflicts:** Project-specific declarations await author confirmation before scholarly submission. No endorsement by a cited institution is implied.

**AI assistance:** AI tools assisted research discovery, drafting and reference checking. The final investigator is responsible for the protocol, consent materials and any study execution.

**Overlap:** The conceptual methods paper defines the instrument; this document defines proposed evaluation. Publishing them together should disclose that relationship and avoid presenting planned research as completed findings.

## References

Sources S01–S17 use the same numbering as the companion methods paper. S18 and S19 support the reliability-analysis specification. These sources inform the proposed comparisons, outcomes and measurement decisions; they do not validate the new meter.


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

S18. McGraw, K. O. and Wong, S. P. (1996). Forming inferences about some intraclass correlation coefficients. *Psychological Methods*, 1(1), 30–46. [DOI](https://doi.org/10.1037/1082-989X.1.1.30). [Published correction](https://doi.org/10.1037/1082-989X.1.4.390).

S19. Hayes, A. F. and Krippendorff, K. (2007). Answering the Call for a Standard Reliability Measure for Coding Data. *Communication Methods and Measures*, 1(1), 77–89. [DOI](https://doi.org/10.1080/19312450709336664).
