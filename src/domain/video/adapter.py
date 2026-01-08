from src.domain.video.fallback import video_metadata_fallback
from src.evaluation.result import EvaluationStatus


class VideoDomainAdapter:
    """
    Domain adapter for video metadata.

    This is the only interface main.py should use.
    """

    def handle_output(self, item, enriched_output, evaluation_result):
        if evaluation_result.status == EvaluationStatus.PASS:
            return enriched_output

        # FLAG and FAIL both route to fallback in this domain
        return video_metadata_fallback(item, evaluation_result)
