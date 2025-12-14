from datetime import datetime, timedelta

from domain.entities.location import Location
from domain.entities.meteor_shower import MeteorShower
from domain.entities.moon_condition import MoonCondition
from domain.entities.sky_condition import SkyCondition
from domain.services.wish_score_calc import WishScoreCalculator


now = datetime.utcnow()

location = Location(
    latitude=28.6,
    longitude=77.2,
    timezone="Asia/Kolkata",
    bortle_class=4  # semi-rural
)

perseids = MeteorShower(
    name="Perseids",
    active_from=now - timedelta(days=5),
    active_to=now + timedelta(days=5),
    peak_time=now,
    zhr=100,
    radiant_altitude_deg=45
)

moon = MoonCondition(
    illumination_percent=20,
    altitude_deg=-10  # moon below horizon
)

sky = SkyCondition(
    cloud_cover_percent=10
)

result = WishScoreCalculator.calculate(
    now=now,
    location=location,
    meteor_showers=[perseids],
    moon=moon,
    sky=sky
)

print(result)
