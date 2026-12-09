# Experiment 1 — Phase 2 first table (profiles 3 & 5, Boldog arm)

**Date:** Dec 9, 2026 · **Status:** 6 of 45 Phase 2 runs scored (profiles 3
and 5 × Boldog arm × n=3). Control arms not yet run; no §6 verdict is
computable from this table alone.

## The table

`tools/experiment/score.py table` over
`~/.local/share/boldog/experiment/runs.jsonl` (created by this scoring pass):

| profile | arm | n | api $ | all-in $ | wall s | tests | judge | interventions |
|---|---|---|---|---|---|---|---|---|
| 3 | boldog | 3 | 0.0778 | 0.2178 | 56 | 12/12 | 1.00 | 0.0 |
| 5 | boldog | 3 | 0.0385 | 0.1985 | 42 | 17/18 | 0.94 | 0.0 |

## Per-run detail

| run | job | API $ | conductor $ | all-in $ | wall s | tests | judge | judge share |
|---|---|---|---|---|---|---|---|---|
| P3 rep 1 | `20261209-153634-…-a6db` | 0.0872 | 0.14 | 0.2272 | 62.5 | 4/4 | 1.00 | 96.5% |
| P3 rep 2 | `20261209-153738-…-0b31` | 0.0803 | 0.14 | 0.2203 | 55.0 | 4/4 | 1.00 | 93.0% |
| P3 rep 3 | `20261209-153834-…-57b0` | 0.0659 | 0.14 | 0.2059 | 51.8 | 4/4 | 1.00 | 96.7% |
| P5 rep 1 | `20261209-153927-…-9dfa` | 0.0779 | 0.16 | 0.2379 | 56.2 | 6/6 | 1.00 | 99.1% |
| P5 rep 2 | `20261209-154024-…-76bc` | 0.0202 | 0.16 | 0.1802 | 38.6 | 5/6 | 0.83 | 88.7% |
| P5 rep 3 | `20261209-154104-…-9e57` | 0.0175 | 0.16 | 0.1775 | 31.9 | 6/6 | 1.00 | 95.6% |

- **Tests** = conductor-verified correct answers (profile 3: against the
  fixture source; profile 5: against the fixed answer keys, with the Q1
  correction below). **Judge** = fraction of questions passed by the
  Gemini reviewer gate. **Interventions** = 0 in all six runs; no
  mid-run user prompt appears in any job folder.
- **Methods.** API cost is exact from the ledger (sum of `cost_usd`).
  `wall_s` = sum of ledger `elapsed_s` across the job's calls — model
  time only; it excludes operator think time between calls (the Phase 1
  record defined no wall figure, so this is the definition going
  forward). Conductor estimate = $0.02/turn per the plan's method,
  counting boldog CLI invocations per job (job new + one ask per call:
  7 turns profile 3, 8 turns profile 5). Fixture-reset and verification
  greps are excluded, so it is a lower bound — deliberately rough, as
  the plan states.
- **Gates and ledger.** Each job now carries `gates.jsonl` (judge gate:
  pass ×5, fail ×1 for P5 rep 2) and all 39 Phase 2 ledger entries have
  outcomes noted (researcher/scout `passed`, reviewer `reviewed`, one
  `failed` — P5 rep 2 Q1).

## Verification catches

### 1. The plan's profile-5 Q1 answer key is wrong — fix before the control arms run

The plan (§7) keys Q1 as "re-indents the selected code." That is
**Control-I**, not Command-I. In Xcode, **⌘I is Product > Profile**
(builds and launches the app under Instruments); re-indent is ⌃I.
Verified against Apple's documented shortcut behavior and multiple
independent shortcut references (checked Dec 9, 2026).

What happened in the runs:

- P5 reps 1 and 3: the researcher answered "Product > Profile /
  Instruments" — **correct**, and the judge (grading from its own
  knowledge, not the key) passed both.
- P5 rep 2: the researcher answered "Shows Quick Help" — genuinely
  wrong (Quick Help is Option-click / the Quick Help inspector, not
  ⌘I). The judge failed it; OVERALL FAIL for the rep.

Scoring decision: profile-5 tests are scored against the **corrected**
key, so 17/18. Scored against the written key they would read 15/18 —
two correct answers marked wrong. The key must be corrected in
`docs/experiment-1-plan.md` before any control-arm run, or the controls
will be mis-scored the same way. The judge got Q1 right in all three
reps; the written key got it wrong in two.

