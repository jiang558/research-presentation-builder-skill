import importlib.util
from pathlib import Path


def load_checker():
    path = Path(__file__).parents[1] / ".agents" / "skills" / "research-presentation-builder" / "scripts" / "slide_density_checker.py"
    spec = importlib.util.spec_from_file_location("slide_density_checker", path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def test_dense_slide_is_flagged():
    checker = load_checker()
    bullets = "\n".join(f"- bullet {i}" for i in range(12))
    text = f"## Slide 1: Dense result slide\n{bullets}\n" + ("word " * 180)
    result = checker.check_density(text)
    assert result["problem_slides"]
    assert result["problem_slides"][0]["bullet_count"] == 12

