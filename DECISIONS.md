# Decisions

Every meaningful choice gets 2–3 lines: the choice, the alternatives,
and why. This file is interview preparation — when someone asks
"why this model, why this process?", the answers live here in your
own words.

## Template (copy for each decision)

### YYYY-MM-DD — Short title of the decision
- **Chose:**
- **Alternatives considered:**
- **Why:**
- **What would change my mind:**

---

## Decisions so far

### 2026-12-16 — Milestone 1 synthetic demand assumptions
- **Chose:** Synthetic one-site data with trading-date handling, three peak
  windows, configurable effect sizes, and a fixed random seed.
- **Alternatives considered:** Real-style data from an external public dataset,
  or a less structured random generator.
- **Why:** Synthetic data is honest, controllable, and suitable while developing
  cleaning and forecasting; a fixed seed makes results reproducible. A venue's
  known assumptions should be editable in one config block.
- **What would change my mind:** Real, approved till data for the same venue
  would replace the synthetic source, while retaining provenance and cleaning
  records.

### 2026-12-16 — Hour-start and closing-timestamp correction
- **Chose:** Generate start-of-hour timestamps; Mon-Thu use 06:00-22:00,
  while Fri-Sun use 06:00-23:00 and 00:00, with no closing 23:00 or 01:00 row.
- **Alternatives considered:** Keeping closing timestamps or representing the
  full inclusive opening interval.
- **Why:** Hour starts describe observed intervals accurately and prevent
  fabricated rows at an hour that is not being traded.
- **What would change my mind:** A source system that records both opening and
  closing intervals could justify a separate interval-end convention.

### 2026-12-15 — Build with Muse Free in VS Code
- **Chose:** Copilot Free inside VS Code, one milestone per prompt,
  Plan mode before Agent mode.
- **Alternatives considered:** Claude Code (needs a paid Claude plan),
  Copilot Pro, other paid AI coding tools.
- **Why:** £0 while job hunting, stays inside VS Code, and the free
  limits force small reviewed steps — which is how I want to learn.
  Only reconsider paying if the free limit actually stops the project.
- **What would change my mind:** Hitting the free cap mid-milestone
  more than once.

### 2026-12-15 — Project order
- **Chose:** Finish this forecaster first, then build the portfolio
  site, then repackage the insurance MLOps project onto it.
- **Why:** A finished, explainable project is what employers screen
  for; the site is just where it will live.
