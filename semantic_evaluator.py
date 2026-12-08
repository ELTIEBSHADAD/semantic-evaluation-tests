
"""Semantic hallucination evaluator using an NLI model."""

from sentence_transformers import CrossEncoder 


MODEL_NAME = "cross-encoder/nli-deberta-v3-base"

# The model returns scores in this label order.
NLI_LABELS = [
    "contradicted",
    "supported",
    "not_verifiable"
]


class SemanticEvaluator:
    def __init__(self):
        self.model = CrossEncoder(MODEL_NAME)

    def evaluate(self, evidence: str, claim: str) -> dict:
        if not evidence.strip() or not claim.strip():
            raise ValueError("Evidence and claim cannot be empty.")

        # Evidence is the premise; claim is the hypothesis.
        scores = self.model.predict([(evidence, claim)])

        predicted_index = int(scores[0].argmax())
        verdict = NLI_LABELS[predicted_index]

        return {
            "evidence": evidence,
            "claim": claim,
            "verdict": verdict
        }


if __name__ == "__main__":
    evaluator = SemanticEvaluator()

    
if __name__ == "__main__":
    evaluator = SemanticEvaluator()

    test_cases = [
        {
            "evidence": "The company was founded in 2020.",
            "claim": "The company was established in 2020.",
            "expected": "supported"
        },
        {
            "evidence": "The company was founded in 2020.",
            "claim": "The company was founded in 2022.",
            "expected": "contradicted"
        },
        {
            "evidence": "The company was founded in 2020.",
            "claim": "The company employs 500 people.",
            "expected": "not_verifiable"
        }
    ]

    for i, test in enumerate(test_cases, start=1):
        result = evaluator.evaluate(
            test["evidence"],
            test["claim"]
        )

        print(f"\nTest {i}")
        print("Expected:", test["expected"])
        print("Predicted:", result["verdict"])
        print(
            "Correct:",
            result["verdict"] == test["expected"]
        )

