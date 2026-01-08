from enum import Enum
from dataclasses import dataclass
from typing import List, Optional


class EvaluationStatus(Enum):
    PASS = "pass"
    FAIL = "fail"
    FLAG = "flag"


@dataclass
class EvaluationResult:
    status: EvaluationStatus
    reasons: List[str]
    confidence: Optional[float] = None
