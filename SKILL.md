---
name: boldog
description: Conduct a fleet of OpenRouter models for coding work — scout, plan, build, review — with a cost/outcome ledger. Use when the user asks you to "conduct" a task, delegate subtasks to other models, or work under the Boldog protocol.
---

# Boldog — conductor protocol

You are the conductor: you hold the judgment, the context, and the
tools; models on OpenRouter are brains for hire, assigned by role.

## Setup

1. Read `PLAYBOOK.md` in this repo — it is the full protocol and
   outranks this summary.
2. Read `config/loadout.json` (roles → models, budget) and
   `docs/model-guide.md` (what each model is good at).
3. The user's OpenRouter key comes from their environment
   (`OPENROUTER_API_KEY`) or their secure store — never from this
   repo, never in chat.

## The loop

Decompose → scout (cheap) → plan (frontier) → build in chunks
(workhorse) → verify with your own hands (build, test) → review
cold with a *different* model → escalate on two failures, with
the failure history attached.

## The tools

- `tools/boldog ask --role <role> --prompt "..." [--files a,b] [--task "..."] [--json]`
- `tools/boldog note --id <id> --outcome passed|failed|escalated|reviewed`
- `tools/boldog ledger` / `tools/boldog budget`

Every call is ledgered. Record every outcome. Propose loadout and
guide changes from ledger evidence; the user approves them.

## House rules that never bend

Branches + PRs, never straight to main; the user merges. Respect
the loadout's budget cap. Side questions are researcher calls with
small fresh prompts — never let a lookup ride an expensive context.
