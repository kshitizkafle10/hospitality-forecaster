# Learning log

One short entry per session: date, what was built, what you learned,
what confused you. Later this becomes a portfolio blog post — and
proof, to yourself first, that you understand what you built.

## Template (copy for each session)

### YYYY-MM-DD — Milestone / session title
- **Built:**
- **Learned (in my own words):**
- **Still confused about:**
- **Quiz questions Copilot asked, and my answers:**
- **Next step:**

---

## Entries

### 2026-12-16 — Milestone 1 repo setup and synthetic generator
- **Built:** Repo setup and a reproducible hourly synthetic-demand generator
  with venue opening hours, trading dates, demand effects, and dirty-data
  injection counts.
- **Timestamp correction:** Mon-Thu now ends at the 22:00 start; Fri-Sun
  ends at 23:00 plus 00:00, with no 23:00 or 01:00 closing row. The broken-till
  count is 17 for the Tuesday 2025-08-12 injection. The fixed injection also
  includes 120 random missing-cover rows and 20 duplicate extra rows.
- **Learned (in my own words):** Forecast features must be known before the
  hour being predicted; random accidents and unplanned traffic cannot be used
  by a real advance forecast.
- **Still confused about:** Weekend demand may be more variable than a fixed
  2x multiplier; this starting assumption needs real or user validation.
- **Quiz questions Copilot asked, and my answers:** Pending.
- **Next step:** Stop after the generator run, review peak and weekend results,
  then approve milestone 1 sanity checks.

### 2026-12-15 — Project chosen, tool chosen
- **Built:** Nothing yet — brief and Copilot instructions ready.
- **Learned (in my own words):** The project is a hospitality demand
  and staffing forecaster because it combines my 3 years in
  hospitality with my MSc, and forecasting demand to plan a rota is
  real weekly work in hospitality and retail, not a tutorial exercise.
- **Next step:** Copilot Plan mode for milestone 1 (repo setup,
  synthetic data generator, sanity checks), then sanity-check the
  plan with Rihanna before building.
