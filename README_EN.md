# Research Presentation Builder Skill

A reusable Agent Skill for converting papers, working papers, empirical results, thesis materials, engineering validation records, and technical reports into clear research presentation structures.

This skill focuses on research narrative, slide logic, key messages, visual evidence, speaker notes, timing, and audience adaptation. It is not a generic PowerPoint beautifier.

## Why This Skill Exists

Researchers often have strong materials but struggle to turn them into presentations. They may paste too much text from a paper, overload slides with tables, hide the research question, or lose the connection between background, literature gap, method, results, contribution, and discussion.

The principle is simple: do not present the whole paper. Build a focused research story around the audience, the time limit, the research question, and the evidence.

## Target Users

- Master's and PhD students preparing group meeting presentations.
- Researchers preparing conference talks or working paper seminars.
- Students preparing thesis proposals, mid-term defenses, or final defenses.
- Empirical researchers presenting regression or causal inference results.
- Engineering researchers presenting validation reports.
- Industry researchers presenting project progress to internal or external stakeholders.
- Chinese-speaking researchers who need English research presentation structures and speaker notes.

## Supported Presentation Types

- Working paper presentation.
- Conference presentation.
- Thesis proposal presentation.
- Thesis defense presentation.
- Empirical results presentation.
- Literature review presentation.
- Engineering research or validation presentation.
- Customer-facing technical presentation.
- Group meeting progress update.
- Executive research summary.

## Features

- Slide-by-slide research presentation planning.
- Audience and time adaptation.
- Sentence-headline slide title guidance.
- Speaker notes and transition sentences.
- Suggested figures, tables, diagrams, screenshots, and backup slides.
- Research integrity warnings for missing data, unsupported claims, and causal overstatement.
- Deterministic checks for slide count, outline structure, slide density, title quality, and export format.
- Markdown, JSON, and CSV plan export.

## Installation

This repository stores the skill at:

```text
.agents/skills/research-presentation-builder/
```

### Codex

Codex can discover repo skills under `.agents/skills` and user skills under `$HOME/.agents/skills` according to the official Codex skills documentation.

Project-local use:

```powershell
git clone <this-repo-url>
cd research-presentation-builder-skill
codex
```

Global personal install:

```powershell
New-Item -ItemType Directory -Force "$HOME\.agents\skills" | Out-Null
Copy-Item -Recurse ".agents\skills\research-presentation-builder" "$HOME\.agents\skills\research-presentation-builder"
```

### Claude Code

Claude Code supports project skills in `.claude/skills/<skill-name>/SKILL.md` and personal skills in `~/.claude/skills/<skill-name>/SKILL.md`.

```powershell
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse ".agents\skills\research-presentation-builder" "$HOME\.claude\skills\research-presentation-builder"
```

Invoke it in Claude Code as:

```text
/research-presentation-builder Turn this paper summary into a 15-minute conference talk.
```

### OpenCode

OpenCode supports `.opencode/skills`, `~/.config/opencode/skills`, `.claude/skills`, `~/.claude/skills`, `.agents/skills`, and `~/.agents/skills`.

```powershell
New-Item -ItemType Directory -Force "$HOME\.config\opencode\skills" | Out-Null
Copy-Item -Recurse ".agents\skills\research-presentation-builder" "$HOME\.config\opencode\skills\research-presentation-builder"
```

### Cursor

Cursor uses persistent rules rather than this exact `SKILL.md` discovery model. To use the skill in Cursor, keep this repository in your project and create a project rule that points Cursor to the skill.

Recommended project rule content:

```markdown
---
description: Use for converting papers, research notes, empirical results, thesis materials, and engineering validation records into research presentation plans.
alwaysApply: false
---

When the user asks for a research presentation, read `.agents/skills/research-presentation-builder/SKILL.md` and follow that workflow. Use the references, assets, examples, and scripts in the same skill folder when relevant.
```

Place it using Cursor's current project-rule format, such as `.cursor/rules/research-presentation-builder/RULE.md` or the compatible `.cursor/rules/research-presentation-builder.mdc` format if your Cursor version uses MDC rules.

## Example Prompts

```text
Use $research-presentation-builder to convert this working paper summary into a 15-minute group meeting presentation. Audience: research supervisor and graduate students.
```

```text
Use $research-presentation-builder to build a 20-minute empirical results presentation. Avoid causal overclaiming and put full regression tables in backup.
```

```text
Use $research-presentation-builder to turn these engineering validation notes into a 10-minute customer-facing technical update.
```

## Example Output

```markdown
# Research Presentation Plan

## Presentation Overview
- Presentation type: Conference talk
- Audience: Mixed academic audience
- Time limit: 15 minutes
- Core message: AI-to-human transfer is associated with higher post-call application probability.
- Recommended slide count: 10-14

## Slide-by-Slide Plan
| Slide | Title | Objective | Key Message | Visual Suggestion | Time |
|---|---|---|---|---|---|
| 1 | AI-assisted telemarketing changes the first customer contact | Motivate the setting | AI changes both customer screening and agent work | Setting diagram | 1 min |
```

## Repository Structure

```text
.agents/skills/research-presentation-builder/
  SKILL.md
  agents/openai.yaml
  references/
  assets/
  scripts/
  examples/
tests/
.github/workflows/test.yml
```

## Deterministic Scripts

```powershell
python .agents\skills\research-presentation-builder\scripts\slide_count_planner.py --time 15 --type conference_talk --audience academic_experts
python .agents\skills\research-presentation-builder\scripts\outline_validator.py examples\working_paper_slide_plan.md
python .agents\skills\research-presentation-builder\scripts\slide_density_checker.py examples\working_paper_slide_plan.md
python .agents\skills\research-presentation-builder\scripts\title_quality_checker.py examples\working_paper_slide_plan.md
python .agents\skills\research-presentation-builder\scripts\deck_plan_exporter.py plan.json --to markdown --output plan.md
```

## Safety And Research Integrity

- No invented research claims.
- No invented data, models, coefficients, p-values, or sample sizes.
- No invented citations.
- No unsupported causal claims.
- Missing information must be flagged.
- Dense research details should be simplified transparently, not silently removed.

## Roadmap

- PPTX generation.
- LaTeX paper to slide outline conversion.
- PDF paper parsing.
- Figure extraction suggestions.
- Bilingual Chinese-English presentation mode.
- Thesis defense backup slide generator.
- Regression table to coefficient plot recommendation.
- Engineering MIL-to-slide converter.
- Export to PowerPoint, Keynote outline, and Markdown slides.

## References

- [Codex Agent Skills](https://developers.openai.com/codex/skills)
- [Claude Code Skills](https://code.claude.com/docs/en/skills)
- [OpenCode Agent Skills](https://opencode.ai/docs/skills/)
- [Cursor Rules](https://cursor.com/docs/rules)

## License

MIT License. See [LICENSE](LICENSE).

