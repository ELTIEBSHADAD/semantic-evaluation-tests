
"""Semantic hallucination evaluator using an NLI model."""

import math
from sentence_transformers import CrossEncoder


MODEL_NAME = "cross-encoder/nli-deberta-v3-base"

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

        raw_scores = self.model.predict([(evidence, claim)])
        logits = [float(score) for score in raw_scores[0]]

        # Convert model logits into normalized confidence scores.
        max_logit = max(logits)
        exp_scores = [
            math.exp(score - max_logit)
            for score in logits
        ]

        total = sum(exp_scores)

        probabilities = [
            score / total
            for score in exp_scores
        ]

        scores = {
            label: round(probability, 4)
            for label, probability in zip(
                NLI_LABELS,
                probabilities
            )
        }

        predicted_index = probabilities.index(max(probabilities))
        verdict = NLI_LABELS[predicted_index]

        return {
            "evidence": evidence,
            "claim": claim,
            "verdict": verdict,
            "confidence": round(
                probabilities[predicted_index], 4
            ),
            "scores": scores
        }
