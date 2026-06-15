"""Validate narrative structure in a research slide outline."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


SECTION_PATTERNS = {
    "title": re.compile(r"\b(title|opening|hook)\b", re.I),
    "question": re.compile(r"\b(research question|question|objective|technical objective)\b", re.I),
    "motivation": re.compile(r"\b(motivation|background|why it matters|problem|setting)\b", re.I),
    "method": re.compile(r"\b(method|approach|design|identification|validation|data)\b", re.I),
    "results": re.compile(r"\b(results?|findings?|evidence|status|validation results?)\b", re.I),
    "conclusion": re.compile(r"\b(conclusion|takeaway|contribution|next step|future|alignment)\b", re.I),
    "backup": re.compile(r"\b(backup|appendix|q&a)\b", re.I),
}


def _slide_blocks(text: str) -> list[str]:
    heading_pattern = re.compile(r"(?im)^\s*#{1,3}\s+slide\s+\d+[:.\-\s]*(.*)$")
    matches = list(heading_pattern.finditer(text))
    if matches:
        blocks = []
        for index, match in enumerate(matches):
            end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
            title = match.group(1).strip()
            body = text[match.end() : end].strip()
            blocks.append(f"{title}\n{body}".strip())
        return [block for block in blocks if block]

    table_rows = [
        line.strip()
        for line in text.splitlines()
        if line.strip().startswith("|") and not re.match(r"^\|\s*-", line)
    ]
    if len(table_rows) > 1:
        return table_rows[1:]
    return [text]


def validate_outline_text(text: str) -> dict[str, object]:
    normalized = text.lower()
    present = {
        name: bool(pattern.search(normalized))
        for name, pattern in SECTION_PATTERNS.items()
    }
    required = ["title", "question", "motivation", "method", "results", "conclusion"]
    missing = [name for name in required if not present[name]]

    warnings: list[str] = []
    slide_sections = _section_sequence(_slide_blocks(text))
    result_index = _first_section_index(slide_sections, "results")
    method_index = _first_section_index(slide_sections, "method")
    motivation_index = _first_section_index(slide_sections, "motivation")
    if result_index is not None and method_index is not None and result_index < method_index:
        warnings.append("Results appear before method or approach is introduced.")
    if result_index is not None and motivation_index is not None and result_index < motivation_index:
        warnings.append("Results appear before motivation or setting is introduced.")

    slide_count = len(_slide_blocks(text))
    literature_mentions = len(re.findall(r"\b(literature|prior work|paper|study)\b", normalized))
    if slide_count <= 10 and literature_mentions >= 8:
        warnings.append("Short outline may contain too much literature detail.")
    if not present["backup"] and ("robustness" in normalized or "appendix" in normalized):
        warnings.append("Technical detail is present but no backup section is detected.")

    return {
        "pass": not missing and not warnings,
        "slide_count_detected": slide_count,
        "missing_sections": missing,
        "structural_warnings": warnings,
        "detected_sections": present,
    }


def _section_sequence(slides: list[str]) -> list[set[str]]:
    sequence: list[set[str]] = []
    for slide in slides:
        lowered = slide.lower()
        sequence.append(
            {
                name
                for name, pattern in SECTION_PATTERNS.items()
                if pattern.search(lowered)
            }
        )
    return sequence


def _first_section_index(sequence: list[set[str]], section: str) -> int | None:
    for index, sections in enumerate(sequence):
        if section in sections:
            return index
    return None


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("outline", type=Path)
    args = parser.parse_args()
    print(json.dumps(validate_outline_text(args.outline.read_text(encoding="utf-8")), indent=2))


if __name__ == "__main__":
    main()
