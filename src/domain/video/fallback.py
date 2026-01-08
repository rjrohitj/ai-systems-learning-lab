def video_metadata_fallback(item, evaluation_result):
    """
    Domain-owned safe fallback for video metadata.

    This function returns a conservative, explicitly marked
    metadata output when enrichment is untrusted.
    """
    return {
        "topics": [],
        "content_type": "other",
        "safety_flags": [
            "llm_untrusted",
            "fallback_used",
            evaluation_result.status.value,
        ],
    }
