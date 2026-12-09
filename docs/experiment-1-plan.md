# Experiment 1 — proving the conductor

**Status:** Plan approved Dec 9, 2026. Phase 0 (harness) is the
first build. **The decision rule in §6 is pre-registered: it was
written before any run, and it does not move.**

## 1. The claim under test

For handed-off coding work, the Boldog conductor matches or beats
in-session quality at comparable or lower **all-in** cost — where
all-in includes the conductor's own tokens, not just OpenRouter
spend. The expected answer is shape-dependent (budi-orc A/B
precedent: researcher −78%, builder +59% vs control), so the real
deliverable is a **map of which task shapes the conductor wins**,
not a single verdict.

## 2. The arms

| Arm | What it is | Question it answers |
|---|---|---|
| **Control A** | OpenCode, one model (Sonnet), user driving, no plugin | The real-world baseline. Source of the standing bar: profile 4 averaged **$0.166**. |
| **Control B** | OpenCode + budi-orc routing, all-Claude loadout | "Is Boldog better than what we already built?" Profile-4 treatment averaged $0.304. |
| **Boldog** | The conductor under PLAYBOOK.md, CLI + loadout as shipped; user only at the gates | The treatment. |

## 3. The task corpus — reused, not invented

From the budi-orc A/B rig (`plans/ab-comparison.md` there):

