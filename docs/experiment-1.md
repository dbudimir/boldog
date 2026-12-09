# Experiment 1 — verdict memo

**Date:** Dec 9, 2026 · **Status:** Boldog arm complete (15 runs);
control arms per the user's Dec 9 decision: **historical baselines,
no fresh control runs.** Phase 3 (one real task) not run.
This memo applies the pre-registered decision rule in
`docs/experiment-1-plan.md` §6, exactly as written before any run.
It does not move.

## 1. The verdict, in one paragraph

**Boldog is not proven for handed-off work under the rule as written —
but the failure is narrow, located, and entirely in the overhead
accounting, not in the work itself.** Quality is as good as n=3 can
show it: 67/69 acceptance checks, blind-judge scores 0.87–1.00 on
every profile, and the one profile where the controls carry a quality
number (incident, fix rate) Boldog wins 3/3 against 1/3 on both
controls. On API spend alone Boldog beats Control B on three of the four
profiles that have a baseline and runs within 4% of Control A
overall. It fails the rule on **all-in**
cost: the conductor estimate ($0.02/turn, pre-registered as
deliberately rough) plus the experiment's own judge gate push three
of four profiles over Control B, and profile 4's all-in $0.2712
against the $0.166 bar. The memo records the alternative accountings
honestly (§5) because the rule's wording — not the work — is what
decides the headline, and the user should see both.

## 2. Results — Boldog arm vs historical baselines

Costs are per-run averages, n=3 Boldog; controls n=1 except incident
(n=3) and profile 4 (n=2). "API" is exact from the ledger and
**includes the judge gate** (an experiment instrument, §4). "All-in"
is API + the pre-registered conductor estimate. "Ex-judge" strips the
judge out of API so the work itself can be compared.

| profile | Boldog API | Boldog all-in | tests | judge | Control A API | Control B API |
|---|---|---|---|---|---|---|
| 1 builder | $0.1595 | $0.2462 | 15/15 | 0.93 | $0.1241 | $0.1978 |
| 2 incident | $0.0072 | $0.0738 | 6/6 | 1.00 | $0.0296 | $0.0393 |
| 3 researcher | $0.0778 | $0.2178 | 12/12 | 1.00 | $0.0748 | $0.0162 |
| 4 ratchet | $0.1645 | $0.2712 | 17/18 | 0.87 | $0.166 | $0.304 |
| 5 side-quest | $0.0385 | $0.1985 | 17/18 | 0.94 | — (no baseline) | — (no baseline) |
| **P1–4 total** | **$0.4090** | **$0.8090** | **50/51** | — | **$0.3945** | **$0.5573** |

Quality on the controls, where the historical record has any:
profile 2, both controls fixed the cart bug **1 time in 3**; profiles
1, 3, 4 were never scored for quality in the A/B runs — cost and step
counts only. **The controls were never blind-judged.** That is the
largest hole in this memo and it is a direct consequence of using
historical baselines: the quality half of §6 can only be applied
where a control quality number exists.

Per-profile API, ex-judge (the work without the instrument):

| profile | Boldog ex-judge | vs Control A | vs Control B |
|---|---|---|---|
| 1 | $0.1248 | +1% ($0.1241) | −37% ($0.1978) |
| 2 | $0.0045 | −85% ($0.0296) | −89% ($0.0393) |
| 3 | $0.0036 | −95% ($0.0748) | −78% ($0.0162) |
| 4 | $0.1208 | −27% ($0.166) | −60% ($0.304) |
| 5 | $0.0012 | — | — |

## 3. §6 applied, prong by prong

### Prong 1 — quality ≥ the best control's

**Partially computable; what is computable passes.**

- Profile 2: Boldog 3/3 fixed vs 1/3 on both controls. **Pass,
  decisively.** The mechanism is visible in the job folders: the
  conductor directs the fix and runs the suite; whether an
  in-session model edits or only investigates was a coin flip on
  both control arms (the A/B write-up retracted its own run-1
  "plugin acts, control talks" story when repeats didn't replicate
  it). Directing the fix *is* the treatment.
- Profiles 1, 3, 4: **not computable against the controls** — the
  historical baselines carry no quality scores. Boldog's absolute
  numbers are strong (15/15, 12/12, 17/18; judge 0.93/1.00/0.87)
  and the judge's per-rep notes show real discrimination (rep 1 of
  profile 4 docked to 0.75 for skipping the plan's literal step 1;
  rep 2's test-matrix step 1 rewarded at 0.95), but "≥ best
  control" cannot be asserted where the control was never measured.
  The honest statement is: no control quality evidence contradicts
  Boldog, and Boldog's quality is high in absolute terms.

### Prong 2 — all-in cost ≤ Control B's

**Fails.** Per profile, all-in vs Control B:

- P1: $0.2462 vs $0.1978 — fail.
- P2: $0.0738 vs $0.0393 — fail (API alone wins by 5×; the
  conductor estimate is 92% of the all-in figure).