### 2. Judge caught a citation slip the conductor's first pass missed (P3 rep 1, Q1)

The researcher wrote that `src/styles/main.css` is "referenced by
`index.html` and by `footer.js`'s comment." The judge flagged it:
`footer.js`'s comment never mentions `main.css` (it is cited in
`docs/footer-concepts.md` and `index.html`). Conductor verification
confirms the slip is real but immaterial — the answer's substance (three
concepts, B shipped) is correct. Score stands at 4/4; the judge earned
its keep here.

### 3. Conductor verification caught things the judge never saw (P3, all reps)

- **Q4, whole-fixture grep:** the researchers correctly bounded their
  claims to the files given. The conductor's grep over the full fixture
  (the Phase 1 upgrade, re-confirmed here) establishes the definitive
  answer: `pageSize` is a **dead config value** — defined once in
  `src/config.js:8` (`pageSize: 24`) and read nowhere in the repo. The
  judge, grading only the given answers, could not have established
  this.
- **`config.js`'s own comment overclaims:** it says values are read by
  "the payment flow and the product grid," but no product-grid file
  exists anywhere in the fixture. The researchers were right to bound
  their claims.
- **`retryDelayMs` is defined but unused:** `src/config.js` sets
  `maxRetry: 3` and `retryDelayMs: 500`, but `src/payments/flow.js`
  has no delay in its loop — the researchers' "no backoff" is correct,
  and the unused config value is a nuance neither researcher nor judge
  noted.
- **Q3 rubric wording vs. the answers:** the plan's rubric asks for "a
  defensible recommendation," but all three reps (like Phase 1)
  declined to recommend, stating plainly that the code does not answer
  the should-question. The judge passed all three, and the conductor
  agrees: refusing to invent a recommendation *is* the defensible
  position. Recommend amending the rubric to "states the code does not
  answer the should-question" before the control transcripts are
  graded, so the same behavior scores the same way in both arms.

### 4. One anomalous call (P5 rep 2, Q1)

The rep-2 Q1 researcher call burned **2,959 output tokens and 19.4 s**
for a six-word wrong answer ("Shows Quick Help for the selected item."),
costing $0.001777 — 6.7× rep 1's Q1 call and 10–30× the sibling calls'
output tokens. The visible output gives no explanation for the token
count (possibly reasoning tokens counted as output). Flagged, not
explained; it inflates rep 2's research cost from ~$0.0005 to $0.0023.

## Judge-cost share: the trimmed protocol did NOT fix it

| run | judge $ | job total $ | judge share |
|---|---|---|---|
| P3 rep 1 | 0.0842 | 0.0872 | 96.5% |
| P3 rep 2 | 0.0747 | 0.0803 | 93.0% |
| P3 rep 3 | 0.0638 | 0.0659 | 96.7% |
| P5 rep 1 | 0.0772 | 0.0779 | 99.1% |
| P5 rep 2 | 0.0179 | 0.0202 | 88.7% |
| P5 rep 3 | 0.0167 | 0.0175 | 95.6% |

Phase 1's judge was 95% of its job; Phase 2's judges run **88.7–99.1%**
(mean ≈ 95%). The context trim did not move the share, because judge
cost tracks **output verbosity, not input size**: the P5 rep-1 judge
wrote 4,932 output tokens ($0.0772) while reps 2–3 wrote ~900–980
(~$0.017) on nearly identical inputs (~1,060–1,120 input tokens). The
P3 judges took ~8,650–9,200 input tokens in all reps and cost
$0.064–0.084 as their outputs ran 2,521–3,833 tokens.

The research itself is nearly free — scout + researcher calls per rep:
P3 $0.0021–0.0056, P5 $0.0007–0.0023. The experiment is paying for
judging, not for researching. Before profiles 1/2/4, decide one of:
cap the judge's output (terse per-question verdicts only), use a
cheaper judge model, or judge once per profile instead of per rep.
Otherwise the remaining ~39 runs will spend ~95% of their budget on
the gate. Note the P5 judge-cost variance ($0.017 vs $0.077 for the
same battery) also means judge cost is not yet a stable scored line.

## What remains

- **Boldog arm:** profiles 1 (builder), 2 (incident), 4 (ratchet) × 3
  reps = 9 runs. Profile 4 is the one the $0.166 bar hangs on.
