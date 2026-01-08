from abc import ABC, abstractmethod
from src.evaluation.result import EvaluationResult


class BaseEvaluator(ABC):
    """
    Abstract base class for all evaluators.

    Evaluators judge enriched output and decide
    whether it is safe and useful to ship.
    """

    @abstractmethod
    def evaluate(self, item, enriched_output) -> EvaluationResult:
        """
        Evaluate enriched output for a single item.

        Args:
            item: Original validated input item
            enriched_output: Output produced by enrichment (e.g. LLM)

        Returns:
            EvaluationResult describing PASS / FAIL / FLAG and reasons
        """
        pass
