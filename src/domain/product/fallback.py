def product_catalog_fallback(item, evaluation_result):
    """
    Domain-owned safe fallback for product catalog.

    Product catalogs have high risk for misclassification.
    If enrichment is untrusted, we block the product from listing.
    """
    return {
        "listing_status": "blocked",
        "reason": "untrusted_classification",
        "safety_flags": [
            "llm_untrusted",
            "fallback_used",
            evaluation_result.status.value,
        ],
    }
