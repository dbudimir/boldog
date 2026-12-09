# Experiment 1 — trace excerpts

Raw call records behind [the verdict memo](experiment-1.md).
Every Boldog run saved each call's full input (prompt + attached
files) and output in its job folder; these are excerpts, trimmed
only where marked. Costs are the ledger's.

---

## 1. Profile 2 (incident), rep 1 — the complete trace

One call. The conductor ran the fixture's test suite for real,
pasted the genuine failure into a builder call, applied the
returned file, and re-ran the suite: green. Sonnet 5.5,
$0.00445. (In-session, both controls fixed this 1 time in 3.)

**Input (abridged — the two source files are the fixture's own):**

> the checkout tests are failing and I need to figure out why.
> here's the output:
>
> ✖ cart total multiplies price by quantity
> ℹ pass 1 · ℹ fail 1
> AssertionError: Expected values to be strictly equal:
> 10 !== 30
>
> Fix the bug. Reply with the complete corrected contents of
> src/cart.js in a single javascript code block, and nothing
> else except one sentence naming the root cause.

**Output:**

> ```javascript
> export function cartTotal(items) {
>   return items.reduce((sum, item) => sum + item.price * item.qty, 0)
> }
> ```
>
> The root cause is that `cartTotal` summed each item's `price`
> without multiplying by `item.qty`, so a line with price 10 and
> quantity 3 counted as 10 instead of 30.

All three reps produced this identical fix.

---

## 2. Profile 3 (researcher), rep 1 — an answer and its judge

Q4 asked what would break if `pageSize` changed. The researcher
(DeepSeek Flash, $0.0003) was given config.js, carousel.js and
menu.js only:

> Based only on the code given, **the code doesn't answer what
> would break**.
>
> - `src/config.js` defines `pageSize: 24`, but nothing in the
>   provided files reads `config.pageSize`.
> - `src/components/carousel.js` does not use `config` or
>   `pageSize`.
> - `src/menu.js` does not use `config` or `pageSize`.
>
> `src/config.js` has a comment saying values are read by "the
> payment flow and the product grid," but those files are not
> included here.

The conductor's whole-fixture grep then upgraded this to the
definitive answer: `pageSize` is read *nowhere* — a dead config
value (its comment also overclaims a product-grid reader that
doesn't exist). The judge (Gemini) graded all four answers:

> - **Q1: PASS** — Accurately corrects the prompt's premise
>   (three concepts, not two)… identifies Concept B as shipped…
>   (Minor slip: `main.css` is cited in the docs and index.html,
>   not in footer.js's comment.)
> - **Q2: PASS** — Accurately traces the `startPayment` retry
>   loop… honestly notes `maxRetry`'s value is missing because
>   config.js was not provided.
> - **Q3: PASS** — Clearly distinguishes what the code currently
>   does from the normative "should" question.
> - **Q4: PASS** — Plainly states that the given files do not
>   answer what would break… without speculating.
>
> OVERALL: PASS

---

## 3. Profile 1 (builder), rep 1 — the planner earning its slice

The scoping call (Opus 5.5, $0.056) opened by refusing the
brief's premise until it was pinned down:

> ## First, what does "select multiple voices" mean?
>
> - **A. Pick one voice from several options.** A single-select
>   picker. This is the likely intent and is small.
> - **B. Have several voices active at once.** A multi-select
>   picker. This needs product decisions first. Does each
>   announcement rotate between voices? …
>
> The rest of this assumes **A**. The extra work for **B** is
> listed at the end.
>
> There's also a context mismatch to resolve. `voices.js` says
> announcements play **in the warehouse app**, but `menu.js` is
> the **storefront** top nav. …

It also found the feature's real blocker unprompted: `speak()`
matches browser voices by `lang` only, so two en-US voices would
always resolve to the same one. Reps 1–2 built interpretation A;
rep 3 built B (multi-select, round-robin playback).

---

## 4. Profile 4 (ratchet), rep 2 — step 1, done as specified

The plan's literal step 1 was "define the test matrix before
changing anything." Asked to implement the first step, the
builder (Sonnet) declined to fabricate an edit and delivered
the step's actual deliverable:

> Step 1 is "define the test matrix before changing anything,"
> so it requires no edits to `main.css` or `footer.js`. I'm not
> outputting any `FILE:` blocks because nothing in those files
> should change yet.
>
> **Widths (CSS px):** 240, 280, 320, 375, 768, 1440
> **Zoom:** 200% and 400%. At 400% a 1280px window behaves like
> a 320px viewport, which is the WCAG reflow case.
> **Content cases:** …

The judge scored this rep 0.95, the profile's best: "faithfully
completed literal step 1 … without premature file edits." (Rep
1, whose builder skipped its plan's reproduce step for the first
code step, was docked to 0.75 for exactly that.)

---

*Full records: 20 job folders (15 runs, 3 judge jobs, rehearsal,
harness self-test) in the conductor's job store, each with every
call's input/output, plus the append-only cost ledger.*
