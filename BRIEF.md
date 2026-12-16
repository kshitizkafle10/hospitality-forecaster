# Project 1 — Hospitality Demand & Staffing Forecaster
## Project brief for Kshitiz (building with Muse Free in VS Code)

Keep this file in the repo as `BRIEF.md` and reference it in Copilot prompts with `#file:BRIEF.md`. The learning rules also live in `.github/muse-instructions.md`, which Copilot reads automatically.

---

## The idea in one line

A small tool for a restaurant/café manager that forecasts how busy the next
7 days will be, hour by hour, and recommends how many staff to rota — so the
manager is neither short-staffed on a rush nor paying for idle staff on a
quiet Tuesday.

## Why this project (for Kshitiz, and for employers)

- Kshitiz has 3 years of hospitality experience plus an MSc in Big Data &
  Business Intelligence. This project combines both — almost no other
  entry-level candidate can say that.
- Forecasting demand and planning staff is a real, weekly task in
  hospitality, retail and operations. It is not a tutorial dataset exercise.
- It proves entry-level skills employers actually screen for: Python, SQL,
  data cleaning, a simple model done properly, a dashboard a non-technical
  manager can read, and explaining a result in business terms.

## Who it is for

A café/restaurant manager planning next week's rota. They do not care about
model names. They care about: "How busy will Friday lunch be, and how many
people do I need?"

## Version 1 scope (build only this first)

1. **Data** — Generate a realistic synthetic dataset (clearly labelled as
   demo data in the README) covering ~12 months of hourly orders/covers for
   one site, with patterns a real site has:
   - lunch and dinner peaks, quiet mid-afternoon
   - weekends busier than weekdays, Friday/Saturday evenings busiest
   - seasonal drift (busier in summer/December)
   - weather effect (rain reduces walk-ins), payday effect, local event days,
     occasional promotions
   - realistic noise and a few messy rows (missing values, duplicates,
     a broken till day) so cleaning is genuinely needed
   Use a fixed random seed so results are reproducible.
2. **Storage** — Load the cleaned data into SQLite. Write 3–4 SQL queries a
   manager/analyst would actually ask (busiest hours, week-on-week change,
   average covers by weekday). SQL is a hiring requirement — show it.
3. **Forecast** — Predict covers per hour for the next 7 days.
   - Start with baselines first: "same hour last week" and a rolling average.
   - Then one simple model (e.g. Random Forest or Gradient Boosting /
     LightGBM) using calendar features: hour, weekday, month, is_weekend,
     is_event, weather, lag features (same hour last week).
   - Compare honestly with MAE on a time-based hold-out (train on the past,
     test on the most recent weeks — never shuffle time-series data).
   - If the model barely beats the baseline, say so. That honesty is a
     strength in interviews.
4. **Staffing rule** — Turn forecast covers into recommended staff per hour
   using a simple, stated assumption (e.g. 1 staff member per X covers,
   minimum 2 staff when open). Show estimated labour hours for the week.
5. **Dashboard** — One Streamlit page a manager can read in 30 seconds:
   - next 7 days forecast chart with peak hours highlighted
   - table: day/hour → forecast covers → recommended staff
   - "busiest 3 shifts this week" callout
   - small section: how accurate was last week's forecast?
6. **Tests** — A few pytest tests: data cleaning removes duplicates,
   forecast returns 7×opening-hours rows, staffing never below minimum.
7. **README as a case study** — Problem → who it's for → data (labelled
   synthetic) → approach → results vs baseline → what a manager would do
   differently → limitations → what I'd do with real till data.
   Write it for a manager first, technical detail second.

## Explicitly NOT in version 1

- No deep learning, no Kubernetes, no microservices, no user accounts.
- No claiming the synthetic data is real.
- No food-waste module yet (that's a v2 idea if v1 finishes).
- If it can't be explained by Kshitiz in an interview in his own words,
  it doesn't go in.

## How Kshitiz wants to work with Copilot (learning rules)

This matters as much as the code. Kshitiz is building this to *understand*,
not just to ship. He has said the important skill in the AI age is knowing
when to use which model/process and why.

1. **Plan first, code second.** Before writing code, present a short plan
   (steps, files, order) and wait for approval.
2. **Teach as you go.** Before each step, explain in plain English:
   what we're about to do, why this approach, what the alternatives were,
   and why we didn't pick them. Keep it short.
3. **Small steps, reviewed.** One milestone at a time. After each, summarise
   what changed and let Kshitiz run/read it before continuing.
4. **Quiz me.** At the end of each milestone, ask Kshitiz 2–3 questions to
   check he can explain it (e.g. "Why can't we shuffle this data before
   splitting?"). Wait for his answers; correct gently.
5. **Keep a DECISIONS.md.** Every meaningful choice (model, features,
   staffing assumption, metric) gets 2–3 lines: choice, alternatives, reason.
   This becomes interview preparation.
6. **Keep a LEARNING_LOG.md.** Date, what was built, what Kshitiz learned,
   what confused him. This later becomes a portfolio blog post.
7. **Honest level.** Entry-level and explainable beats impressive and
   mysterious. Prefer pandas/scikit-learn/SQLite/Streamlit basics.
8. **Git from day one.** Small commits with clear messages after each
   milestone, so the GitHub history shows real progress.

## Milestones (one sitting each, roughly)

1. Repo setup + synthetic data generator + look at the data (plots, sanity
   checks: do Friday evenings actually peak?)
2. Cleaning + SQLite + the manager SQL queries
3. Baselines + first model + honest time-based evaluation
4. Staffing rule + labour-hours estimate
5. Streamlit dashboard
6. Tests, README case study, screenshots/GIF, final polish

Done = all 6 milestones, README written, and Kshitiz can explain every part
without looking. Then, and only then: build the portfolio site, then
repackage the insurance MLOps project onto it.

---

## First Copilot prompt (Plan mode, milestone 1 only)

```text
Read #file:BRIEF.md and follow the instructions in
.github/muse-instructions.md.

For this session, do not write any code. Present a short plan for
milestone 1 only: repo setup, synthetic data generator, and sanity
checks on the data. List the files you will create, the tools you will
use and why, and what you rejected and why.

Then ask me the questions where my hospitality experience should
decide: opening hours, peak patterns, and covers per staff member.

Keep it concise — I am on Copilot Free and saving credits.
```
