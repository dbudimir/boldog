# Model guide

What each model is actually good and bad at — the conductor's
evidence base for role assignment. Seeded from published benchmarks
(Artificial Analysis via OpenRouter, Dec 4, 2026) and the budi-orc
field harvests; **corrected over time by this project's ledger**,
which outranks folklore. Entries are short on purpose: a claim, the
evidence, the implication.

## Frontier / planner tier

- **meta/muse-wonder** — Intelligence Index 44 (vs Grok 4.7's 35);
  context 1.05M; $4/M in, $20/M out, but cached input $0.20/M —
  the cheapest cache reads in class. Engineering index 50.
  *Use for: planning, hard reasoning, high-stakes review.*
- **anthropic/claude-opus-5.5** — the budi-orc frontier default;
  proven on long, tool-heavy work in the field harvests. Expensive;
  its cost in-session was mostly cache churn, which the conductor
  doesn't pay. *Use for: planner default, escalation target.*

## Workhorse / builder tier

- **anthropic/claude-sonnet-5.5** — the field-proven workhorse:
  reliable codegen, follows plans, good failure behavior.
  *Use for: builder default.*
- **x-ai/grok-4.7** — FrontierCode-AA 2.0 28.9% (vs Wonder 27.9%):
  coding-par with the frontier at $2/M in, $6/M out; cache writes
  free. Intelligence Index 35 — don't ask it to plan. *Use for:
  high-volume building where the plan is tight.*

## Scout tier

- **deepseek/deepseek-v4.1-flash** — in the field: standalone scout
  tasks ran 12 steps for $0.014. Weak at judgment, strong at
  extraction. *Use for: scouting, lookups, side quests — anything
  whose context should be small and fresh.*

## Reviewer note

- **google/gemini-4-neon** — authored a shipped Earshot feature
  (plan 22) through the conductor loop for $0.65 total project
  spend; clean Swift generation, follows a spec. Its value here is
  being *not the builder*: a cold reader from a different family.
  *Use for: reviewer default.*

## Rules of thumb (from the harvests, not the benchmarks)

- Context size is a property of the *call*, and the conductor
  controls it: keep scout/researcher prompts small and fresh.
- The expensive failure mode is a cheap question in an expensive
  context. If a prompt needs no history, give it no history.
- A model's benchmark rank matters less than its ledger record in
  *your* repos. When the two disagree, believe the ledger.
