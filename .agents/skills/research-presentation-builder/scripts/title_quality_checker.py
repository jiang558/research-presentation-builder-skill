"""Check whether slide titles are informative sentence headlines."""

from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from pathlib import Path


VAGUE_TITLES = {
    "introduction",
    "background",
    "motivation",
    "method",
    "methodology",
    "data",
    "results",
    "discussion",
    "conclusion",
    "literature review",
    "robustness",
}


def extract_titles(text: str) -> list[str]:
    titles = []
    for match in re.finditer(r"(?im)^#{1,3}\s+slide\s+\d+[:.\-\s]*(.+)$", text):
        titles.append(match.group(1).strip())
    if titles:
        return titles

    rows = [
        line.strip()
        for line in text.splitlines()
        if line.strip().startswith("|") and not re.match(r"^\|\s*-", line)
    ]
    if len(rows) > 1:
        header = [cell.strip().lower() for cell in rows[0].strip("|").split("|")]
        title_index = header.index("title") if "title" in header else 1
        for row in rows[1:]:
            cells = [cell.strip() for cell in row.strip("|").split("|")]
            if len(cells) > title_index:
                titles.append(cells[title_index])
    return titles


def check_titles(text: str) -> dict[str, object]:
    titles = extract_titles(text)
    counts = Counter(title.lower() for title in titles)
    weak = []
    for index, title in enumerate(titles, start=1):
        normalized = re.sub(r"\s+", " ", title.strip().lower())
        warnings: list[str] = []
        if normalized in VAGUE_TITLES:
            warnings.append("Vague topic label; use a sentence headline with a claim.")
        if len(title.split()) > 18:
            warnings.append("Title may be too long.")
        if len(title.split()) <= 2:
            warnings.append("Title is likely too generic.")
        if counts[normalized] > 1:
            warnings.append("Repeated title.")
        if not re.search(r"\b(is|are|shows|suggests|increases|reduces|changes|requires|helps|links|explains|supports|fails|needs)\b", normalized) and len(title.split()) < 8:
            warnings.append("Title may lack a clear message.")
        if warnings:
            weak.append({"slide": index, "title": title, "warnings": warnings, "suggestion": suggest_title(title)})
    return {"title_count": len(titles), "weak_titles": weak, "pass": not weak}


def suggest_title(title: str) -> str:
    normalized = title.strip().lower()
    if normalized in {"results", "regression results"}:
        return "Main estimates show the direction and strength of the focal relationship"
    if normalized in {"method", "methodology"}:
        return "The research design links the question to observable evidence"
    if normalized in {"background", "introduction", "motivation"}:
        return "The setting creates a clear research problem"
    if normalized in {"conclusion", "discussion"}:
        return "The findings answer the opening question and define the next step"
    return "Rewrite as a sentence headline that states the slide's main message"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    args = parser.parse_args()
    print(json.dumps(check_titles(args.plan.read_text(encoding="utf-8")), indent=2))


if __name__ == "__main__":
    main()

