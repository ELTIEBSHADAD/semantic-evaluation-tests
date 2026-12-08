
import pytest
from semantic_evaluator import SemanticEvaluator


@pytest.fixture(scope="module")
def evaluator():
    return SemanticEvaluator()


@pytest.mark.parametrize(
    "evidence, claim, expected",
    [
        (
            "The company was founded in 2020.",
            "The company was established in 2020.",
            "supported"
        ),
        (
            "The company was founded in 2020.",
            "The company was founded in 2022.",
            "contradicted"
        ),
        (
            "The company was founded in 2020.",
            "The company employs 500 people.",
            "not_verifiable"
        )
    ]
)
def test_semantic_evaluation(
    evaluator, evidence, claim, expected
):
    result = evaluator.evaluate(evidence, claim)

    assert result["verdict"] == expected


def test_empty_evidence(evaluator):
    with pytest.raises(ValueError):
        evaluator.evaluate("", "The company was founded in 2020.")
