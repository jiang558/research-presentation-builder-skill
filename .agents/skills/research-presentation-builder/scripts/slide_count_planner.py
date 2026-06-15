"""Estimate slide count and section allocation for research presentations."""

from __future__ import annotations

import argparse
import json


RANGES = [
    (3, (2, 4)),
    (5, (4, 6)),
    (10, (8, 10)),
    (15, (10, 14)),
    (20, (14, 18)),
    (30, (20, 25)),
    (45, (25, 35)),
    (60, (35, 45)),
]


SECTION_PROFILES = {
    "conference_talk": {
        "motivation": 0.15,
        "research_question": 0.10,
        "data_method": 0.25,
        "results": 0.30,
        "contribution": 0.20,
    },
    "working_paper": {
        "motivation": 0.15,
        "research_question": 0.10,
        "literature_gap": 0.15,
        "data_method": 0.25,
        "results": 0.25,
        "next_steps": 0.10,
    },
    "thesis_proposal": {
        "background_gap": 0.25,
        "questions_theory": 0.20,
        "data_method": 0.25,
        "contribution": 0.15,
        "timeline_risk": 0.15,
    },
    "thesis_defense": {
        "background_question": 0.15,
        "literature_theory": 0.15,
        "design_method": 0.20,
        "findings": 0.30,
        "contribution_limits": 0.20,
    },
    "empirical_results": {
        "question_variables": 0.15,
        "data_identification": 0.20,
        "baseline_results": 0.30,
        "mechanism_heterogeneity": 0.20,
        "robustness_interpretation": 0.15,
    },
    "engineering_validation": {
        "objective_condition": 0.15,
        "status_evidence": 0.25,
        "issues_causes": 0.25,
        "countermeasures": 0.20,
        "risk_next_action": 0.15,
    },
    "customer_technical_update": {
        "meeting_objective": 0.10,
        "progress_confirmed_items": 0.25,
        "open_issues_risk": 0.30,
        "proposed_actions": 0.20,
        "alignment_next_milestone": 0.15,
    },
}


class SlidePlan:
    def __init__(
        self,
        time_limit_minutes: int,
        presentation_type: str,
        audience: str,
        complexity: str,
        recommended_slide_count: str,
        sections: dict[str, int],
        warnings: list[str],
    ) -> None:
        self.time_limit_minutes = time_limit_minutes
        self.presentation_type = presentation_type
        self.audience = audience
        self.complexity = complexity
        self.recommended_slide_count = recommended_slide_count
        self.sections = sections
        self.warnings = warnings

    def to_dict(self) -> dict[str, object]:
        return {
            "time_limit_minutes": self.time_limit_minutes,
            "presentation_type": self.presentation_type,
            "audience": self.audience,
            "complexity": self.complexity,
            "recommended_slide_count": self.recommended_slide_count,
            "sections": self.sections,
            "warnings": self.warnings,
        }


def _base_range(minutes: int) -> tuple[int, int]:
    for cutoff, slide_range in RANGES:
        if minutes <= cutoff:
            return slide_range
    extra = max(0, minutes - 60)
    return (35 + extra // 2, 45 + extra)


def _adjust_range(
    slide_range: tuple[int, int], audience: str, complexity: str
) -> tuple[int, int]:
    low, high = slide_range
    if complexity == "high":
        low += 1
        high += 2
    elif complexity == "low":
        low = max(1, low - 1)
        high = max(low, high - 2)

    if audience in {"customer", "business_stakeholders", "executive"}:
        high = max(low, high - 2)
    return low, high


def _allocate_sections(presentation_type: str, slide_total: int) -> dict[str, int]:
    profile = SECTION_PROFILES.get(
        presentation_type,
        {
            "motivation": 0.18,
            "question_objective": 0.12,
            "approach": 0.25,
            "evidence": 0.30,
            "takeaway_next_step": 0.15,
        },
    )
    allocation = {
        section: max(1, round(slide_total * share))
        for section, share in profile.items()
    }
    delta = slide_total - sum(allocation.values())
    if delta:
        largest = max(allocation, key=allocation.get)
        allocation[largest] = max(1, allocation[largest] + delta)
    return allocation


def plan_slide_count(
    time_limit_minutes: int,
    presentation_type: str,
    audience: str = "mixed_academic",
    complexity: str = "medium",
    requested_content_slides: int | None = None,
) -> SlidePlan:
    if time_limit_minutes <= 0:
        raise ValueError("time_limit_minutes must be positive")
    if complexity not in {"low", "medium", "high"}:
        raise ValueError("complexity must be low, medium, or high")

    low, high = _adjust_range(_base_range(time_limit_minutes), audience, complexity)
    midpoint = round((low + high) / 2)
    sections = _allocate_sections(presentation_type, midpoint)
    warnings: list[str] = []

    if requested_content_slides and requested_content_slides > high:
        warnings.append(
            f"Requested {requested_content_slides} content slides exceeds the recommended upper bound of {high}; move detail to backup."
        )
    if time_limit_minutes <= 10:
        warnings.append("Use only the central narrative; move literature, robustness, and full tables to backup.")
    if presentation_type == "empirical_results":
        warnings.append("Avoid full regression table dumps in the main deck.")
    if audience in {"customer", "business_stakeholders", "executive"}:
        warnings.append("Use status, risk, action, and decision language; reduce technical detail.")

    return SlidePlan(
        time_limit_minutes=time_limit_minutes,
        presentation_type=presentation_type,
        audience=audience,
        complexity=complexity,
        recommended_slide_count=f"{low}-{high}",
        sections=sections,
        warnings=warnings,
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--time", type=int, required=True, help="Time limit in minutes")
    parser.add_argument("--type", default="conference_talk", help="Presentation type")
    parser.add_argument("--audience", default="mixed_academic", help="Audience type")
    parser.add_argument("--complexity", default="medium", choices=["low", "medium", "high"])
    parser.add_argument("--requested-content-slides", type=int, default=None)
    args = parser.parse_args()

    result = plan_slide_count(
        args.time,
        args.type,
        args.audience,
        args.complexity,
        args.requested_content_slides,
    )
    print(json.dumps(result.to_dict(), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
