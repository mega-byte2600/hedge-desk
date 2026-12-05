# Rollout plan: Black–Scholes PDE engine + Desk 5 forensic lens (issue #185)

Driver: `/loop /desk-loop`. Decisions: ADR-0009 and ADR-0010 (Proposed; the GP accepts).
Status values: `todo`, `review` (PR open), `done` (merged by the GP), `gp` (needs the GP).

## A. The equation (ADR-0009)
| ID | Item | Depends | Acceptance (measured) | Status |
|---|---|---|---|---|
| E1 | Closed-form BSM with dividend yield q: price, Δ, Γ, Θ, vega, ρ; IV solver (Newton + bisection, reason codes) in `hedge_desk/options/bsm.py` | — | Hull reference cases exact to 1e-4; put–call parity; Greek identities; PDE residual below 1e-6 on an (S, t) grid; IV round-trip | done |
| E2 | Crank–Nicolson PDE solver (log grid, Rannacher start-up) for European options | E1 | Matches the closed form within 1e-3 at grid 400; convergence table in the PR | done (#188) |
| E3 | American put by PSOR or penalty: price, early-exercise boundary, early-exercise premium | E2 | American ≥ European everywhere; boundary monotone in time; converges under refinement; reference value within tolerance | done (#188) |
| E4 | Model-risk check: model tail versus empirical tail per strike; excess kurtosis (Weatherall, Voigt) | E1 | Seeded fixtures with a known answer (lognormal reads CONSISTENT, Student-t reads UNDERSTATES; false alarms 3.5–4.5% over 200 seeds at 1, 5 and 21 days; a +10–30%/yr drift no longer reads as a fat tail, at 0.5%); plain language: "happened ×N as often as a constant-volatility model predicts", with the vol-clustering caveat. **Changed 2026-12-04:** real SPY history cannot be committed (Yahoo data is `redistribution_allowed=False`), so the real-data run happens at run time from the EOD feed and is reported, not committed | review |
| E5 | Use it: premium candidates show Θ/day, Δ, Γ, vega, IV versus realized, assignment boundary and model-risk ratio (reference-only labels) | E1–E4 | Dashboard and console tests; scorecard green; independent review APPROVE | review (E5a, data) |
| E5b | Show the E5a model block on the premium panel and Desk call (reference-only labels, the vol-clustering caveat next to any ×N) | E5a | Web tests, screenshot, `/web-perf` | review (PR stacked on E5a) |
| G1 | The GP decides: fetch ~3 years of EOD closes for chain underlyings so the model-risk check has enough history (today 3 months: it reads INSUFFICIENT_HISTORY). Changes an established fetch (CarpeDATA) | — | **GP yes** | gp |

## B. Desk 5, grounded in Burry (ADR-0010)
| ID | Item | Depends | Acceptance | Status |
|---|---|---|---|---|
| D1 | `/carpedata onboard sec_xbrl`: new SEC company-facts adapter (keyless, User-Agent, ≤10 req/s, 403/429 stop, cache with as-of) | — | Hermetic fixture tests (200, 403, 429, 5xx, schema drift, stale); existing SEC client untouched | review |
| F1 | The 7 forensic signals from XBRL, each with accession, period, concept, Burry method link and benign explanation | D1 | Fixture tests on real dated filings for each signal; no composite score (test asserts its absence) | todo |
| F2 | `validate`: a hindsight back-check of signals before documented past short outcomes, labelled hindsight | F1 | Report in `docs/research/desk5/`; independent review | todo |
| F3 | `desk5-short-case` pipeline: watchlist check → signals → evidence → thesis/counter → reference defined-risk put (E1) → ADR-0007 gate | F1, E1 | End-to-end test reaching INCOMPLETE or READY with reason codes; `trade_authorized` is always False | todo |
| F4 | Desk 5 UI: signal table, filing links, counter-thesis prompts, reference put expression, completeness status | F3 | Web tests, screenshot, `/web-perf` | todo |
| W1 | `method-watch` loop over the Cassandra Unchained RSS: new free methods become leads in `docs/research/desk5/method_leads.md` | — | Runs; no copied text; leads link the posts | todo |

## C. Automation (ADR-0011, the GP's "both", 2026-12-04)
| ID | Item | Depends | Acceptance | Status |
|---|---|---|---|---|
| P1 | Paper-auto wheel: every candidate passing all gates is entered in the append-only paper ledger at the executable bid less commissions, sized by the 2% rule; CSP ~30–45 DTE ~10% OTM; assignment becomes paper stock, then a covered call; settled on real closes only | E5 | Deterministic fixture tests (entry, settle, assignment, covered call, missing close stays open); every row `trade_authorized: False`; independent review | todo |
| P2 | Evidence report: out-of-sample paper results net of costs with a 95% interval, against a naive mechanical baseline | P1 | Report with VERIFIED/VALIDATED labels; independent statistical review | todo |
| L0 | The GP decides ADR-0011 Phase 2 (live-auto): the thresholds, broker access, charter change | P2 | **GP only.** No live-order code is written before this | gp |
