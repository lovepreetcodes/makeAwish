from dataclasses import dataclass

@dataclass(frozen=True)
class Location:
    latitude: float
    longitude: float
    timezone: str
    bortle_class: int  # 1 (dark) → 9 (bright city)
