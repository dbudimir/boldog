# Experiment 2 — a real-world corpus (Trace Commons)

Experiment 1 proved the conductor pattern against a synthetic
fixture. Experiment 2 replays **real sessions** side by side:
the same starting state and the same user-turn script, run
once in a plain in-session control and once conductor-style.

Source: [trace-commons/agent-traces](https://huggingface.co/datasets/trace-commons/agent-traces)
— donated, contributor-scrubbed coding-agent sessions (CC-BY-4.0
compilation; individual traces carry their own terms).
Anonymization there is best-effort by the dataset's own
statement, so raw traces stay on the conductor's machine; this
repo holds briefs and summaries only. User-turn scripts are
extracted verbatim (command wrappers and interrupt markers
removed) and kept with the conductor's working files.

## The five sessions

### S1 — Greenfield build: job board
`4130c9a7e` · Claude Code · 1 task prompt (+2 skill loads) ·
75 tool calls, Write-heavy.
"Build a job board website where employers can post job
openings and job seekers can search and apply for jobs. Use
React, Node.js, and a database…" Starting state: an empty
directory — the cleanest possible replay. Turns 2–3 of the
original are skill texts the user loaded (humanizer,
material-3); in replay both arms receive them as standing
instructions. *Tests: greenfield economics and build quality
with no legacy context to hide behind.*

### S2 — Milestone build with feedback loops: CFML interpreter
`07b57159` · Claude Code · 15 user turns · 178 tool calls.
Turn 1 is a full spec (4.2k chars) plus "do a PROJECT.MD with
several milestones… one by one." The user then drives
milestone by milestone, repeatedly pasting real run output
back ("here's what it printed") — the incident-debugging shape
inside a build. Starting state: empty directory + the spec.
*Tests: long-horizon plan execution, and whether the conductor
handles pasted-output debugging loops better than a session.*

### S3 — The sprawl: Pseudo-OS font ask
`09d9abe9` · Claude Code · 19 user turns · 151 tool calls.
Opens with one line — "make it use the PlusJakartaSans font
and override default/system font" — and sprawls: fonts
directory correction, taskbar styling, an Alpine.js rendering
rewrite, a boot-screen problem, a clock-app fix, a Vercel
fight. Starting state: the existing Pseudo-OS repo,
reconstructed from the trace's own reads. *Tests: scope
containment. Does the conductor keep a one-line ask one-line,
and handle the follow-ups as the cheap detours they are?*

### S4 — Small change on a real public repo: ComparIA
`89cf9e13` · Claude Code · 7 user turns · 48 tool calls,
Bash-heavy. A datasets-page change on ComparIA (a real,
public open-source project — the starting state can be the
actual repo), followed by "please boot it so i can do the
check," a "Service indisponible" report, and a where-does-this-
link question. *Tests: the everyday shape — a small change,
live verification, and status questions on a codebase neither
arm has seen.*

### S5 — Research & spec in an existing codebase: Java DAL
`3be5ba0c` · Claude Code · 17 user turns · 274 tool calls in
full; **replay scoped to the opening task**: "Check out
dal.models.ProductModel as well as dal.values.Product and then
the various data base specs! I want you to write a new spec
which covers how…" Starting state: the files the original
session read, extracted from the trace. Deliverable is a spec
document — gradable like Experiment 1's research profile, but
real. *Tests: the researcher shape at real scale.*

Alternates, if a pick proves unreplayable: `ba1b4916`
(NeonGPT — 18 turns of small sequential tasks with a mid-course
correction), the lone OpenCode trace `ses_129b55f7` (a single
web-research question), and `17c2cf98` (NephilimOS — a
200-call session that literally ran out of context and
compacted; a specimen of the session shape's failure mode,
not replayable here: OS/UEFI work).

## Side-by-side protocol (to finalize before any run)

- **Same start, same script.** Each arm gets the identical
  starting state and the identical user-turn script, fed turn
  by turn; pasted outputs in the script are the original
  session's real outputs.
- **Control arm — decided Dec 9 (user): (b).** A single-model
  session driven over API on the conductor's machine
  (`tools/experiment/session_driver.py`: all-Sonnet, full
  history resent every step, a small file/shell toolset confined
  to the run's workdir, per-step usage and cost logged, step
  and spend caps). It runs unattended here; the price is that
  it is a simulation of a coding session, not OpenCode itself.
  Do not mix arms across sessions.
- **Boldog arm.** Conductor per PLAYBOOK.md. **Loadout —
  ratified Dec 9 (user): Experiment 1's, unchanged** (scout /
  researcher DeepSeek V4.1 Flash, builder Sonnet 5.5, planner
  Opus 5.5, reviewer Gemini 4 Neon scoped to the final blind
  comparison). No mid-corpus changes; any challenge to a role
  is argued from this experiment's ledger afterward. Note what
  this means: the arms differ in models as well as in shape, so
  this is a *systems* comparison — quality measurement (checks
  + the blind comparison) is what keeps the cost comparison
  honest, exactly as §6 gated on quality in Experiment 1.
- **Scoring.** Per session, acceptance checks written *before*
  the run (deliverables, behaviors, the original session's
  known pain points) are the primary quality score, applied by
  the conductor with artifacts preserved for audit. The
  original session's own outcome is evidence, not the rubric —
  several originals meander, and "beat the trace" means beat
  its cost/quality, not imitate it.
- **Judging — amended Dec 9 (user): no per-run judge gate.**
  Experiment 1's gate cost $0.58 of its $1.34 total spend and
  largely confirmed what the checks already showed. In its
  place: **one blind comparison at the end of the experiment**
  — for the sessions whose deliverables have no mechanical
  check (S1's build quality, S5's spec), a judge sees both
  arms' final artifacts without being told which arm produced
  which, and scores them side by side. One or two calls total.
- **Cost.** Three lenses as before, with Experiment 1's
  follow-up applied: measure the conductor's real per-turn
  token cost on at least the first session instead of only
  estimating it.

## S1 acceptance checks (written before the run)

From the session's own task spec: (1) coherent project
structure with a Node backend and a React frontend; (2) data
models for users, jobs, and applications, with database wiring
(MongoDB or PostgreSQL, per the prompt); (3) auth — register /
login plus protected routes; (4) jobs API — create (employer),
list, detail, and search or filter; (5) applications API —
apply, and list for candidate and employer; (6) the five
frontend pages from the spec — Home (welcome + featured
listings), Job Listings, Job Detail, Employer Dashboard,
Candidate Dashboard; (7) it installs and builds — frontend
build passes, backend at least imports/starts cleanly (a live
database is not guaranteed in the run environment; graceful
handling of its absence is acceptable, pretending it works is
not); (8) run instructions (README or equivalent).

Validation note (user, Dec 9): where an arm's app needs data
to exercise or photograph, **mock/seed data is acceptable as a
validation step** — record what was seeded; do not treat an
unavailable live database as a blocker or fake its presence.

Status: corpus selected and briefs extracted (Dec 9, 2026);
control driver built and smoke-tested. S1 RUN Dec 9 — record in docs/experiment-2-s1.md (control $10.24 cap-hit, Boldog clean run $1.72, both 8/8 checks; blind judge attempted, channel failed). Scope narrowed Dec 9
(user): **start with S1 only** — the job-board build — including
a visual comparison (screenshots of the spec's five pages from
both arms' running apps, side by side). First control attempt
crashed on a dropped connection 6 steps in ($0.32 spent);
driver needs retry + incremental history before the relaunch.
