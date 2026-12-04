# ADR-0011: An automated execution path, paper first, live only on evidence

- Status: **Proposed, DRAFT for the GP's decision (2026-12-04).** Merging this file records the
  proposal only. It does **not** amend SOUL.md or AGENTS.md, and it authorizes no order. Each
  live phase below takes effect only when the GP signs it, in a separately reviewed release.
- Requested by the GP on 2026-12-04: "full automatic mode and manual … should be for both",
  then "both" (paper-automatic now, and this draft for live trading).

## Context
SOUL.md makes Emporion "the compass, not the hand": paper-only, `trade_authorized=False` until the
GP decides, and no order placement without a separately authorized release (AGENTS.md). The GP
wants both manual and fully automatic modes. Cornell (2020) and Zuckerman's account of Medallion
both point the same way: a persistent edge is rare, and only out-of-sample measurement shows one.
So automation must earn its way from paper to live on the desk's own measured record.

## Decision (proposed): three modes, one switch, the same gates
| Mode | Who places the trade | Money at risk | Available |
|---|---|---|---|
| **Manual** (today) | The GP, in TOS, after reading the candidate | Yes, by the GP's hand | Now |
| **Paper-auto** | The desk, in the paper ledger only, on every candidate that passes all gates | **None** | Now (rollout items P1–P2) |
| **Live-auto** | The desk, through a broker API, under the hard limits below | Yes | Only after every Phase-2 condition is met **and** the GP signs |

All three modes use the same candidates, the same risk gates and the same 2%-of-equity max-loss
rule (SOUL rule 7). Automation never loosens a gate.

## Phase 1: paper-auto (inside today's charter)
- Every nightly candidate that passes every gate is entered in the append-only paper ledger at
  the executable bid (not mid), less commissions, sized by the 2% rule. It follows the GP's wheel
  (SOUL rule 8): ~30–45 DTE cash-secured puts ~10% OTM; assignment becomes paper stock, then a
  covered call.
- Settlement uses real end-of-day closes only; a missing close leaves the row open, never guessed.
- Every row: `trade_authorized: False`, `basis: PAPER_*`, reason codes, inputs to reproduce it.

## Phase 2: conditions before any live order (all required; the numbers are the agent's
proposal, and the GP sets the final values)
1. **Evidence:** at least 100 closed paper trades over at least 6 months, measured out of sample
   and net of costs, with a 95% interval on mean return per trade that excludes zero, and beating
   a naive mechanical baseline (for example, the same wheel on SPY without the score). Reported
   with VERIFIED/VALIDATED labels and an independent statistical review.
2. **Data:** real-time (not delayed) quotes for any instrument the desk would trade, under a
   licence that allows automated use. ADR-0008 C3 stays: no probability claims on delayed data.
3. **Broker access:** an API path that allows orders for the GP's account. Today the Schwab
   integration is market-data-only; whether and how its order endpoints can be enabled for this
   app is **unknown and must be confirmed with Schwab**. Credentials stay server-side.
4. **Risk engine as a hard stop:** the deterministic, separately versioned risk component
   (including the authoritative Risk of Ruin value) is checked before every order and can only
   block. No agent computes, estimates, overrides or substitutes it.
5. **Hard limits in code, outside any agent's reach:** the 2% max loss per position; a daily and
   a weekly loss limit that halt trading; a maximum number of open positions; defined-risk or
   cash-secured structures only; no naked short calls.
6. **Kill switch:** one GP action (console and phone) that cancels open orders and halts the
   automation; it is tested in every release.
7. **Human confirm first:** for the first live stage, every order waits for the GP's one-tap
   confirm. Unattended orders come only in a later, separately signed stage.
8. **Compliance review:** the account's options approval level, pattern-day-trader and
   margin rules, and any disclosure obligations, reviewed before the first live order.
9. **Charter change:** SOUL.md and AGENTS.md amended by the GP to name the live-auto mode and these
   limits. Agents may draft that change; only the GP adopts it.

## Never, in any mode
- An agent calculating, estimating, modifying or substituting the Risk of Ruin value.
- Weakening, defaulting or bypassing a failed risk or compliance gate to get an order out.
- Trading on probabilities derived from delayed data.
- Brokerage balances, positions or account identifiers in the browser, public API, logs, PRs or
  Matrix/Hermes.

## Consequences
- Manual stays the default. Paper-auto starts producing the evidence Phase 2 needs.
- If the paper record does not show a measured edge, live-auto does not start, and the desk says
  so plainly (SOUL rule 9).

## References
- Cornell, B. (2020). Medallion Fund: The Ultimate Counterexample? *JPM* 46(4), 156–159.
- Zuckerman, G. *The Man Who Solved the Market*. Penguin.
- SOUL.md rules 3, 4, 6, 7, 8; AGENTS.md execution boundary; ADR-0008 C3; ADR-0009.
