"""Detect overly dense slides in a markdown slide plan."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


def _split_slides(text: str) -> list[tuple[str, str]]:
    heading_pattern = re.compile(r"(?im)^#{1,3}\s+slide\s+(\d+)[:.\-\s]*(.*)$")
    matches = list(heading_pattern.finditer(text))
    if matches:
        slides: list[tuple[str, str]] = []
        for index, match in enumerate(matches):
            start = match.end()
            end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
            title = match.group(2).strip() or f"Slide {match.group(1)}"
            slides.append((title, text[start:end].strip()))
        return slides

    rows = [
        line.strip()
        for line in text.splitlines()
        if line.strip().startswith("|") and not re.match(r"^\|\s*-", line)
    ]
    if len(rows) > 1:
        slides = []
        for row in rows[1:]:
            cells = [cell.strip() for cell in row.strip("|").split("|")]
            title = cells[1] if len(cells) > 1 else "Untitled"
            slides.append((title, " ".join(cells)))
        return slides
    return [("Document", text)]


def check_density(text: str, max_words: int = 120, max_bullets: int = 5) -> dict[str, object]:
    results = []
    for index, (title, body) in enumerate(_split_slides(text), start=1):
        words = re.findall(r"\b[\w'-]+\b", body)
        bullets = len(re.findall(r"(?m)^\s*[-*+]\s+", body))
        table_rows = len(re.findall(r"(?m)^\s*\|", body))
        warnings: list[str] = []
        if len(words) > max_words:
            warnings.append(f"Slide has {len(words)} words; consider reducing text.")
        if bullets > max_bullets:
            warnings.append(f"Slide has {bullets} bullets; aim for {max_bullets} or fewer.")
        if table_rows > 5:
            warnings.append("Slide appears table-heavy; consider moving detail to backup.")
        if len(title.split()) > 16:
            warnings.append("Title may be too long for a slide headline.")
        score = len(words) + bullets * 12 + table_rows * 8
        results.append(
            {
                "slide": index,
                "title": title,
                "word_count": len(words),
                "bullet_count": bullets,
                "table_row_count": table_rows,
                "density_score": score,
                "warnings": warnings,
            }
        )
    return {
        "slide_count": len(results),
        "problem_slides": [item for item in results if item["warnings"]],
        "slides": results,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("--max-words", type=int, default=120)
    parser.add_argument("--max-bullets", type=int, default=5)
    args = parser.parse_args()
    text = args.plan.read_text(encoding="utf-8")
    print(json.dumps(check_density(text, args.max_words, args.max_bullets), indent=2))


if __name__ == "__main__":
    main()