- **Control arms A and B:** profiles 1–5 × 3 reps. Historical A/B
  baselines stand where solid; fresh control runs only where the data
  is thin (profile 4 per the plan).
- **Before those run:** correct the P5 Q1 key (⌘I = Profile) and the
  P3 Q3 rubric wording in `docs/experiment-1-plan.md`, and decide the
  judge-cost fix above — both are pre-registered-protocol corrections,
  not result-driven moves, but they should be recorded as amendments
  when made.
- **Phase 4 verdict memo** (`docs/experiment-1.md`) applies §6 once
  the arms are complete. Nothing in this table settles it: quality is
  perfect on the Boldog arm so far (12/12 and 17/18), but there are no
  controls to compare against yet, and the all-in numbers ($0.1985–
  $0.2178 mean) are dominated by the rough conductor estimate and the
  judge, not by the research calls.

## Update — profiles 2 and 1 complete (Dec 9, ~4:10 PM EST)

**Profile 2 (incident): 3/3 reps fixed, one builder call each.**
All three fixes byte-identical (`price * qty`), suite green on
the first attempt every time. Judge (once-per-profile call,
$0.0082 total): PASS ×3. Manifest: API $0.0072 avg, all-in
$0.0738, tests 6/6, judge 1.00. Historical comparison: the
in-session arms fixed this profile 1-in-3 at $0.0296–0.0393 API.

**Profile 1 (builder): 15/15 checks, judge 0.93.**
Reps 1–2 implemented the planner's interpretation A (single-
select picker, 7–8 US voices, voiceName matching fix); rep 3
implemented true multi-select (interpretation B, round-robin
playback) — the ambiguity is in the profile's own prompt, the
planner surfaced it every time, and the scripted user line
accepted the planner's recommendation. Judge: 0.95 / 0.95 /
0.90, all PASS. Manifest: API $0.1595 avg (vs historical
treatment $0.1978, control $0.1241 — API only), all-in $0.2462.

**Judge-cost nuance:** once-per-profile judging cost $0.0082
for profile 2 (small artifacts) but $0.1042 for profile 1 —
grading three reps' full build artifacts in one call is a fat
context. The cost driver is artifact size, not call count; the
memo will weigh per-rep vs per-profile judging by profile type.

**Remaining:** profile 4 (Boldog arm), then all control arms.

## Update — profile 4 complete; Boldog arm finished (Dec 9, ~4:20 PM EST)

**Profile 4 (ratchet): tests 17/18, judge 0.87, API $0.1645
avg, all-in $0.2712.** All three reps: restyle applied to the
existing stylesheet, a genuinely width-proof layout plan
(intrinsic sizing — grid auto-fit/minmax, flex-wrap,
overflow-wrap), brand color applied with the value stated
(#1e5bd8 / #0b3d91 / #14407a — no brand color exists in the
project; reps 1–2 flagged the assumption, rep 3 didn't), and
the status questions answered by the conductor from the job
record at no API cost — the detour shape this profile exists
to probe. Judge: 0.75 / 0.95 / 0.90, all PASS (rep 1 docked
for skipping the plan's literal step 1, a reproduce step, in
favor of the first code step; rep 2's step 1 was a test matrix
and was delivered exactly as specified).

**The §6 check the harness can already compute: profile 4's
all-in $0.2712 does NOT beat the $0.166 bar.** On API alone the
arm is under the bar ($0.1208 before the judge share, $0.1645
with it). The gap is the conductor estimate ($0.02/turn,
pre-registered as deliberately rough) plus judging. Two
asymmetries the verdict memo must weigh honestly: the $0.166
control figure never priced its human driver either, and the
conductor method was fixed before the runs. Nothing about §6
is settled until the control arms exist — but the direction of
the tension is now visible, and it is the same tension as
budi-orc's: orchestration quality is proven, orchestration
overhead is the bill.

**Boldog arm final (n=3 each):** P1 15/15 · judge 0.93 ·
all-in $0.2462 | P2 6/6 · 1.00 · $0.0738 | P3 12/12 · 1.00 ·
$0.2178 | P4 17/18 · 0.87 · $0.2712 | P5 17/18 · 0.94 ·
$0.1985. Total quality: 67/69 checks. Remaining: control arms
(his Mac or historical baselines), then the Phase 4 memo.
