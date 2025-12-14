from dataclasses import dataclass

@dataclass(frozen=True)
class SkyCondition:
    cloud_cover_percent: float  # 0–100
