# Experiment 2 — S1 record: the job-board build

Run Dec 9, 2026. Brief: the original session's turn-1 task
(full-stack job board; turns 2–3 of the original were skill
loads — fed to the control verbatim, treated as session
mechanics for the Boldog arm). Acceptance checks were written
before the runs (see experiment-2-corpus.md). Mock/seed data
used for validation, per the user's ruling.

## Control arm (API-driven single-model session, all-Sonnet)

- **$10.24, spend cap hit at 68 steps; never declared done.**
  Turn 1: 59 steps, $7.74. Turns 2–3 (the skill loads): $2.50
  for 9 steps — by then each step resent ~148k tokens of
  transcript; the final step cost $0.297 for 127 output tokens.
- First attempt died 6 steps in ($0.32) on a dropped proxy
  connection; the driver gained retries + per-turn history.
- Artifact (verified by the conductor): complete app; its own
  API suite **10/10 passing**; client builds; boots with its
  dev DB (PostgreSQL via PGlite WASM — a genuinely elegant
  answer to "no DB server here"), seeds, serves real data.
- Weaknesses: thin seed (3 employers, 1 candidate, 12 jobs,
  **0 applications** — the candidate dashboard demos empty);
  no natural stopping point; cost trajectory still rising when
  the cap stopped it.

## Boldog arm — attempt 1 (superseded)

Steps 1–5 of 12 built for $0.75 before the user ordered a
clean rerun: the run had accumulated a CJS/ESM repo mismatch,
two output-cap truncations, and conductor-completed plan
steps. Archived at ~/workspace/exp2/s1-boldog-attempt1/.

## Boldog arm — clean run (job 20261209-171954-…-c913)

Fresh job, fresh plan, fresh workdir. $10 budget (user);
**API total $1.72** — planner $0.24 (2 calls), builders
$1.28 (23 calls), blind judge $0.20 (see below). Plus ~$0.01
for one accidental empty planner call by the conductor.

- Plan: Opus, two calls (both truncated at the token cap; the
  conductor pinned the remaining route list from the plan's
  own layout). The plan's core move: ONE async data-interface
  contract specified exactly, so parallel builders could work
  against it. DB: SQLite via node:sqlite behind that layer,
  schema Postgres-portable, trade-off stated in the README.
- Build: 20 builder steps, several in parallel. **28/28 tests
  pass** (12 data-layer + 16 API, both suites written by
  builder calls and executed by the conductor). Client builds.
  Seed: 5 employers, 6 candidates, 24 jobs, 18 applications,
  6 resumes, 5 outbox emails. Boots and serves; login and
  application flows verified live.
- Defects found by conductor verification and repaired by
  hand (conductor turns — they belong in the all-in cost):
  (1) the conductor's own contract preamble carried a stale
  interface line from attempt 1 — resolved by making the db
  handle expose the query/run interface the modules assumed;
  (2) schema drift — TEXT ids on 4 tables vs the plan's
  integer PKs; (3) a wrong join (company_name) in the
  applications detail query; (4) global auth middleware never
  mounted in app.js; (5) the jobs route silently dropped the
  employerId/status filters the dashboard relied on (found in
  screenshot validation; the route prompt and the dashboard
  prompt disagreed — a conductor spec slip); (6) repeated
  test-writer inventions — enum values the plan never had
  ('published', 'shortlisted', 'junior') and wrong call
  shapes — all correctly rejected by the code under test;
  the tests were fixed, never the code's contract.
  Also: one seed call ($0.10) produced no extractable files,
  and one seed-data call's output needed format salvage.

## Acceptance checks (written before the runs)

| # | Check | Control | Boldog (clean) |
|---|---|---|---|
| 1 | Structure: Node backend + React frontend | ✓ | ✓ |
| 2 | Models (users/jobs/applications) + DB wiring | ✓ Postgres (PGlite) | ✓ SQLite behind repo layer |
| 3 | Auth: register/login + protected routes | ✓ | ✓ |
| 4 | Jobs API: create/list/detail/search-filter | ✓ | ✓ |
| 5 | Applications API: apply + candidate/employer lists | ✓ | ✓ |
| 6 | The five spec pages | ✓ | ✓ |
| 7 | Installs, builds, runs here | ✓ | ✓ |
| 8 | Run instructions | ✓ | ✓ |

Both arms pass 8/8. The differences are cost, stopping
behavior, seed/demo depth, and where each is strong: the
control's client polish and literal-Postgres delivery vs
Boldog's test depth (28 vs 10), seed richness, and price.

## Blind judge — attempted, not completed

Per protocol, one blind comparison at the end (Gemini,
dossiers labeled Build A = control, Build B = Boldog; mapping
recorded here only after the calls). Three attempts ($0.20):
the first returned a truncated response after scoring Build A
(spec 0.93, completeness 0.78, code 0.88, product 0.84 — it
praised the real-Postgres delivery and the contract cohesion)
and never reached Build B; the next two returned empty
bodies. No verdict is recorded. S1's quality prong therefore
rests on the checks, the executed test suites, and the
screenshot comparison (~/workspace/exp2/s1-comparison.html).

## Reading

On a long greenfield build, the session's cost curve is the
story: the control spent 6× Boldog's total and was stopped by
the cap, not by completion, while producing a genuinely good
app. Boldog's conductor overhead showed up as *repairs*, not
API dollars — five of the six defects were cross-call
consistency failures (contracts, joins, filters, test
inventions), which is exactly the failure class the
sub-conductor design thread (§4) and tighter per-step
contracts have to answer. The $0.02/turn conductor estimate
from Experiment 1 remains unmeasured in real tokens; this
run's repair count (6 conductor interventions) is the
qualitative version of that cost.
