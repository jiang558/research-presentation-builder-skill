---
name: research-presentation-builder
description: Use this skill when the user asks to convert a paper, working paper, research note, empirical result, literature review, thesis chapter, meeting minutes, engineering validation report, or project summary into a research presentation outline, slide structure, speaker notes, conference talk plan, thesis defense deck plan, group meeting slides, or customer-facing technical presentation. This skill focuses on research narrative, slide logic, key messages, visual evidence, and audience-aware presentation structure. Do not use it for casual slides, marketing decks, sales pitches, or generic graphic design unless research or technical communication is central.
---

# Research Presentation Builder

## Purpose

Transform dense research or technical material into a clear, structured, audience-aware presentation plan.

Core principle: do not present the whole paper. Build a focused research story around the audience, the time limit, the research question, and the evidence.

## Use This Skill For

- Working paper presentations.
- Conference talks.
- Thesis proposal or defense presentations.
- Group meeting research updates.
- Empirical result presentations.
- Literature review presentations.
- Engineering validation presentations.
- Customer-facing technical research updates.
- Speaker note generation.
- Presentation outline review.

## Do Not Use This Skill For

- Casual slides, marketing decks, sales pitches, or pure graphic design.
- Unsupported content generation.
- Fabricating research results, citations, p-values, sample sizes, coefficients, model names, owner names, completion dates, or customer decisions.
- Turning weak evidence into strong causal claims.
- Copying paper sections into slides without adapting them for presentation.

## Input Types

Accept papers, abstracts, research notes, thesis chapters, regression result paragraphs, literature notes, meeting minutes, engineering issue logs, validation records, customer update notes, or rough slide outlines.

If the input is incomplete, flag the gap instead of guessing:

```text
[Missing information: data source not provided]
[Please verify: identification strategy unclear]
```

## Default Workflow

1. Identify the presentation type and mode.
2. Identify the target audience and decision context.
3. Identify the time limit and Q&A expectations.
4. Extract the central research question or technical objective.
5. Extract the core narrative arc.
6. Select an appropriate deck structure.
7. Estimate slide count and section allocation.
8. Build a slide-by-slide plan.
9. Assign one key message per slide.
10. Suggest visual evidence for each slide.
11. Generate speaker notes and transition sentences.
12. Add backup slides when details are useful but too dense for the main talk.
13. Add risk warnings and missing-information flags.
14. Run deterministic checks when a plan is long, technical, or intended for delivery.

## Presentation Modes

Read `assets/presentation_modes.yml` when the user names a mode or when mode selection is ambiguous.

Common modes:

- `working_paper`: seminar or group-meeting research presentation.
- `conference_talk`: concise academic talk, usually 8-20 minutes.
- `thesis_proposal`: proposal defense with gap, question, theory, plan, and risks.
- `thesis_defense`: final defense with design, findings, contribution, limits, and Q&A backup.
- `empirical_results`: regression, causal inference, quantitative analysis, or data findings.
- `literature_review`: synthesized literature streams and gap.
- `engineering_validation`: technical validation, root cause, countermeasure, risk, and next action.
- `customer_technical_update`: customer-facing status, issue, risk, alignment, and next milestone.
- `group_meeting`: research or project progress update.
- `executive_summary`: short high-level summary for non-technical stakeholders.

## Output Formats

Default output:

```markdown
# Research Presentation Plan

## Presentation Overview
- Presentation type:
- Audience:
- Time limit:
- Core research question / technical objective:
- Core message:
- Recommended slide count:
- Narrative logic:

## Slide-by-Slide Plan
| Slide | Title | Objective | Key Message | Suggested Content | Visual Suggestion | Speaker Notes | Time |
|---|---|---|---|---|---|---|---|

## Backup Slides
| Slide | Purpose | Suggested Content |
|---|---|---|

## Quality Warnings
- ...
```

Use `assets/slide_plan_template.md`, `assets/research_storyboard_template.md`, `assets/speaker_notes_template.md`, and `assets/deck_quality_checklist.md` when the user asks for reusable templates.

## Slide Planning Rules

- Use sentence headlines when possible.
- Give each slide one main idea.
- Prefer one visual anchor plus short supporting bullets.
- Add a transition sentence from each major section to the next.
- Move dense tables, robustness details, literature lists, and technical appendices to backup when time is limited.
- Do not recommend unsupported visualizations.
- Explain simplifications when technical detail is removed.

