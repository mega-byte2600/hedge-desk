# ADR-0009: Black–Scholes PDE engine (pricing, Greeks, implied vol, American exercise)

- Status: Proposed (2026-12-04). The GP accepts. Issue #185.
- Source the GP named: Veritasium, *The Equation That Beat Wall Street*
  (https://www.youtube.com/watch?v=A5w-dEgIU1M). It presents the Black–Scholes PDE:

  ∂V/∂t + rS ∂V/∂S + ½σ²S² ∂²V/∂S² − rV = 0

## Context
The desk uses one piece of this equation: N(d2) in `hedge_desk/risk/win_probability.py`
(model 2.0.0, with the Hull 15.6 and 17.1 reference cases). It has no Γ, Θ, vega or ρ, no
numerical solution of the PDE, and no American (early-exercise) pricing. The GP's wheel sells
cash-secured puts (SOUL rule 8), so early assignment is a real risk the desk cannot measure today.

## Decision
One deterministic, versioned engine, `hedge_desk/options/bsm.py` (model `bsm-pde-1.0.0`):
1. **Closed form** (Black–Scholes–Merton with continuous dividend yield q): price, Δ, Γ, Θ,
   vega and ρ for calls and puts. Implied volatility by safeguarded Newton (vega) with a bisection
   fallback, bounded and reason-coded on failure.
2. **The PDE itself, solved numerically:** Crank–Nicolson on a log-price grid with Rannacher
   start-up steps. European prices must match the closed form, so the engine verifies itself.
   **American puts** use projected SOR or a penalty method, which gives the **early-exercise
   boundary** and the early-exercise premium.
3. **PDE residual check:** at any (S, t) the engine verifies
   Θ + (r − q)SΔ + ½σ²S²Γ − rV ≈ 0 (the Merton form with dividend yield q; q = 0 gives the
   cited equation) to a stated tolerance. This is the equation, used as a test.
4. **Reference cases** (exact, deterministic): Hull (*Options, Futures, and Other Derivatives*,
   cited by example number only, not reproduced), put–call parity, the Greek identities, and
   the American put ≥ European put with convergence under grid refinement.

## How the desk uses it (research only)
- For each premium candidate: Θ per day, Δ and Γ exposure, vega, and IV versus realized
  volatility (the volatility edge already in the premium score).
- **Assignment risk** for the GP's short puts: the early-exercise boundary versus spot, and the
  American minus European premium.
- **Desk 5:** prices the *defined-risk* bear expression (a long put or put spread, where max loss
  = premium paid) for a complete short case. It is shown as a reference next to the 2% rule, not
  as a recommendation (ADR-0007).

## Boundaries (unchanged rules)
- Delayed-data outputs that are probabilities stay `REFERENCE_ONLY_DELAYED_DATA` (ADR-0008 C3).
- The Risk of Ruin value is never computed, estimated or substituted here (SOUL, AGENTS.md).
- Money in approval decisions uses `Decimal`. Model floats are converted at the boundary and
  quantized.
- It is a financial-model change, so it needs **independent review** before merge (AGENTS.md).
- Known limits are stated in the UI: constant σ and r, no jumps, no skew. Volatility smile is
  handled by using each strike's own IV, not a single σ.

## References the GP supplied, and the role each plays
| Reference | Role in this engine |
|---|---|
| Black, F., & Scholes, M. (1973). The pricing of options and corporate liabilities. *Journal of Political Economy*, 81(3), 637–654. https://ve42.co/BlackScholes | **Primary source** for the PDE, its no-arbitrage derivation and the closed-form solution the engine implements and verifies. |
| Weatherall, J. O. *The Physics of Finance: Predicting the Unpredictable*. Short Books. https://ve42.co/FinancePhysics | Lineage (Bachelier → Osborne → Thorp → Black–Scholes) and the **model-failure lesson**: models fail when their assumptions (normal or lognormal moves) fail. This is the basis for the model-risk check below. |
| Voigt, J. *The Statistical Mechanics of Financial Markets*. Springer. https://ve42.co/Springer | The **empirical stylized facts** Black–Scholes ignores: fat tails (excess kurtosis) and volatility clustering. They define what the model-risk check measures. |
| Zuckerman, G. *The Man Who Solved the Market: How Jim Simons Launched the Quant Revolution*. Penguin. https://ve42.co/GZuckerman | **Method:** data-driven hypotheses, small edges over many trials, relentless out-of-sample testing, risk control first. This matches the desk's paper ledger and calibration discipline. |
| Cornell, B. (2020). Medallion Fund: The Ultimate Counterexample? *The Journal of Portfolio Management*, 46(4), 156–159. https://ve42.co/Medallion | **Humility:** a persistent edge is the rare exception to efficient markets. The desk claims no edge it has not measured out of sample on its own paper ledger. |

## Model-risk check (from Weatherall and Voigt)
For each underlying, compare the Black–Scholes-implied probability of a move beyond each short
strike (using that strike's IV) with the **empirical frequency** of such moves over the same
horizon in the real price history (Yahoo end-of-day, already ingested). Report the ratio and the
sample's excess kurtosis. If the empirical tail is heavier than the model's, the desk says so in
plain words next to the candidate ("the model understates this tail by ×N"). This is a
reference-only, delayed-data output (ADR-0008 C3). It never feeds a gate or the Risk of Ruin.

### Model-risk check: as built (E4, after independent review, 2026-12-04)
- **The verdict uses realized volatility, not the strike's IV.** IV mixes the variance risk premium,
  today's volatility and drift, so a ratio against it cannot say whether the *shape* is wrong. The
  IV probability is shown next to it for reference and is never worded as "understates".
- The history's own drift is removed and replaced with the model's r − q − σ²/2 before counting;
  otherwise a stock that trended strongly reads as fat-tailed on one side.
- The effective sample size comes from a Newey–West long-run variance of the hit series (lag at
  least max(h, 20)), because windows overlap and volatility clusters.
- A ratio above 1 is worded as "happened ×N as often as a constant-volatility model predicts", with
  the caveat that time-varying volatility or fat tails can cause it; the check does not separate them.
