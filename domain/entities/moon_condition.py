from dataclasses import dataclass

@dataclass(frozen=True)
class MoonCondition:
    illumination_percent: float  # 0–100
    altitude_deg: float          # <0 means below horizon
