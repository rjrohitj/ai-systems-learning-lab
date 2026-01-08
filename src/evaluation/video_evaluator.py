#video_evaluator.py

from src.evaluation.base import BaseEvaluator
from src.evaluation.result import EvaluationResult, EvaluationStatus


class SimpleVideoMetadataEvaluator(BaseEvaluator):
    """
    Simple, deterministic evaluator for video metadata enrichment.

    This evaluator applies conservative rules to decide whether
    enriched metadata is safe to ship.
    """

    def evaluate(self, item, enriched_output) -> EvaluationResult:
        reasons = []

        # Rule 0: Input content must be meaningful
        title = item.get("title", "").strip()
        description = item.get("description", "").strip()

        if not title or not description:
            reasons.append("Empty or missing title/description reduces enrichment reliability")


        # Rule 1: Enriched output must be a dictionary
        if not isinstance(enriched_output, dict):
            return EvaluationResult(
                status=EvaluationStatus.FAIL,
                reasons=["Enriched output is not a dictionary"],
            )

        # Rule 2: Topics must exist and be a list
        topics = enriched_output.get("topics")
        if not isinstance(topics, list):
            reasons.append("Missing or invalid 'topics' field")

        # Rule 3: Content type must exist and be a string
        content_type = enriched_output.get("content_type")
        if not isinstance(content_type, str):
            reasons.append("Missing or invalid 'content_type' field")

        # Rule 4: Safety flags, if present, must be a list
        safety_flags = enriched_output.get("safety_flags")
        if safety_flags is not None and not isinstance(safety_flags, list):
            reasons.append("Invalid 'safety_flags' field")

        # Rule 5: Keyword presence (soft signal)
        content_signals = enriched_output.get("content_signals", {})
        keyword_counts = content_signals.get("keyword_counts", {})

        if isinstance(keyword_counts, dict) and keyword_counts:
            detected = ", ".join(keyword_counts.keys())
            reasons.append(
                f"Detected keywords indicating potential issue: {detected}"
            )
        
        # Rule 6: Question presence (soft signal)
        has_question = content_signals.get("has_question")

        if has_question is True:
            reasons.append(
                "Content appears to be a question and may require special handling"
            )

        # Decide outcome
        if reasons:
            return EvaluationResult(
                status=EvaluationStatus.FLAG,
                reasons=reasons,
            )
        
        # Explicit PASS assertion: no known risk signals
        content_signals = enriched_output.get("content_signals", {})
        has_question = content_signals.get("has_question", False)
        keyword_counts = content_signals.get("keyword_counts", {})

        if has_question or keyword_counts:
            return EvaluationResult(
                status=EvaluationStatus.FLAG,
                reasons=[
                    "Explicit PASS check failed: risk signals present but not previously flagged"
                ],
            )


        return EvaluationResult(
            status=EvaluationStatus.PASS,
            reasons=["Enriched metadata passed basic evaluation"],
        )