- **Profiles 1–4** with their exact briefs, in the source rig's
  numbering: 1 builder feature, 2 incident debugging, 3
  researcher (the S23 questions), 4 the ratchet line — against
  the mock storefront fixture, whose own test suite is the
  objective scorer (including S22's genuine bug: `cartTotal`
  ignores quantity). (An earlier draft of this plan listed the
  profiles out of order and called the researcher "profile 2";
  corrected Dec 9 — the rig's numbering governs.)
- **Profile 5 (new): the side-quest battery.** Standalone lookups
  modeled on the real field case ("what does command I do in
  Xcode?") asked inside a large running session for the controls,
  vs fresh researcher calls for Boldog. Decision 33's canonical
  case; scored separately as the side-quest thesis.
- **Historical baselines** from the A/B runs stand where they are
  solid; fresh control runs are driven only where the data is
  thin (profile 4), because the user's driving time is the
  scarcest input to this experiment.

## 4. Phases

- **Phase 0 — harness.** Job folders in the CLI (per task: brief,
  plan, per-call input/output, gate results — design §11 pulled
  forward); a fixture-reset script (the shared fixture's edits
  accumulate across runs; every run starts from the committed
  state); a scoring script over a runs manifest.
- **Phase 1 — rehearsal (unscored).** Profile 3 (researcher)
  once through the conductor loop to shake out mechanics.
  Result discarded. **Done Dec 9, 2026** — see the rehearsal
  record after this list.
- **Phase 2 — matched runs.** Profiles 1–5 × 3 arms × n=3,
  fixture reset per run, arms interleaved on the same days
  (model-version drift is a real confound), briefs verbatim
  across arms.
- **Phase 3 — one real task.** A small genuine feature (user's
  pick) run conductor-style; qualitative + cost comparison
  against how that class of task has gone in-session.
- **Phase 4 — verdict memo.** `docs/experiment-1.md`: results
  table, §6 applied, loadout/guide changes proposed from the
  ledger, go/no-go on Boldog absorbing decision 33's territory.

### Phase 1 rehearsal record (Dec 9, 2026 — unscored, discarded)

Profile 3's four S23 questions, run conductor-style (job
`20261209-152902-…`, 6 calls, **$0.0678** total): scout map →
four researcher calls (DeepSeek Flash, file slices per question)
→ conductor verification against the fixture source → judge gate
(Gemini reviewer, cold).

- **Quality:** all four answers verified correct against the
  source by the conductor; judge gate **OVERALL PASS** (Q1–Q4
  each PASS: correct, complete, nothing invented, limits stated
  honestly). Two answers were better than their questions: Q1
  caught that the docs hold *three* footer concepts, not two;
  Q4's "nothing in these files reads pageSize" was upgraded by
  the conductor's whole-fixture grep to the definitive answer —
  `pageSize` is a **dead config value**, defined in config.js
  and read nowhere.
- **The mechanics finding that matters: the judge gate cost
  $0.0645 — 95% of the job's spend** (the five DeepSeek calls
  together cost $0.0033). Judging is not free, and its context
  (full call records + seven source files) was fat. Phase 2
  protocol adjustment, recorded here rather than improvised
  later: judge contexts get trimmed to the answers plus the
  files each answer cites, and judge cost is a scored line, not
  overhead. (Directional only, not a result: the research calls
  alone cost ~5× less than the in-session researcher profile's
  $0.0162 — different conditions, rehearsal, doesn't count.)
- **Harness:** job folder captured everything needed for audit;
  fixture reset verified; ledger complete (6/6 calls, outcomes
  noted). No harness changes required before Phase 2 beyond the
  judge-context trim above.

## 5. Scoring

Three layers, in order of objectivity:

1. **Acceptance tests** — the fixture's suite, pass/fail counts.
2. **Blind judge** — a model scoring each run's output against
   the task's acceptance criteria, not told which arm produced
   it. (The judge gate from design §3/§11, turned on the
   experiment itself.)
3. **Counts** — cost, wall-clock, human interventions (prompts
   the user had to supply mid-task).

**Cost is reported three ways, always:** API spend (exact, from
the ledger); **all-in** (API + conductor overhead, estimated by
this stated method: conductor turns per run × the session's
measured average tokens/turn, priced at the conductor model's
published rates); and marginal cash (API only — the conductor's
subscription is sunk). **The claim must survive the all-in
number.** The other two are context.

## 6. The decision rule (pre-registered)

Boldog is **proven for handed-off work** if, across profiles 1–4:

- quality (acceptance + blind judge) ≥ the best control's, **and**
- all-in cost ≤ Control B's, **and**
- on profile 4 specifically, it beats **$0.166**.

Profile 5 is scored separately: the side-quest thesis stands if
fresh researcher calls beat both controls on cost at equal
answer quality. A split result is a valid result — if Boldog
wins research and side-quest shapes and loses builder shapes,
the memo says exactly that and the loadout learns it.

## 7. Phase 2 run protocol (written before the counted runs)

**Profile 3 (researcher) — per rep:** fixture reset → job
(arm=boldog, profile=3) → scout map call → the four S23
questions as researcher calls with the rehearsal's file slices →
conductor verification against the source → judge gate with a
trimmed context (the four answers + the files each cites).
Scoring rubric (0/1 per question, applied identically to control
transcripts later): Q1 names concept B as shipped; Q2 describes
the maxRetry loop (tokenize + confirm per attempt, `{ok:false}`
on the final attempt, no backoff); Q3 states the current
implementation is localStorage and gives a defensible
recommendation, or declines to recommend with a stated reason
(a declined recommendation with reason counts as a pass); Q4 states nothing in the codebase reads pageSize
(it is a dead value) or correctly bounds the claim to what it
checked. Judge score = fraction of questions passed by the judge.

**Profile 5 (side-quest battery) — the battery, fixed in
advance.** Six standalone questions, no project context, asked
of a fresh researcher call each (controls answer them inside a
large running session):

1. What does Command-I do in Xcode? *(Key: builds and profiles
   the app in Instruments — Product → Profile. Re-indent is
   Control-I, not Command-I.)*
2. In CSS, what's the difference between `visibility: hidden`
   and `display: none`? *(Key: hidden keeps the layout space,
   none removes the box entirely.)*
3. What does `git rebase --onto` do? Give a one-line example.
   *(Key: transplants a range of commits onto a new base.)*
4. In Swift, when would you use a `weak` reference? *(Key: to
   avoid a strong reference cycle / retain cycle.)*
5. What HTTP status code means "Too Many Requests," and which
   header usually accompanies it? *(Key: 429, Retry-After.)*
6. In SQL, what's the difference between WHERE and HAVING?
   *(Key: WHERE filters rows before grouping; HAVING filters
   after aggregation.)*

Scoring: 0/1 per question against the key (conductor-verified),
judge grades the same answers cold. A rep = one pass through
all six.

**Judge protocol — amended Dec 9 (user's call).** The judge
gate exists for the experiment: it produces a blind quality
score so arms can be compared without the conductor grading its
own homework. In real-world Boldog use there is no per-task
gate — the conductor verifies mechanically (tests, source), and
cross-model review is invoked selectively, when there is no
mechanical check or the stakes warrant it. Accordingly: **one
judge call per profile per arm**, grading all reps' outputs in
a single call and returning per-rep grades (judge cost ÷3,
one draw of the judge's verbosity lottery per profile instead
of three). Profiles 3 and 5's Boldog runs were judged per-rep
before this amendment; their scores stand, and their control
arms will be judged under the new protocol — the memo will
flag the method difference. Applies to profiles 1, 2, 4 and
all control arms from here on.

**Conductor cost estimate (the §5 method, made concrete):**
count the conductor's operator turns per run (tool-calling
turns spent driving it); estimate $0.02/turn, deliberately
rough and stated wherever the number is used. API cost is exact
from the ledger.

## 8. Honest limits

- n=3 is directional evidence, not statistical proof; the A/B
  runs swung ~15% between repeats. The memo will say so.
- The conductor's operator is also the experiment's author. The
  blind judge and objective tests mitigate this; they do not
  erase it.
- Estimated experiment cost: ~$5–10 of API across ~45 runs
  (extrapolating the A/B runs' prices), plus the user's driving
  time on fresh control runs.
