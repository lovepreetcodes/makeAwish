from dataclasses import dataclass
from typing import List

@dataclass(frozen=True)
class WishScore:
    score: int                  # 0–100
    confidence: str             # LOW / MEDIUM / HIGH
    reasons: List[str]
