---
name: desk5-short-case
description: End-to-end Desk 5 short-research case for a symbol on the GP's watchlist - forensic signals, filing evidence, dated short interest, catalyst, counter-thesis, invalidation, borrow status, and a reference-only defined-risk put expression priced by the BSM engine - ending at the ADR-0007 completeness gate and independent human review. Use when the GP asks for a short case or a watchlist symbol shows forensic signals.
---

# desk5-short-case: from lead to a reviewable case

## Sequence (each step's output is the next step's input)
1. **Watchlist check:** the symbol must be on the GP's watchlist (AGENTS.md: the only research
   input). Otherwise stop.
2. **`/burry-forensics scan <symbol>`:** the signals table with filing evidence.
3. **Evidence:** SEC filing references, a dated FINRA short-interest report, and independent
   corroboration (the ADR-0007 source types).
4. **Thesis and counter-thesis:** the bear thesis cites signals by name. The counter-thesis
   addresses every signal's benign explanation, plus the "Generals" risk (narrative stocks
   stay strong in sell-offs).
5. **Catalyst, timing and invalidation:** dated events (filings, earnings, lockups) and explicit
   thesis-invalidation conditions.
6. **Reference expression (`/bsm-engine explain`):** a long put or put spread with max loss =
   premium, shown against the 2% rule using demo equity. Not an order; `trade_authorized=False`.
7. **Gate:** `review_short_research()` must return `READY_FOR_INDEPENDENT_REVIEW`. Incomplete
   stays incomplete.
8. **Independent review:** a human, or a separate agent session, reviews the case. The author
   never advances it.
