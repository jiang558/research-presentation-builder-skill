import importlib.util
from pathlib import Path


def load_checker():
    path = Path(__file__).parents[1] / ".agents" / "skills" / "research-presentation-builder" / "scripts" / "title_quality_checker.py"
    spec = importlib.util.spec_from_file_location("title_quality_checker", path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def test_results_title_is_weak():
    checker = load_checker()
    result = checker.check_titles("## Slide 1: Results\nContent")
    assert not result["pass"]
    assert result["weak_titles"][0]["title"] == "Results"


def test_sentence_headline_passes():
    checker = load_checker()
    result = checker.check_titles("## Slide 1: AI-to-human transfer is associated with higher application probability\nContent")
    assert result["pass"]

