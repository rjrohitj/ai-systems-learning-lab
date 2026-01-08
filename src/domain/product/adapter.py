from src.domain.product.fallback import product_catalog_fallback
from src.evaluation.result import EvaluationStatus


class ProductDomainAdapter:
    def handle(self, item, enriched_output, evaluation_result):
        """
        Domain-owned final decision.
        Called by the spine. Must always return a final_output dict.
        """

        # Strict domain: anything not PASS is blocked
        if evaluation_result.status.value != "PASS":
            return {
                "listing_status": "blocked",
                "reason": "untrusted_classification",
                "safety_flags": [
                    "llm_untrusted",
                    "fallback_used",
                    evaluation_result.status.value.lower(),
                ],
            }

        # PASS case (still conservative)
        return {
            "listing_status": "approved",
            "category": enriched_output.get("category", "unknown"),
            "safety_flags": [],
        }
