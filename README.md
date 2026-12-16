# Hospitality Demand & Staffing Forecaster

This project forecasts hourly demand for a **long-opening-hours café/restaurant**
and recommends staffing. It is an entry-level, interview-explainable forecasting
project, not a production rota system.

> **Demo data warning:** the dataset is synthetic and clearly labelled
> `is_synthetic=True`. It does not represent a real venue or real till data.

## Milestone 1 assumptions

- Mon-Thu: hour starts 06:00-22:00 (no 23:00 row)
- Fri-Sun: hour starts 06:00-23:00 and 00:00 (no 01:00 row)
- Breakfast peak starts: 08:00 and 09:00
- Lunch peak starts: 12:00 and 13:00
- Evening peak starts: 17:00 and 18:00
- Friday/Saturday/Sunday are the busiest days
- Weekend demand is tentatively assumed to be twice weekday demand
- 10 covers per staff member-hour
- 30 typical hours per person, recorded for later rota work but not used by the
  generator

## Synthetic data

The generator uses a fixed seed and includes rain, payday, local events,
promotions/discounts, summer seasonality, planned roadworks, random noise,
and occasional accidents or unplanned traffic shocks.

Dirty-data injection is fixed and reproducible: 20 duplicate extra rows,
120 random missing-cover rows, and 17 broken-till rows on 2025-08-12.

Accidents and unplanned traffic shocks are random noise only: they are not
available in advance. Planned roadworks and weather forecast conditions can be
model features. Payday, events, and promotions can also be features only if
they are known before the forecast target time. Using unknown later information
would create target leakage and make offline accuracy unrealistically optimistic.

Hours after midnight use a `trading_date` equal to the previous calendar date.
For example, 2025-01-04 00:00 belongs to trading date 2025-01-03.

## Run milestone 1

```bash
python3 -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/pip install -e .
.venv/bin/python src/generate_synthetic_data.py
```
