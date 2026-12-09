# Boldog

**A Maia in orc shape.**

In Tolkien's early Lays, Boldog is a spirit — a Maia — in the form of
an orc, sent to lead orcs from within. A higher intelligence inside
the orc world, steering it.

That's the architecture here. **Boldog is a protocol and a small
toolkit that lets an AI agent (the conductor) direct a fleet of
models on OpenRouter**: the conductor decomposes the work, assigns
each subtask a role — scout, planner, builder, reviewer — picks the
model for the role from a loadout it can justify from a ledger, runs
the loop itself (apply, build, test, feed the failures back), and
escalates when a model fails. The models are brains for hire; the
conductor has the hands, the context, and the accountability.

## Why not route inside the terminal?

This project is the sibling of [budi-orc](https://github.com/dbudimir/budi-orc),
which routes prompts inside an OpenCode session. Field data from
that project showed the costs live in the *session*, not the routing:
per-model prompt caches make switching expensive, every question
inherits the whole transcript, side questions pay frontier prices
with 500k tokens of context attached. Move the orchestrator out of
the session and those costs don't get managed — they dissolve.
Every call gets exactly the context its subtask needs. A side
question is a fresh ~2k-token call, not a mechanism.

The full reasoning, the trade-offs, and the experiment that decides
whether this earns its place: [docs/design.md](docs/design.md).

## The pieces

| File | What it is |
|---|---|
| [PLAYBOOK.md](PLAYBOOK.md) | The protocol, written for the conductor (an AI reader). Process, gates, escalation, ledger discipline. |
| [docs/design.md](docs/design.md) | The full design exploration: the inversion, roles, Jev's place, refinement loop, sub-conductors, open questions. |
| [config/loadout.json](config/loadout.json) | Roles → models. The conductor's picks; per-project overrides allowed. |
| [docs/model-guide.md](docs/model-guide.md) | What each model is actually good and bad at — seeded from benchmarks, corrected by the ledger. |
| [tools/boldog](tools/boldog) | The CLI that makes the playbook executable: `ask`, `ledger`, `budget`. Stdlib-only Python. |
| [SKILL.md](SKILL.md) | Installable skill so any Muse can adopt the protocol: "conduct this repo." |

## Quickstart

```bash
export OPENROUTER_API_KEY=...        # your key; it never enters the repo
tools/boldog ask --role scout --prompt "List the files that implement X and what each does" --files src/
tools/boldog ledger                  # what was called, what it cost
tools/boldog budget                  # spend vs the monthly cap
```

Every `ask` appends to the ledger (`~/.local/share/boldog/ledger.jsonl`):
model, role, tokens, cost, and — once the conductor records it —
the outcome. The ledger is the evidence the loadout and guide are
refined from. Nothing in this repo holds a key.

## Status

Stood up Dec 9, 2026. Design doc complete; CLI is a working v0
(`ask` + ledger + budget). Next: the controlled experiment in
docs/design.md §8 — one real task, conductor-style, measured
against the in-session baseline.

## License

MIT.
