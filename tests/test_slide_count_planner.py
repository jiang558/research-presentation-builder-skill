import importlib.util
from pathlib import Path


def load_module(name: str):
    path = Path(__file__).parents[1] / ".agents" / "skills" / "research-presentation-builder" / "scripts" / f"{name}.py"
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def test_15_minute_conference_talk_range():
    planner = load_module("slide_count_planner")
    result = planner.plan_slide_count(15, "conference_talk")
    assert result.recommended_slide_count == "10-14"
    assert "results" in result.sections


def test_requested_content_too_large_warns():
    planner = load_module("slide_count_planner")
    result = planner.plan_slide_count(15, "conference_talk", requested_content_slides=26)
    assert any("exceeds" in warning for warning in result.warnings)

