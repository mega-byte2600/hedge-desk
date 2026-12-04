---
name: bsm-engine
description: Build, verify and use the Black–Scholes PDE engine (ADR-0009): closed-form price and Greeks, implied vol, Crank–Nicolson PDE solve, American early exercise, PDE-residual self-check, and the fat-tail model-risk check. Use for any change to option pricing, Greeks, IV, assignment risk or the premium panel's model outputs. Modes - build, verify, explain <contract>.
---

# bsm-engine: the equation, implemented and verified

Governing decision: `docs/architecture/ADR-0009-black-scholes-pde-engine.md`. Primary source:
Black & Scholes (1973), *JPE* 81(3):637–654. Limits: Weatherall; Voigt. Discipline: Zuckerman;
Cornell (2020).

## Invariants
1. **The equation is the test.** Every priced contract passes Θ + rSΔ + ½σ²S²Γ − rV ≈ 0
   (tolerance stated), and the numerical PDE solution matches the closed form for European
   options.
2. **Exact reference cases:** Hull examples (cited by number), put–call parity, Greek identities,
   American ≥ European with convergence under grid refinement. Deterministic, no network.
3. **Reference-only probabilities** on delayed data (ADR-0008 C3). **Never** compute, estimate or
   substitute the Risk of Ruin value. `Decimal` at money boundaries.
4. **Independent review** for every change (AGENTS.md). The author never approves.

## Modes
- **`build`:** `/kickoff` → `/build` with test-driven development in this order: closed form and
  Greeks → IV solver → Crank–Nicolson European solve (must match the closed form) →
  American put (PSOR or penalty) and exercise boundary → model-risk check (empirical tail
  versus model tail).
- **`verify`:** run the reference cases, the PDE-residual sweep over an (S, t) grid, and the
  convergence table (grid 50 → 400). Paste the table into the PR.
- **`explain <contract>`:** for one candidate, show price, Δ, Γ, Θ/day, vega, IV versus
  realized, assignment boundary and the model-risk ratio, with the plain-language limits.
