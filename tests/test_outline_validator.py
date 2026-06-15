import importlib.util
from pathlib import Path


def load_validator():
    path = Path(__file__).parents[1] / ".agents" / "skills" / "research-presentation-builder" / "scripts" / "outline_validator.py"
    spec = importlib.util.spec_from_file_location("outline_validator", path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def test_missing_research_question_is_flagged():
    validator = load_validator()
    text = """
    # Plan
    ## Slide 1: Background
    ## Slide 2: Data and method
    ## Slide 3: Results
    ## Slide 4: Conclusion
    """
    result = validator.validate_outline_text(text)
    assert "question" in result["missing_sections"]


def test_results_before_method_warns():
    validator = load_validator()
    text = """
    ## Slide 1: Title
    ## Slide 2: Research question
    ## Slide 3: Motivation
    ## Slide 4: Main results
    ## Slide 5: Method
    ## Slide 6: Conclusion
    """
    result = validator.validate_outline_text(text)
    assert any("Results appear before method" in warning for warning in result["structural_warnings"])

