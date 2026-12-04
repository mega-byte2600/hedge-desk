---
name: desk-loop
description: Orchestrates the issue-185 rollout one backlog item per iteration (docs/DESK_ROLLOUT_PLAN.md) - picks the next unblocked item, runs its skill sequence, gates it, requests independent review for model changes, and opens a PR. Use as /loop /desk-loop, or /desk-loop status.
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
   VERIFIED/VALIDATED labels. **Never merge:** the GP merges (CLAUDE.md).
7. **Report** one line: item, PR, test and coverage delta, next item.

Stop when every remaining item is in review or blocked on the GP, or when a gate gets worse
with an unknown cause.
