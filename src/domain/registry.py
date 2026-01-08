from src.evaluation.video_evaluator import SimpleVideoMetadataEvaluator
from src.evaluation.product_evaluator import ProductCatalogEvaluator

from src.domain.video.adapter import VideoDomainAdapter
from src.domain.product.adapter import ProductDomainAdapter


def get_domain_components(domain_name: str):
    """
    Returns the evaluator and domain adapter for the given domain.
    This is configuration wiring, not business logic.
    """
    if domain_name == "video":
        return SimpleVideoMetadataEvaluator(), VideoDomainAdapter()

    if domain_name == "product":
        return ProductCatalogEvaluator(), ProductDomainAdapter()

    raise ValueError(f"Unknown domain: {domain_name}")
