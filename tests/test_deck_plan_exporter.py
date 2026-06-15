import importlib.util
import json
from pathlib import Path


def load_exporter():
    path = Path(__file__).parents[1] / ".agents" / "skills" / "research-presentation-builder" / "scripts" / "deck_plan_exporter.py"
    spec = importlib.util.spec_from_file_location("deck_plan_exporter", path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def sample_plan():
    return {
        "overview": {"presentation_type": "Conference talk", "time_limit": "15 minutes"},
        "slides": [
            {
                "slide": 1,
                "title": "AI-to-human transfer is associated with higher application probability",
                "objective": "Present main result",
                "key_message": "The focal coefficient is positive.",
                "suggested_content": "Main coefficient",
                "visual_suggestion": "Coefficient plot",
                "speaker_notes": "Focus on the focal coefficient.",
                "time": "2 min",
            }
        ],
        "warnings": ["Use cautious causal wording."],
    }


def test_export_markdown_contains_slide_title():
    exporter = load_exporter()
    rendered = exporter.export_plan(sample_plan(), "markdown")
    assert "# Research Presentation Plan" in rendered
    assert "AI-to-human transfer" in rendered


def test_export_csv_has_header():
    exporter = load_exporter()
    rendered = exporter.export_plan(sample_plan(), "csv")
    assert "slide,title,objective" in rendered


def test_export_json_round_trips():
    exporter = load_exporter()
    rendered = exporter.export_plan(sample_plan(), "json")
    assert json.loads(rendered)["overview"]["presentation_type"] == "Conference talk"

