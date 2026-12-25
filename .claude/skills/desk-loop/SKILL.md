---
name: desk-loop
description: Orchestrates the issue-185 rollout one backlog item per iteration (docs/DESK_ROLLOUT_PLAN.md) - picks the next unblocked item, runs its skill sequence, gates it, requests independent review for model changes, and opens a PR. Two modes - auto (merges a green, independently approved item to main) and manual (stops at a ready PR). Use as /loop /desk-loop [auto|manual], or /desk-loop status.
---

# desk-loop: one item, fully gated, per iteration

1. **Sync** `main`, and skip items that already have an open PR or branch. Check recent
   commits for in-flight work on the same files (AGENTS.md: never push over other lanes).
2. **Measure:** run `python scripts/scorecard.py` and the full test suite; keep the numbers.
3. **Pick** the first `todo` item in `docs/DESK_ROLLOUT_PLAN.md` whose dependencies are done.
4. **Run its sequence:**
   - Engine items: `/bsm-engine build` → `/bsm-engine verify`.
   - Data items: `/carpedata onboard` (new adapter only; established links are frozen).
   - Desk 5 items: `/burry-forensics` → `/desk5-short-case`.
   - UI items: `/web-perf` plus a screenshot.
5. **Gate:** CI-equivalent locally (compileall, unittest with coverage ≥ 80%, web tests, lint,
   build_web, CLI smoke). For model or risk changes, an independent review in a separate
   session.
6. **PR** using `.github/PULL_REQUEST_TEMPLATE.md`, with pasted evidence and
   VERIFIED/VALIDATED labels.
7. **Land it, by mode** (see *Modes* below).
8. **Report** one line: item, PR, test and coverage delta, mode, merged or waiting, next item.

## Modes (the GP's standing order, 2026-12-04: "should be for both")

The mode is the argument (`/desk-loop auto`, `/desk-loop manual`). With no argument, use the
mode the GP last named in the session; if none, **manual**. The GP switches at any time by
saying "auto" or "manual"; "ship it / push it / merge it" about a ready PR means merge that PR now.

| | **auto** | **manual** |
|---|---|---|
| Build, gates, independent review, PR | same | same |
| Merge to `main` | the agent merges (squash) when **all** of the merge checklist hold | the agent stops at the ready PR and reports it; the GP merges, or says "ship it" |
| Next item | starts after the merge lands and `main` CI is green | starts on the next item that does not depend on the waiting PR |

**Merge checklist (auto, and "ship it" in manual). All must be true, measured, not assumed:**
1. GitHub CI **ran on the PR's current head SHA** and every check passed. Results on an older
   commit do not count. No run = no merge; investigate why.
2. Local gate green on that SHA (compileall, tests with coverage at or above the CI floor, lint,
   web tests, build_web, CLI smoke).
3. For any model, pricing, probability or data change: an **independent** reviewer (separate
   session or subagent with no part in the build) returned APPROVE on that SHA or on a parent
   whose later commits are docs-only.
4. The diff matches the item and contains no secrets, licensed payloads or account data.
5. Squash-merge via the REST API, then confirm `main` CI passes on the merge commit. If it fails,
   open a revert PR at once and stop the loop.

**Always back to the GP, in both modes (never auto-merged):**
- anything that touches the Risk of Ruin component, a risk or compliance gate, the 2% rule,
  `trade_authorized`, or adds order placement / brokerage access (SOUL, AGENTS.md);
- a change to an established provider connection (CarpeDATA do-no-harm) or a new paid provider;
- a change to this merge policy, CLAUDE.md, SOUL.md or AGENTS.md;
- a failed or skipped gate, a reviewer CHANGES verdict, or anything the agent is unsure of.
For these, post one line to the GP with the PR link and what needs a decision, and continue
with unrelated items.

Stop when every remaining item is in review or blocked on the GP, or when a gate gets worse
with an unknown cause.