- P3: $0.2178 vs $0.0162 — fail (judge is 95% of the API figure).
- P4: $0.2712 vs $0.304 — **pass**, the only one.

Two overheads, both pre-registered and both larger than the work:
the judge gate (88.7–99.1% of API on P3/P5, ~$0.04/rep on P4,
$0.1042 for the whole of P1) and the conductor estimate
($0.02/turn × 5–8 turns/run = $0.06–0.16/run). On API alone Boldog
beats Control B on P1, P2, P4 and loses only on P3 — and there only
because the judge is counted in API.

### Prong 3 — profile 4 beats $0.166

**Fails as written; passes on API.** All-in $0.2712 vs $0.166.
API alone $0.1645 vs $0.166 — passes by a hair; API ex-judge
$0.1208 — passes clearly. The gap between all-in and API is
$0.1067 of conductor estimate plus $0.0437 of judge share per rep.
The rule says all-in, so the prong fails. The memo does not soften
it: the estimate method was fixed before the runs and does not get
revised after seeing the result.

### Overall

**Not proven.** Prong 1 is incomplete, prongs 2 and 3 fail on the
all-in number. A split result, as the plan allowed: Boldog wins the
research, incident, and side-quest shapes on quality and on API
cost, and loses the builder and ratchet shapes on all-in cost.

## 4. What the judge cost us, and what it taught us

The judge gate is an experiment instrument, not a product feature —
the user settled this during Phase 2, and the protocol was amended
to one judge call per profile per arm. Even so, judging dominated
the spend:

- P3/P5 (per-rep judging): judge 88.7–99.1% of each job's API.
  The research itself cost $0.0007–0.0056 per rep.
- P1 (per-profile judging): $0.1042 for one call — grading three
  reps of full build artifacts is a fat context. The cost driver
  is **artifact size, not call count** (P2's per-profile judge
  cost $0.0082).
- Judge cost tracks **output verbosity, not input size**: the P5
  rep-1 judge wrote 4,932 output tokens ($0.0772) against ~900–980
  for reps 2–3 on nearly identical inputs.

