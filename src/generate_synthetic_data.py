"""Generate a clearly labelled synthetic year of hourly venue demand."""

from __future__ import annotations

from datetime import date, datetime, timedelta
from pathlib import Path

import numpy as np
import pandas as pd


# Start assumptions. Tune this block, but keep it before the generator logic.
CONFIG = {
    "seed": 42,
    "start_date": date(2025, 1, 1),
    "end_date": date(2025, 12, 31),
    "weekend_days": {4, 5, 6},  # Friday, Saturday, Sunday
    "opening_hours": {
        "mon_thu_start": 6,
        "mon_thu_end_exclusive": 23,
        "fri_sun_start": 6,
        "fri_sun_end_exclusive": 24,
        "late_hour_start": 0,
        "late_hour_end_exclusive": 1,
    },
    "peaks": {
        "breakfast": (8, 9, 1.35),
        "lunch": (12, 13, 1.55),
        "evening": (17, 18, 1.45),
    },
    "weekend_multiplier": 2.00,
    "covers_per_staff_hour": 10,
    "typical_hours_per_person": 30,
    "effect_sizes": {
        "rain_multiplier": 0.78,
        "payday_multiplier": 1.18,
        "local_event_multiplier": 1.25,
        "promotion_multiplier": 1.20,
        "planned_roadworks_multiplier": 0.82,
        "summer_multiplier": 1.20,
        "winter_multiplier": 0.88,
    },
    "random": {
        "rain_probability": 0.20,
        "payday_probability": 1.0 / 15.0,
        "local_event_probability": 0.06,
        "promotion_probability": 0.10,
        "planned_roadworks_probability": 0.04,
        "accident_or_traffic_shock_probability": 0.03,
        "accident_or_traffic_shock_multiplier_range": (0.65, 0.90),
        "noise_cv": 0.12,
    },
    "messy_injection": {
        "duplicate_rows": 20,
        "missing_cover_rows": 120,
        "broken_till_date": date(2025, 8, 12),
        "broken_till_rows": 17,
    },
}


def in_range(hour: int, start: int, end: int) -> bool:
    return start <= hour <= end


def peak_multiplier(hour: int) -> float:
    multiplier = 1.0
    for _, (start, end, size) in CONFIG["peaks"].items():
        if in_range(hour, start, end):
            multiplier = max(multiplier, size)
    return multiplier


