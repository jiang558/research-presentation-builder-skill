"""Export structured slide plans between JSON, Markdown, and CSV."""

from __future__ import annotations

import argparse
import csv
import json
from io import StringIO
from pathlib import Path
from typing import Any


FIELDS = [
    "slide",
    "title",
    "objective",
    "key_message",
    "suggested_content",
    "visual_suggestion",
    "speaker_notes",
    "time",
]


def load_plan(path: Path) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, list):
        return {"slides": data}
    if not isinstance(data, dict):
        raise ValueError("Plan JSON must be an object or a slide list")
    return data


def export_markdown(plan: dict[str, Any]) -> str:
    overview = plan.get("overview", {})
    slides = plan.get("slides", [])
    backups = plan.get("backup_slides", [])
    warnings = plan.get("warnings", [])

    lines = ["# Research Presentation Plan", "", "## Presentation Overview"]
    if isinstance(overview, dict):
        for key, value in overview.items():
            label = key.replace("_", " ").title()
            lines.append(f"- {label}: {value}")
    lines.extend(["", "## Slide-by-Slide Plan", ""])
    lines.append("| Slide | Title | Objective | Key Message | Suggested Content | Visual Suggestion | Speaker Notes | Time |")
    lines.append("|---|---|---|---|---|---|---|---|")
    for slide in slides:
        lines.append("| " + " | ".join(_cell(slide.get(field, "")) for field in FIELDS) + " |")

    if backups:
        lines.extend(["", "## Backup Slides", "", "| Slide | Purpose | Suggested Content |", "|---|---|---|"])
        for slide in backups:
            lines.append(
                f"| {_cell(slide.get('slide', ''))} | {_cell(slide.get('purpose', ''))} | {_cell(slide.get('suggested_content', ''))} |"
            )

    if warnings:
        lines.extend(["", "## Quality Warnings"])
        for warning in warnings:
            lines.append(f"- {warning}")
    return "\n".join(lines) + "\n"


def export_csv(plan: dict[str, Any]) -> str:
    output = StringIO()
    writer = csv.DictWriter(output, fieldnames=FIELDS, extrasaction="ignore")
    writer.writeheader()
    for slide in plan.get("slides", []):
        writer.writerow({field: slide.get(field, "") for field in FIELDS})
    return output.getvalue()


def export_json(plan: dict[str, Any]) -> str:
    return json.dumps(plan, indent=2, ensure_ascii=False) + "\n"


def _cell(value: Any) -> str:
    return str(value).replace("|", "\\|").replace("\n", "<br>").strip()


def export_plan(plan: dict[str, Any], target: str) -> str:
    if target == "markdown":
        return export_markdown(plan)
    if target == "csv":
        return export_csv(plan)
    if target == "json":
        return export_json(plan)
    raise ValueError(f"Unsupported export target: {target}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("--to", choices=["markdown", "csv", "json"], default="markdown")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    rendered = export_plan(load_plan(args.plan), args.to)
    if args.output:
        args.output.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")


if __name__ == "__main__":
    main()

