from dataclasses import dataclass
from datetime import datetime

@dataclass(frozen=True)
class MeteorShower:
    name: str
    active_from: datetime
    active_to: datetime
    peak_time: datetime
    zhr: int                 # theoretical max
    radiant_altitude_deg: float  # already computed outside
