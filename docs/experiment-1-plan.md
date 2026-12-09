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

- **Profiles 1–4** with their exact briefs: builder feature,
  researcher, incident debugging, planner-escalation — against
  the mock storefront fixture, whose own test suite is the
  objective scorer (including S22's genuine bug: `cartTotal`
  ignores quantity).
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
- **Phase 1 — rehearsal (unscored).** Profile 2 once through the
  conductor loop to shake out mechanics. Result discarded.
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

## 7. Honest limits

- n=3 is directional evidence, not statistical proof; the A/B
  runs swung ~15% between repeats. The memo will say so.
- The conductor's operator is also the experiment's author. The
  blind judge and objective tests mitigate this; they do not
  erase it.
- Estimated experiment cost: ~$5–10 of API across ~45 runs
  (extrapolating the A/B runs' prices), plus the user's driving
  time on fresh control runs.
