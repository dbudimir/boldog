# Boldog — design

**Date:** Dec 9, 2026
**Status:** Design v1, written the day the repo stood up. The
companion protocol for conductors is [PLAYBOOK.md](../PLAYBOOK.md);
this document is the reasoning behind it.

**The idea in one line:** instead of routing prompts inside a
terminal session (budi-orc), put the orchestrator where the
judgment already lives — the agent itself — and let it direct a
fleet of OpenRouter models by role, with a ledger as its memory
of what works.

---

## 1. The evidence this is grounded in

This is not a hypothetical. The atomic unit already ran,
uncontrolled, on Dec 9, 2026:

- **Earshot plan 22** was authored by `google/gemini-4-neon`
  through the OpenRouter connector ("Option A": the model authors,
  the conductor applies, audits, and loops review findings back).
  Total model cost **$0.65**. A shipped feature came out the other
  end for cents.
- The same day, Gemini ran a 55-minute chain inside an OpenCode
  session for $0.77 — the best in-session switch discipline yet,
  but still inside a session, paying session prices.

And the problems this escapes are measured, not assumed, from the
budi-orc field harvests (Dec 7–8, 2026):

- **The 500k-context scout pathology** (three sightings): a
  session's context grew to ~500k cache-read tokens per step, and
  a closing scout task ran inside that transcript at ~$0.026/step
  instead of ~$0.001 fresh.
- **The switch tax is cache write:** at 18 observed model
  transitions the incoming model wrote 32k–55k tokens (avg ≈ 40k)
  before reading cheaply; caches are per-model with a 5-minute TTL.
- **The bar any replacement must respect:** the profile-4
  stuck-user control averaged **$0.166** per task run; the routed
  treatment averaged $0.304, mostly switch churn.

## 2. The inversion — and why it's powerful

budi-orc's hardest problems were never really about routing. They
were about living inside someone else's session: per-model prompt
caches that make switching expensive, a transcript every question
inherits whether it needs it or not, child sessions whose answers
had to be fished out of event streams, delivery with no UI surface
to deliver through.

Move the orchestrator out of the terminal and into the agent, and
those problems don't get solved — they **dissolve**:

- **No session cache to protect**, because there is no session.
  Every model call gets a fresh context the conductor assembles
  for exactly that subtask.
- **The 500k-context scout pathology can't happen.** A lookup
  gets a ~2k-token prompt, period.
- **Side quests stop being a mechanism.** A side question is just
  another API call made while the main work continues.
  "Admission" becomes ordinary judgment about what enters the
  working context, instead of a gate that had to be engineered.
- **Delivery is native.** The conductor already talks to the
  user, shows diffs, and opens PRs. There is no badge/toast/panel
  problem.
- **Cross-model review becomes possible.** The reviewer can be a
  *different* model than the builder — a genuinely new capability,
  not a ported one.

## 3. How it works

**The unit is the loop already proven:** the conductor feeds a
model the relevant code, the model writes, the conductor applies,
builds, tests, and loops the failures back.

**Roles instead of tiers.** A router chooses a tier; a conductor
assigns a role (see `config/loadout.json`):

| Role | Job | Default |
|---|---|---|
| Scout | Map the repo, find the files, extract relevant code | DeepSeek Flash |
| Researcher | Standalone lookups — the side quests | DeepSeek Flash |
| Planner | Turn the scout's map into a buildable plan | Opus 5.5 |
| Builder | Implement against the plan, in chunks | Sonnet 5.5 |
| Reviewer | Read the diff cold, against the plan | Gemini 4 Neon |

**The process the conductor enforces:** scout → plan → build →
verify → review, with gates where the user wants them (approve
plans above a size the user sets; branches + PRs, never straight
to main; the user merges). The review step is a **judge gate** in
the prior art's useful term (§11): a peer model grading the
output against the plan's acceptance criteria, pass/fail with
reasons — named and default-on, not an afterthought.

**Escalation replaces confidence-gating.** A builder that fails
its verification twice is escalated to the planner-tier model
*with the failure history attached*. The signal is "did it pass,"
not a probability estimate.

