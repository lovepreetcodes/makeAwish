from datetime import datetime
from typing import List

from domain.entities.location import Location
from domain.entities.meteor_shower import MeteorShower
from domain.entities.moon_condition import MoonCondition
from domain.entities.sky_condition import SkyCondition
from domain.value_objects.wish_score import WishScore


class WishScoreCalculator:

    @staticmethod
    def calculate(
        now: datetime,
        location: Location,
        meteor_showers: List[MeteorShower],
        moon: MoonCondition,
        sky: SkyCondition
    ) -> WishScore:

        score = 0
        reasons = []

        # 1. Meteor shower activity
        active_showers = [
            s for s in meteor_showers
            if s.active_from <= now <= s.active_to
        ]

        if not active_showers:
            reasons.append("NO_ACTIVE_METEOR_SHOWER")
            score += 10  # sporadic meteors still possible
        else:
            best_shower = max(active_showers, key=lambda s: s.zhr)
            score += min(40, best_shower.zhr // 2)

            if best_shower.radiant_altitude_deg < 0:
                score -= 50
                reasons.append("RADIANT_BELOW_HORIZON")
            elif best_shower.radiant_altitude_deg < 20:
                score -= 20
                reasons.append("LOW_RADIANT_ALTITUDE")
            else:
                score += 20

        # 2. Moon penalty
        if moon.altitude_deg > 0 and moon.illumination_percent > 70:
            score -= 40
            reasons.append("BRIGHT_MOON")

        # 3. Cloud penalty
        if sky.cloud_cover_percent > 60:
            score -= 50
            reasons.append("CLOUDY_SKY")
        elif sky.cloud_cover_percent > 30:
            score -= 20
            reasons.append("PARTIAL_CLOUDS")

        # 4. Light pollution penalty
        if location.bortle_class >= 8:
            score -= 30
            reasons.append("HEAVY_LIGHT_POLLUTION")
        elif location.bortle_class >= 6:
            score -= 15
            reasons.append("MODERATE_LIGHT_POLLUTION")

        # Clamp score
        score = max(0, min(100, score))

        # Confidence
        if score >= 70:
            confidence = "HIGH"
        elif score >= 40:
            confidence = "MEDIUM"
        else:
            confidence = "LOW"

        return WishScore(
            score=score,
            confidence=confidence,
            reasons=reasons
        )
