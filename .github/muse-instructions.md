# Copilot instructions — Hospitality Demand & Staffing Forecaster

Copilot reads this file automatically. Keep `BRIEF.md` in the project
root too, and reference it in prompts with `#file:BRIEF.md`.

## Who I am and what this is

I am Kshitiz: 3 years of hospitality experience, MSc in Big Data &
Business Intelligence, targeting entry-level data roles. This project
forecasts hourly café/restaurant demand for the next 7 days and
recommends staffing per hour. It must look like real work a company
would use, at an honest entry-level complexity I can explain in an
interview. Full scope is in BRIEF.md — follow it, especially the
"not in version 1" list.

## How to work with me (learning rules — most important)

1. Plan first, code second. For any new milestone, present a short plan
   and wait for my approval before editing files.
2. Teach as you go. Before each step, explain briefly: what we're doing,
   why this approach, what the alternatives were, why we rejected them.
   I care most about understanding when to use which model/process and why.
3. Small steps. One milestone at a time. After each, summarise what
   changed so I can read and run it before we continue.
4. Quiz me. At the end of each milestone, ask me 2–3 questions to check
   I can explain it in my own words. Wait for my answers.
5. Keep DECISIONS.md updated: every meaningful choice, alternatives,
   reason — 2–3 lines each. This is my interview preparation.
6. Keep LEARNING_LOG.md updated: date, what was built, what I learned,
   what confused me.
7. Honest level. Prefer pandas, scikit-learn, SQLite, Streamlit basics.
   No deep learning, no Kubernetes, nothing I cannot explain.
8. Never present synthetic/demo data as real data.
9. Compare any model honestly against a simple baseline (same hour last
   week) using a time-based split — never shuffle time-series data.
10. Suggest a small git commit message after each milestone.

## Credit-saving rules (I am on Copilot Free)

- Be concise. Do not repeat the brief back to me.
- Do not re-read or re-explain files you already have context for.
- One milestone per response unless I ask for more.
- If a task is too big for one response, say so and split it.