**Fan-out.** Three builders on three independent files in
parallel; scouts researching while a build runs. A single
terminal session is serial by nature; a conductor isn't.

## 4. Sub-conductors (tracked design thread — do not lose)

The conductor's own context is the new bottleneck: on a very
large task, one conductor holding the whole project state becomes
the constraint the session used to be.

The answer is recursion. The conductor spawns **sub-conductors**
— child agents, each given a subsystem, a budget, and the
playbook — and takes back only their summaries, diffs, and ledger
excerpts. Sub-conductors run their own model fleets under the
same rules; escalation crosses levels (a sub-conductor's repeated
builder failure escalates first within its fleet, then to the
parent conductor's judgment).

Open questions parked here deliberately: how deep the recursion
may go before coordination costs eat the gains; how ledgers merge
(child ledgers roll up into the parent's, namespaced by task); and
what a sub-conductor's autonomy envelope is (it should be strictly
narrower than its parent's). This thread is tracked because it is
the known scaling limit of the whole design — revisit it when the
first task arrives that one conductor can't comfortably hold.

## 5. Jev's role — smaller, and different

There is no raw user prompt to route anymore — the conductor
decomposes the work, so it already knows what shape each subtask
is. Jev becomes an **optional second opinion**, not the router:

- classifying a genuinely ambiguous subtask;
- grading whether a diff satisfies the plan (cheap, consistent
  verification, where consistency matters more than judgment).

At ~$0.00003/call it is nearly free insurance. Honest assessment:
the conductor's own judgment probably makes it redundant for
routing. Its niche is verification.

## 6. Guidance and refinement — four artifacts

All refinable, all versioned, all evidence-driven:

1. **Loadout** (`config/loadout.json`) — roles → models, the
   user's picks. Per-project overrides allowed.
2. **Model guide** (`docs/model-guide.md`) — what each model is
   actually good and bad at, seeded from benchmarks, corrected
   by the ledger.
3. **Ledger** (`~/.local/share/boldog/ledger.jsonl`) — every
   call: model, role, tokens, cost, outcome (passed first try?
   escalated? reviewed clean?). The flat JSONL is v0; the v1
   direction (§11) is per-task job folders — input, output,
   trace, gate result — so a whole task can be replayed and
   audited, not just totaled.
4. **Process templates** — per task type (feature, bugfix,
   refactor, research): which roles, which gates, which checks.

**The refinement loop is the interesting part.** budi-orc's rules
could never learn, deliberately. Here learning is safe, because
it runs on evidence and through the user: a periodic ledger
review produces *proposed* guide and loadout changes, the user
approves them, and model choices measurably improve on the
user's repos instead of on benchmark folklore. After a month,
the ledger answers questions no benchmark can: which model
actually writes Swift that compiles in *this* codebase.

## 7. The repo for other people's agents

The deliverable isn't a plugin — it's a **protocol plus a small
toolkit**, and this repo is it:

- **PLAYBOOK.md** — the protocol written for an AI reader:
  imperative, self-contained — the process, the gates, the
  escalation rules, the ledger discipline.
- **The loadout and guide as data files**, forkable and tunable
  per user.
- **The `boldog` CLI** (`tools/boldog`) — wraps OpenRouter and
  makes the playbook executable instead of aspirational:
  `ask` (by role or model, with files), `ledger`, `budget`.
  `--json` throughout — the agent-native pattern (CLI + JSON +
  skill) proven by the budi-kit work.
- **SKILL.md** — so it installs as a skill: a user tells their
  agent "conduct this repo," and it follows the playbook.
- **Keys stay with each user** (environment or their own secure
  store; never in the repo). Budgets and autonomy levels are
  config — suggest-only → PR-ready.

Because the playbook is versioned in a repo, improvements
propagate: every user's conductor pulls the refined guide.

## 8. The honest trade-offs

- **In-terminal still wins on flow.** The model *is* the session
  there — streaming, tools native, zero shuttling. The conductor
  loop is turn-based; the models are brains without hands, and
  the conductor is the hands, one generation at a time.
- **Judgment is softer than deterministic rules.** The ledger
  and the gates are the counterweight, but they're discipline,
  not guarantees.
- **The conductor's context is the new bottleneck** on very
  large tasks (mitigated by sub-conductors, §4, not eliminated).
- **The cost profile changes shape.** No more cache-write switch
  tax — but every subtask pays fresh-context assembly, and the
  conductor's own tokens are part of the bill. The ledger has to
  count those too, or the comparison is dishonest.
- **They coexist fine.** budi-orc for interactive flow; the
  conductor for handed-off work. Trying the conductor does not
  require killing budi-orc.

## 9. The first experiment (controlled, not a leap)

Plan 22 was the uncontrolled version. The controlled one:

1. **Pick one real task** — small, sized so both approaches are
   plausible.
2. **Run it conductor-style** with loadout + guide + ledger on.
   Record: total cost (including the conductor's own tokens),
   wall-clock time, test results, review findings.
3. **Compare against the in-session counterfactual**, using the
   harvests and the $0.166 profile-4 bar as the baseline, not
   vibes.
4. **Decide on the numbers.** Success = matching in-session
   quality at comparable or lower all-in cost, with a ledger
   complete enough to audit.

## 10. Open questions

- Right autonomy default for other users: suggest-only, or
  PR-ready with gates?
- Does the conductor need Jev at all, or is Jev purely a
  verification tool here? (§5)
- Where does the ledger live for multi-project use — per user,
  per project, or both? (v0: per user, tagged by project.)
- What happens to budi-orc's decision 33 (side sessions +
  hysteresis) if the conductor works? Unnecessary for handed-off
  work; interactive sessions would still want it. The two tracks
  answer different questions.

## 11. Prior art

Checked Dec 9, 2026 — the design space is converging, and two
projects mark the edges of it.

**M.U.S.E orchestration** (A-C-I-SOFTWARE-AND-DEVELOPMENT/M.U.S.E;
a Hermes-based agent CLI — not Meta Muse, despite the name). An
orchestrator decomposes a goal into Kanban cards and assigns each
to a **profile**: a named worker process with its own model,
tools, and skills (`researcher` on a 405B open model, `engineer`
on Sonnet, `reviewer` on GPT-5). Every card passes validation
gates — schema, policy, and a **judge gate** where a peer model
grades output against acceptance criteria — into an append-only
decision ledger, with retry → reassign → escalate-to-human
recovery (approve / deny / defer, deliberately only three
options) and a prompt-to-PR flow. The overlap with Boldog is
real: decomposition, profiles ≈ roles, peer-model judging,
ledgers, escalation ladders.

What Boldog takes from it:

- **The judge gate as a named, default-on step** (§3) — review
  was in the process; naming it a gate with acceptance criteria
  makes it auditable.
- **Per-task job folders** — each card keeps its input, output,
  tool trace, and gate result in one folder. A richer audit
  trail than a flat ledger, and the CLI's v1 direction (§6).

What Boldog deliberately does differently:

- **The conductor is the user's own agent** — with their memory,
  relationships, and house rules — not a spawned orchestrator
  process. The protocol is the product; the platform is whatever
  agent adopts it.
- **Workers in the base loop are stateless calls**, not
  processes. Full agent workers exist one level up, as
  sub-conductors (§4), where their cost is justified.
- **Escalation goes to a stronger model before it goes to the
  human.** The human's three options are reserved for the gates
  that are actually theirs.
- **The fleet re-tunes itself from the ledger** (§6). Their
  profiles are static config; ours are hypotheses the evidence
  revises, with the user's approval.

**muse-code-openrouter** (xhluca) — a loopback adapter that lets
the Muse Code CLI spend an OpenRouter key and switch models
mid-session. Not orchestration: model *access* plumbing inside a
harness, closer to budi-orc's neighborhood than Boldog's. Noted
because the ingredients look similar from a distance; nothing to
adopt, and a useful reminder that "uses OpenRouter" is not the
idea — the conductor is.