def generate() -> pd.DataFrame:
    rng = np.random.default_rng(CONFIG["seed"])
    random_cfg = CONFIG["random"]
    effects = CONFIG["effect_sizes"]
    rows: list[dict] = []

    current = CONFIG["start_date"]
    while current <= CONFIG["end_date"]:
        weekday = current.weekday()
        is_weekend = weekday >= 4

        rain = rng.random() < random_cfg["rain_probability"]
        payday = rng.random() < random_cfg["payday_probability"]
        local_event = rng.random() < random_cfg["local_event_probability"]
        promotion = rng.random() < random_cfg["promotion_probability"]
        roadworks = rng.random() < random_cfg["planned_roadworks_probability"]

        day_type_multiplier = (
            CONFIG["weekend_multiplier"] if is_weekend else 1.0
        )

        month = current.month
        if 6 <= month <= 8:
            season_multiplier = effects["summer_multiplier"]
        elif month in (12, 1, 2):
            season_multiplier = effects["winter_multiplier"]
        else:
            season_multiplier = 1.0

        hours = list(range(
            CONFIG["opening_hours"]["mon_thu_start"],
            CONFIG["opening_hours"]["mon_thu_end_exclusive"],
        ))
        if is_weekend:
            # Fri-Sun run through 23:00, then 00:00 on the next calendar date.
            hours = list(range(
                CONFIG["opening_hours"]["fri_sun_start"],
                CONFIG["opening_hours"]["fri_sun_end_exclusive"],
            ))
            hours += [24]  # 00:00, but never 01:00

        for hour in hours:
            timestamp_hour = hour
            timestamp_date = current
            if hour >= 24:
                timestamp_hour = hour - 24
                timestamp_date = current + timedelta(days=1)
                trading_date = current
            else:
                trading_date = current

            baseline = 28.0
            multiplier = (
                day_type_multiplier
                * season_multiplier
                * peak_multiplier(timestamp_hour)
            )
            if rain:
                multiplier *= effects["rain_multiplier"]
            if payday:
                multiplier *= effects["payday_multiplier"]
            if local_event:
                multiplier *= effects["local_event_multiplier"]
            if promotion:
                multiplier *= effects["promotion_multiplier"]
            if roadworks:
                multiplier *= effects["planned_roadworks_multiplier"]

            accidental_traffic_shock = (
                rng.random() < random_cfg["accident_or_traffic_shock_probability"]
            )
            if accidental_traffic_shock:
                low, high = random_cfg["accident_or_traffic_shock_multiplier_range"]
                multiplier *= rng.uniform(low, high)

            noise = rng.normal(1.0, random_cfg["noise_cv"])
            covers = max(0.0, round(baseline * multiplier * noise, 1))

            timestamp = datetime(
                timestamp_date.year,
                timestamp_date.month,
                timestamp_date.day,
                timestamp_hour,
            )
            rows.append(
                {
                    "timestamp": timestamp,
                    "trading_date": trading_date,
                    "hour": timestamp_hour,
                    "weekday": timestamp_date.strftime("%A"),
                    "is_weekend": is_weekend,
                    "covers": covers,
                    "rain": rain,
                    "payday": payday,
                    "local_event": local_event,
                    "promotion": promotion,
                    "planned_roadworks": roadworks,
                    "accident_or_unplanned_traffic": accidental_traffic_shock,
                    "is_synthetic": True,
                }
            )
        current += timedelta(days=1)

    data = pd.DataFrame(rows)

    messy = CONFIG["messy_injection"]
    broken_date = messy["broken_till_date"]
    broken_mask = data["trading_date"] == broken_date
    if int(broken_mask.sum()) != messy["broken_till_rows"]:
        raise RuntimeError(
            "Broken-till injection count changed: "
            f"expected {messy['broken_till_rows']}, found {int(broken_mask.sum())}"
        )
    data.loc[broken_mask, "covers"] = np.nan

    eligible_missing = data.index.difference(
        data.index[data["trading_date"] == broken_date]
    )
    missing_indices = rng.choice(
        eligible_missing,
        size=messy["missing_cover_rows"],
        replace=False,
    )
    data.loc[missing_indices, "covers"] = np.nan

    duplicate_indices = rng.choice(
        data.index,
        size=messy["duplicate_rows"],
        replace=False,
    )
    duplicates = data.loc[duplicate_indices].copy()
    data = pd.concat([data, duplicates], ignore_index=True)
    data = data.sort_values(["timestamp", "trading_date"]).reset_index(drop=True)

    data["timestamp"] = data["timestamp"].dt.strftime("%Y-%m-%d %H:%M:%S")
    data["trading_date"] = data["trading_date"].map(lambda value: value.isoformat())
    data["covers_per_staff_hour"] = CONFIG["covers_per_staff_hour"]
    data["typical_hours_per_person"] = CONFIG["typical_hours_per_person"]
    return data


def print_summary(data: pd.DataFrame) -> None:
    complete = data.dropna(subset=["covers"]).copy()
    complete["covers"] = complete["covers"].astype(float)
    peak_hours = {
        "breakfast": [8, 9],
        "lunch": [12, 13],
        "evening": [17, 18],
    }
    hourly = complete.groupby("hour", as_index=False)["covers"].mean()

    weekday = complete.groupby("weekday", as_index=False)["covers"].mean()
    weekend_total = complete.loc[complete["is_weekend"], "covers"].mean()
    weekday_total = complete.loc[~complete["is_weekend"], "covers"].mean()
    weekend_ratio = weekend_total / weekday_total if weekday_total else 0.0

    print("Generated synthetic hourly data:")
    print(f"  rows (including duplicates): {len(data):,}")
    print(f"  unique timestamps: {data['timestamp'].nunique():,}")
    print(f"  missing covers: {int(data['covers'].isna().sum())}")
    print(f"  duplicate rows injected: {CONFIG['messy_injection']['duplicate_rows']}")
    print(
        "  random missing-cover rows injected: "
        f"{CONFIG['messy_injection']['missing_cover_rows']}"
    )
    print(f"  broken-till date: {CONFIG['messy_injection']['broken_till_date']}")
    print(f"  broken-till rows: {CONFIG['messy_injection']['broken_till_rows']}")
    print("  average covers by peak start:")
    for peak_name, hours in peak_hours.items():
        peak_values = hourly[hourly["hour"].isin(hours)]
        for row in peak_values.sort_values("hour").itertuples(index=False):
            print(
                f"    {peak_name} {int(row.hour):02d}:00 - "
                f"{row.covers:.1f} covers"
            )
    print(f"  weekend/weekday average cover ratio: {weekend_ratio:.2f}x")
    print("  weekday average covers:")
    print(weekday.sort_values("covers", ascending=False).to_string(index=False))


def main() -> None:
    output = Path("data/raw/hourly_covers.csv")
    output.parent.mkdir(parents=True, exist_ok=True)
    data = generate()
    data.to_csv(output, index=False)
    print_summary(data)
    print(f"  saved: {output}")


if __name__ == "__main__":
    main()
