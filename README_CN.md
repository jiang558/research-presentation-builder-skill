# Research Presentation Builder Skill

一个可复用的 Agent Skill，用于将论文、working paper、实证结果、学位论文材料、工程验证记录和技术报告转换为清晰的研究型汇报结构。

这个 skill 关注的是研究叙事、幻灯片逻辑、核心信息、视觉证据、演讲备注、时间分配和受众适配。它不是通用的 PowerPoint 美化工具。

## 为什么需要这个 Skill

很多研究者有扎实的论文、数据和技术材料，但在转换成汇报时容易出现这些问题：

- 直接复制论文段落，导致幻灯片文字过密。
- 回归表、文献列表或技术细节堆得太多。
- 没有突出研究问题、研究缺口和核心贡献。
- 背景、文献、方法、结果、贡献和讨论之间缺少清晰过渡。
- 对实证结果或工程状态做出超出证据的表达。

核心原则是：不要展示整篇论文，而是围绕受众、时间限制、研究问题和证据，构建一条聚焦的研究故事线。

## 目标用户

- 准备组会汇报的硕士生和博士生。
- 准备会议报告或 working paper seminar 的研究者。
- 准备开题、中期或毕业答辩的学生。
- 需要展示回归结果、因果推断或数据分析结果的实证研究者。
- 准备工程验证报告的工程研究者。
- 需要向内部或外部利益相关方汇报项目进展的行业研究者。
- 需要英文研究汇报结构和 speaker notes 的中文母语研究者。

## 支持的汇报类型

- Working paper presentation。
- Conference presentation。
- Thesis proposal presentation。
- Thesis defense presentation。
- Empirical results presentation。
- Literature review presentation。
- Engineering research / validation presentation。
- Customer-facing technical presentation。
- Group meeting progress update。
- Executive research summary。

## 核心功能

- 生成逐页 slide plan。
- 按受众和时间限制调整汇报结构。
- 给出句子型 slide title 建议。
- 生成 speaker notes 和转场句。
- 建议图、表、流程图、截图和 backup slides。
- 对缺失数据、无依据结论和因果过度表达给出风险提醒。
- 提供确定性脚本检查页数、结构、密度、标题质量和导出格式。
- 支持 Markdown、JSON 和 CSV 格式导出。

## 安装

本仓库中的 skill 位于：

```text
.agents/skills/research-presentation-builder/
```

### Codex

Codex 官方文档说明，Codex 可以识别仓库中的 `.agents/skills`，也可以识别用户目录中的 `$HOME/.agents/skills`。

项目内使用：

```powershell
git clone <this-repo-url>
cd research-presentation-builder-skill
codex
```

安装为个人全局 skill：

```powershell
New-Item -ItemType Directory -Force "$HOME\.agents\skills" | Out-Null
Copy-Item -Recurse ".agents\skills\research-presentation-builder" "$HOME\.agents\skills\research-presentation-builder"
```

### Claude Code

Claude Code 支持项目级 `.claude/skills/<skill-name>/SKILL.md` 和个人级 `~/.claude/skills/<skill-name>/SKILL.md`。

```powershell
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse ".agents\skills\research-presentation-builder" "$HOME\.claude\skills\research-presentation-builder"
```

在 Claude Code 中可以这样调用：

```text
/research-presentation-builder Turn this paper summary into a 15-minute conference talk.
```

### OpenCode

OpenCode 支持 `.opencode/skills`、`~/.config/opencode/skills`、`.claude/skills`、`~/.claude/skills`、`.agents/skills` 和 `~/.agents/skills`。

```powershell
New-Item -ItemType Directory -Force "$HOME\.config\opencode\skills" | Out-Null
Copy-Item -Recurse ".agents\skills\research-presentation-builder" "$HOME\.config\opencode\skills\research-presentation-builder"
```

### Cursor

Cursor 使用的是持续规则，而不是完全相同的 `SKILL.md` 发现机制。要在 Cursor 中使用这个 skill，建议把本仓库保留在项目中，并创建一个项目规则，让 Cursor 在相关任务中读取这个 skill。

推荐规则内容：

```markdown
---
description: Use for converting papers, research notes, empirical results, thesis materials, and engineering validation records into research presentation plans.
alwaysApply: false
---

When the user asks for a research presentation, read `.agents/skills/research-presentation-builder/SKILL.md` and follow that workflow. Use the references, assets, examples, and scripts in the same skill folder when relevant.
```

根据你的 Cursor 版本，把它放到当前项目规则格式中，例如 `.cursor/rules/research-presentation-builder/RULE.md`，或者兼容的 `.cursor/rules/research-presentation-builder.mdc`。

## 使用示例

```text
Use $research-presentation-builder to convert this working paper summary into a 15-minute group meeting presentation. Audience: research supervisor and graduate students.
```

```text
Use $research-presentation-builder to build a 20-minute empirical results presentation. Avoid causal overclaiming and put full regression tables in backup.
```

```text
Use $research-presentation-builder to turn these engineering validation notes into a 10-minute customer-facing technical update.
```

## 输出示例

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

## 仓库结构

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

## 确定性脚本

```powershell
python .agents\skills\research-presentation-builder\scripts\slide_count_planner.py --time 15 --type conference_talk --audience academic_experts
python .agents\skills\research-presentation-builder\scripts\outline_validator.py examples\working_paper_slide_plan.md
python .agents\skills\research-presentation-builder\scripts\slide_density_checker.py examples\working_paper_slide_plan.md
python .agents\skills\research-presentation-builder\scripts\title_quality_checker.py examples\working_paper_slide_plan.md
python .agents\skills\research-presentation-builder\scripts\deck_plan_exporter.py plan.json --to markdown --output plan.md
```

## 安全与研究诚信原则

- 不编造研究结论。
- 不编造数据、模型、系数、p 值或样本量。
- 不编造引用。
- 不做无依据的因果表达。
- 信息缺失时必须明确标注。
- 简化密集研究细节时要透明说明，不能静默删除关键技术内容。

## Roadmap

- PPTX 生成。
- LaTeX 论文到 slide outline 的转换。
- PDF 论文解析。
- 图表提取建议。
- 中英双语汇报模式。
- 答辩 backup slides 生成器。
- 回归表到 coefficient plot 的建议。
- Engineering MIL-to-slide converter。
- 导出到 PowerPoint、Keynote outline 和 Markdown slides。

## 参考资料

- [Codex Agent Skills](https://developers.openai.com/codex/skills)
- [Claude Code Skills](https://code.claude.com/docs/en/skills)
- [OpenCode Agent Skills](https://opencode.ai/docs/skills/)
- [Cursor Rules](https://cursor.com/docs/rules)

## License

MIT License. See [LICENSE](LICENSE).

