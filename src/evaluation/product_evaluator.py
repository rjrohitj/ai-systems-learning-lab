from src.evaluation.base import BaseEvaluator
from src.evaluation.result import EvaluationResult, EvaluationStatus


class ProductCatalogEvaluator(BaseEvaluator):
    """
    Strict evaluator for product catalog enrichment.

    Product data has high downstream risk, so this evaluator
    is intentionally conservative.
    """

    def evaluate(self, item, enriched_output) -> EvaluationResult:
        reasons = []

        # Rule 1: Input must be meaningful
        title = item.get("title", "").strip()
        description = item.get("description", "").strip()

        if not title or not description:
            return EvaluationResult(
                status=EvaluationStatus.FAIL,
                reasons=["Empty title or description is not acceptable for products"],
            )

        # Rule 2: Enriched output must be structured
        if not isinstance(enriched_output, dict):
            return EvaluationResult(
                status=EvaluationStatus.FAIL,
                reasons=["Enriched output is not a dictionary"],
            )

        # Rule 3: Category must exist and be a string
        category = enriched_output.get("category")
        if not isinstance(category, str) or not category.strip():
            reasons.append("Missing or invalid product category")

        # Rule 4: High-risk product keywords (example heuristic)
        high_risk_keywords = ["medical", "baby", "supplement", "drug"]

        text_blob = f"{title} {description}".lower()
        if any(keyword in text_blob for keyword in high_risk_keywords):
            reasons.append("High-risk product detected; requires strict validation")

        if reasons:
            return EvaluationResult(
                status=EvaluationStatus.FLAG,
                reasons=reasons,
            )

        return EvaluationResult(
            status=EvaluationStatus.PASS,
            reasons=["Product metadata passed strict evaluation"],
        )