The judge earned its keep twice (caught a citation slip in P3 rep 1
Q1; graded the corrected P5 Q1 key right where the written key was
wrong), and the conductor's verification caught things the judge
never saw (the dead `pageSize` value, the unused `retryDelayMs`,
the `config.js` comment overclaiming a product-grid reader that
doesn't exist). For any future experiment: cap judge output to
terse per-question verdicts, or use a cheaper judge model, and
price the judge as its own line — never folded into the arm's API.

## 5. The two asymmetries, weighed

The memo must weigh both, because they cut in opposite directions
and neither can be wished away:

1. **The $0.166 control never priced its human driver either.**
   Control A's $0.166 is model spend only; the user drove 12–14
   steps per run. If driving time is priced at anything, the bar
   moves up — and Boldog's conductor estimate is, in part, the
   same labor moved from the user's hands to mine. But the rule
   was written with all-in on one side and API-only on the other,
   and the memo applies it as written.
2. **The conductor estimate is rough, and it decided the verdict.**
   $0.02/turn was a deliberately rough pre-registration, not a
   measurement. On profile 4 it contributes $0.1067 of the $0.1052
   gap over the bar — the entire failure, within rounding. A
   measured conductor cost (token counts per turn, priced at the
   conductor model's rates) could move P4 either way. Until it is
   measured, no all-in claim about Boldog is better than
   directional. That measurement is the single most valuable
   follow-up this experiment leaves behind.

Production accounting, for the record (API ex-judge + conductor
estimate — the cost of Boldog as it would actually run, with
selective review instead of a per-task gate): P1 $0.2115, P2
$0.0712, P3 $0.1436, P4 $0.2275, P5 $0.1612 per rep. Against
Control B that passes only P4; against Control A it passes none
on all-in — because the conductor estimate, rough as it is, is
larger than the API spend on every profile except P1. **The
conductor's own turns are the cost of this architecture.** Any
future claim for Boldog has to start there, not with model prices.

## 6. What Boldog does that neither control does

This is the answer the experiment made concrete, not the design's
promise:

1. **Each model gets a fresh, right-sized call — never a session.**
   Researcher questions cost $0.002–0.006 in calls against $0.016
   (B) and $0.075 (A) in-session; a standalone question costs
   ~$0.001 fresh versus ~$0.026 a step inside a large running
   session (the field-observed pathology, three sightings).
2. **The conductor holds the state, so status questions are free.**
   Profile 4's two status questions were answered from the job
   record at zero API cost — the ratchet shape, the exact
   follow-ups that stay glued to Opus in-session.
3. **Verification is mechanical and separate from generation.**
   Tests run and source grepped by the conductor, not trusted
   from the model's report. Incident: 3/3 vs 1/3. Research: a
   hedged answer upgraded to a definitive one by whole-fixture
   grep.
4. **The reviewer is never the builder.** Gemini graded Sonnet's
   and DeepSeek's work cold. A single-model session grading
   itself is not an independent check; budi-orc's Jev routes, it
   doesn't review output.
5. **Frontier is bought by the slice.** Opus was called for one
   scoping question or one layout plan with two or three files
   attached, then dismissed. The ratchet control paid Opus rates
   for 8–9 of its 12–14 steps because the user picked it once and
   the session stayed there.
6. **It is audited by construction.** Every prompt, file, output,
   dollar, and outcome sits in the job folders. Neither control
   leaves a record you can interrogate afterward — this experiment
   was only possible because Boldog keeps its own receipts.

What it doesn't do: it doesn't live inside the interactive session
— you talk to me and I dispatch. It spends my turns, which is
precisely the overhead that made its all-in numbers lose. And work
that genuinely needs one persistent shared context over many steps
is still the unbuilt sub-conductor thread (design §4).

## 7. Go / no-go: decision 33's territory, and what's next

- **Side-quest territory (decision 33's standalone half): GO.**
  Profile 5 is the cleanest result in the experiment: 17/18 at
  ~$0.001 of research per question, against ~$0.026/step
  in-session. Boldog absorbs this half. The in-session side-session
  machinery (decision 33) is no longer the cheapest answer to a
  standalone question — a fresh conductor call is.
- **In-session interactive work: NO-GO, by shape.** Boldog is not
  a replacement for driving inside a session; it is the handed-off
  shape. budi-orc remains the in-session answer, and decision 33's
  hysteresis work still matters there.
- **Builder/ratchet shapes: CONDITIONAL.** Quality is proven;
  all-in cost is not, and the blocker is measurement, not model
  prices. Before any further all-in claim: measure the conductor's
  real per-turn token cost.

Recommended follow-ups, in order:

1. **Measure conductor cost for real** — log my per-turn tokens
   on the next few conducted tasks and price them at Wonder's
   rates. Re-run the §6 arithmetic with the measured figure; P4
   is the profile where it matters.
2. **Phase 3 — one real task.** A small genuine feature (user's
   pick; Earshot and Boldog both have backlogs), run
   conductor-style, compared qualitatively and on cost against
   how that class of task has gone in-session. Mock tasks prove
   mechanics; this proves usefulness.
3. **Loadout/guide changes from the ledger:**
   - Judge protocol for future experiments: one call per profile,
     terse verdicts only, output capped; judge priced as its own
     line, never in the arm's API.
   - Planner ambiguity (P1 reps split single-select vs
     multi-select): the planner surfaces the ambiguity every time,
     which is correct — but the conductor should take an
     ambiguous choice to the user at the gate instead of letting
     a scripted "go with your recommendations" line settle it.
   - P5 Q1 key (⌘I = Profile, not re-indent) and P3 Q3 rubric
     (declined recommendation with reason passes) — already
     corrected on main (commit 03cffaa).
   - Keep cross-model review selective in production: mechanical
     verification first, a second model's eyes only where there
     is no mechanical check or the stakes warrant it.
4. **Sub-conductors (design §4) stay the open thread.** The
   conductor-context bottleneck is the one limit this experiment
   did not test and Boldog does not yet solve.

## 8. Method notes and limits (for the record)

- **Historical baselines, user's decision Dec 9.** No fresh
  control runs were driven; the control figures are the Dec 8 A/B
  runs (n=1 per cell except incident n=3, profile 4 n=2).
  Arms were not interleaved on the same days, so model-version
  drift is an uncontrolled confound. The A/B runs swung ~15%
  between repeats; n=3 is directional, not proof.
- **Method differences between arms, flagged:** P3/P5 Boldog
  judged per-rep; P1/P2/P4 per-profile (user's amendment mid-run).
  Controls never judged. The memo applies the decision rule to
  the numbers as they stand and says where it cannot.
- **Wall-clock is not comparable across arms and is not used in
  the verdict.** Control times are session seconds from OpenCode;
  Boldog wall_s mixes measured model time (P3/P5) with rounded
  estimates (P1/P2/P4). The `interventions` column in the runs
  manifest is likewise mislabeled across profiles: P3/P5 count
  mid-run user prompts (0 everywhere); P1/P2/P4 count conductor
  operator turns (3–6/run). No mid-run user prompt appears in any
  Boldog job folder.
- **Operator-is-author bias** stands as recorded in the plan:
  the blind judge and objective tests mitigate it; they do not
  erase it. The two corrections this experiment forced on its own
  author (the P5 Q1 key; the profile numbering) are evidence the
  audit trail works, not that it is unnecessary.
- **Spend:** Boldog arm API total $1.34 across 15 runs
  (sum of per-run API in the manifest); the experiment's own
  judging was $0.58 of that (43%). The whole of Experiment
  1, rehearsal included, cost under $2 of API.
- **Sources:** plan `docs/experiment-1-plan.md` (§6
  pre-registered Dec 9); runs manifest
  `~/.local/share/boldog/experiment/runs.jsonl`; per-profile
  record `docs/experiment-1-phase-2-first-table.md`; baselines
  `plans/ab-comparison.md` in the budi-orc repo (Dec 8 A/B).