Weak title:

```text
Regression Results
```

Better title:

```text
AI-to-human transfer is associated with higher post-call application probability
```

## Time Rules

Use `scripts/slide_count_planner.py` for deterministic slide count guidance.

Default slide count:

- 3 minutes: 2-4 slides.
- 5 minutes: 4-6 slides.
- 10 minutes: 8-10 slides.
- 15 minutes: 10-14 slides.
- 20 minutes: 14-18 slides.
- 30 minutes: 20-25 slides.
- 45 minutes: 25-35 slides.
- 60 minutes: 35-45 slides.

Adjust for audience expertise, research complexity, and Q&A time.

## Audience Rules

- Academic experts: emphasize theory, identification, method, evidence, and contribution.
- Mixed academic audiences: reduce jargon, explain setting, and use intuitive visuals.
- Thesis committees: show research gap, design logic, feasibility, contributions, limitations, and backup detail.
- Engineering audiences: emphasize problem, current status, test condition, risk, countermeasure, owner, and next step.
- Customer-facing audiences: use concise, neutral, non-defensive language; separate confirmed facts from open issues and required alignment.

For detailed adaptation guidance, read `references/audience_and_time_adaptation_guide.md`.

## Empirical Result Rules

When presenting regression or quantitative results:

- Do not paste a full table unless necessary.
- Highlight the key coefficient or comparison.
- Explain the dependent variable and treatment/main independent variable.
- Mention controls, fixed effects, and sample only when relevant to interpretation.
- Use cautious causal wording unless the design supports causality.
- Suggest coefficient plots, marginal effect plots, simplified tables, bar charts, line charts, timelines, or event-study plots as appropriate.
- Move full regression tables and specification details to backup.

For result-type-specific guidance, read `references/empirical_results_presentation_guide.md`.

## Engineering Presentation Rules

When presenting engineering validation:

- Separate temporary countermeasures from long-term solutions.
- Distinguish confirmed causes from suspected causes.
- State current status, risk, impact, owner, and next action.
- Avoid informal, emotional, defensive, or blame-oriented language.
- For customer-facing slides, ask for alignment only where a decision is actually needed.

For detailed structures, read `references/engineering_presentation_guide.md`.

## Safety And Integrity Rules

- No invented research claims.
- No invented data, models, coefficients, p-values, sample sizes, technical test results, or customer decisions.
- No invented citations.
- No unsupported causal claims.
- Missing information must be flagged.
- Dense research details should be simplified transparently, not silently removed.
- Limitations should be acknowledged rather than hidden.

## Deterministic Checks

Use scripts when the presentation is long, technical, or close to delivery:

- `scripts/slide_count_planner.py`: estimate slide count and section allocation.
- `scripts/outline_validator.py`: check narrative structure and missing sections.
- `scripts/slide_density_checker.py`: detect dense slides, too many bullets, and overly long notes.
- `scripts/title_quality_checker.py`: detect vague or repeated slide titles.
- `scripts/deck_plan_exporter.py`: convert structured slide plans among JSON, Markdown, and CSV.

These scripts do not replace judgment. They provide evidence for review and iteration.

## Reference Guides

- `references/research_presentation_principles.md`: core presentation principles.
- `references/academic_slide_structure_guide.md`: standard academic deck structures.
- `references/empirical_results_presentation_guide.md`: quantitative result presentation guidance.
- `references/engineering_presentation_guide.md`: engineering and customer update structures.
- `references/audience_and_time_adaptation_guide.md`: audience and time adaptation.
- `references/slide_design_quality_guide.md`: communication-focused slide quality.
- `references/speaker_notes_guide.md`: speaker note generation.
- `references/anti_bad_slide_patterns.md`: common bad slide patterns and fixes.

## Examples

Load examples from `examples/` when the user asks for demonstrations or when a similar mode is needed:

- `working_paper_input.md` and `working_paper_slide_plan.md`
- `regression_results_input.md` and `regression_results_slide_plan.md`
- `thesis_proposal_input.md` and `thesis_proposal_slide_plan.md`
- `engineering_validation_input.md` and `engineering_validation_slide_plan.md`
- `customer_update_input.md` and `customer_update_slide_plan.md`
