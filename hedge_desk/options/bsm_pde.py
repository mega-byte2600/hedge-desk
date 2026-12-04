"""The Black-Scholes PDE solved numerically (ADR-0009, items E2 and E3).

Solves the cited equation, in Merton form with dividend yield q,

    dV/dt + (r - q) S dV/dS + 1/2 sigma^2 S^2 d2V/dS2 - r V = 0,

on a uniform grid in x = ln S, marching in time-to-expiry tau = T - t:

    dV/dtau = 1/2 sigma^2 V_xx + (r - q - 1/2 sigma^2) V_x - r V.

* E2 European: Crank-Nicolson, with Rannacher start-up (four implicit-Euler quarter steps)
  to damp the payoff kink. It must match the closed form (``bsm.price``), so it verifies itself.
* E3 American put: the same scheme with the early-exercise constraint V >= max(K - S, 0),
  enforced each step by projected SOR (PSOR). It also returns the early-exercise boundary
  S*(tau), below which exercising now is optimal: this is the assignment risk on a short put.

Stdlib only and deterministic. It produces model values for research, not prices to trade
(ADR-0008 C3). It never computes, estimates or substitutes the Risk of Ruin value.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import List, Optional, Tuple

from hedge_desk.options import bsm

MODEL_ID = "bsm-pde-cn"
MODEL_VERSION = "1.0.0"


@dataclass(frozen=True)
class PdeResult:
    kind: str
    american: bool
    price: float
    delta: float
    gamma: float
    theta: float                       # dV/dt per year (calendar time)
    european_price: float              # same grid, no exercise constraint
    early_exercise_premium: float      # american - european (0 for European)
    boundary: Tuple[Tuple[float, float], ...] = field(default_factory=tuple)  # (tau, S*)
    grid: Tuple[int, int] = (0, 0)     # (space nodes, time steps)
    model_id: str = MODEL_ID
    model_version: str = MODEL_VERSION

    @property
    def theta_per_day(self) -> float:
        return self.theta / 365.0


def _thomas(a: List[float], b: List[float], c: List[float], d: List[float]) -> List[float]:
    """Solve a tridiagonal system (sub a, diag b, super c)."""
    n = len(d)
    cp, dp = [0.0] * n, [0.0] * n
    cp[0], dp[0] = c[0] / b[0], d[0] / b[0]
    for i in range(1, n):
        m = b[i] - a[i] * cp[i - 1]
        cp[i] = c[i] / m if i < n - 1 else 0.0
        dp[i] = (d[i] - a[i] * dp[i - 1]) / m
    x = [0.0] * n
    x[-1] = dp[-1]
    for i in range(n - 2, -1, -1):
        x[i] = dp[i] - cp[i] * x[i + 1]
    return x


def _psor(a, b, c, d, lower, x0, omega=1.2, tol=1e-10, max_iter=10_000) -> List[float]:
    """Projected SOR for the linear complementarity problem: A x >= d, x >= lower."""
    x = [max(v, lo) for v, lo in zip(x0, lower)]
    n = len(d)
    for _ in range(max_iter):
        err = 0.0
        for i in range(n):
            s = d[i]
            if i > 0:
                s -= a[i] * x[i - 1]
            if i < n - 1:
                s -= c[i] * x[i + 1]
            new = max(lower[i], x[i] + omega * (s / b[i] - x[i]))
            err = max(err, abs(new - x[i]))
            x[i] = new
        if err < tol:
            return x
    raise RuntimeError("PSOR did not converge")


def solve(s0: float, k: float, t: float, r: float, sigma: float, kind: str, q: float = 0.0,
          american: bool = False, n_space: int = 400, n_time: int = 400,
          width: float = 6.0, rannacher: int = 4) -> PdeResult:
    """Price with the PDE (European or American, call or put).

    Only the put is solved on the grid. The call's far boundary grows like S e^{-q tau}, and on a
    wide grid (long, high-vol) its truncation costs ~0.5% (review, E2), while the put is accurate
    to ~1e-6. So:
    * a European call is the European put plus put-call parity;
    * an American call uses the McDonald-Schroder (1998) symmetry
      C(S, K, r, q) = P(K, S, q, r), with Greeks from homogeneity of degree one in (S, K).

    ``rannacher`` is the number of implicit-Euler sub-steps that replace the first full step
    (0 disables the start-up; 4 is the default).

    Known limit (review, E3): for American options, theta converges slowly when spot is within
    about 1-2% of the exercise boundary S* (dV/dt is not smooth as S* crosses a node; e.g. a put
    at S=82 with S*=81.05 gives -0.169 at 400 nodes vs -0.190 by tree). Callers that show theta
    near S* must label it approximate. Price, delta and gamma are unaffected.
    """
    bsm.price(s0, k, t, r, sigma, kind, q)            # same input validation as the closed form
    if t <= 0:
        raise ValueError("the PDE solve needs time to expiry > 0")
    if n_space < 50 or n_time < 20:
        raise ValueError("grid too coarse")
    if isinstance(rannacher, bool) or not isinstance(rannacher, int) or not 0 <= rannacher <= 16:
        raise ValueError("rannacher must be an int in [0, 16]")
    if kind == "call" and american:
        # C_A(S, K, r, q) = P_A(S'=K, K'=S, r'=q, q'=r). P is homogeneous of degree 1 in (S', K'),
        # so dP/dK' = (P - S' dP/dS') / K' and K'^2 d2P/dK'^2 = S'^2 d2P/dS'^2.
        pr = solve(k, s0, t, q, sigma, "put", r, True, n_space, n_time, width, rannacher)
        delta = (pr.price - k * pr.delta) / s0
        gamma = k * k * pr.gamma / (s0 * s0)
        # Put exercises when S' <= S'*(K'=S0); by homogeneity the call exercises when
        # S >= K * S0 / S'*.
        bnd = tuple((tau, k * s0 / st if st and math.isfinite(st) else float("nan"))
                    for tau, st in pr.boundary)
        # Control variate: the accurate European call (parity path) plus the early-exercise
        # premium measured on ONE grid (American minus European there), so the grid's own
        # discretisation error cancels (re-review, E3).
        euro = solve(s0, k, t, r, sigma, "call", q, False, n_space, n_time, width, rannacher)
        premium = pr.early_exercise_premium
        price = max(euro.price + premium, s0 - k)
        return PdeResult("call", True, price, delta, gamma, pr.theta, euro.price,
                         max(price - euro.price, 0.0), bnd, pr.grid)
    if kind == "call" and not american:
        p_res = solve(s0, k, t, r, sigma, "put", q, False, n_space, n_time, width, rannacher)
        fwd = s0 * math.exp(-q * t) - k * math.exp(-r * t)
        d_fwd_dt = q * s0 * math.exp(-q * t) - r * k * math.exp(-r * t)   # d/dt of the forward
        return PdeResult("call", False, p_res.price + fwd, p_res.delta + math.exp(-q * t),
                         p_res.gamma, p_res.theta + d_fwd_dt, p_res.european_price + fwd, 0.0,
                         (), p_res.grid)
    put = kind == "put"
    # Grid in x = ln S centred on the strike and wide enough to cover spot (width std devs).
    half = width * sigma * math.sqrt(t) + abs(math.log(s0 / k))
    x_min, x_max = math.log(k) - half, math.log(k) + half
    dx = (x_max - x_min) / n_space
    xs = [x_min + i * dx for i in range(n_space + 1)]
    ss = [math.exp(x) for x in xs]
    payoff = [max(k - sv, 0.0) if put else max(sv - k, 0.0) for sv in ss]
    mu = r - q - 0.5 * sigma * sigma
    alpha = 0.5 * sigma * sigma / (dx * dx)
    beta = mu / (2 * dx)
    lo_c, di_c, up_c = alpha - beta, -2 * alpha - r, alpha + beta   # L V = lo V_{i-1} + ...

    def bounds(tau: float) -> Tuple[float, float]:
        if put:
            left = (k - ss[0]) if american else (k * math.exp(-r * tau) - ss[0] * math.exp(-q * tau))
            return max(left, 0.0), 0.0
        right = ss[-1] * math.exp(-q * tau) - k * math.exp(-r * tau)
        if american:
            right = max(right, ss[-1] - k)
        return 0.0, max(right, 0.0)

    def march(enforce: bool) -> Tuple[List[float], List[float], List[Tuple[float, float]]]:
        dt_full = t / n_time
        m = int(rannacher)
        steps = [dt_full / max(m, 1)] * m + [dt_full] * (n_time - (1 if m else 0))
        thetas = [1.0] * m + [0.5] * (n_time - (1 if m else 0))
        v = payoff[:]
        prev = v[:]
        prev2 = v[:]
        tau = 0.0
        boundary: List[Tuple[float, float]] = []
        inner = range(1, n_space)
        for dt, th in zip(steps, thetas):
            prev2 = prev
            prev = v[:]
            tau += dt
            bl, br = bounds(tau)
            a = [-th * dt * lo_c for _ in inner]
            b = [1 - th * dt * di_c for _ in inner]
            c = [-th * dt * up_c for _ in inner]
            e = 1 - th
            rhs = [v[i] + e * dt * (lo_c * v[i - 1] + di_c * v[i] + up_c * v[i + 1]) for i in inner]
            rhs[0] += th * dt * lo_c * bl
            rhs[-1] += th * dt * up_c * br
            if enforce:
                interior = _psor(a, b, c, rhs, payoff[1:-1], v[1:-1])
            else:
                interior = _thomas(a, b, c, rhs)
            v = [bl] + interior + [br]
            if enforce and put:
                top = None
                for i in inner:                       # highest node where exercise is optimal
                    if v[i] <= payoff[i] + 1e-12 and payoff[i] > 0:
                        top = i
                star = float("nan")
                if top is not None and top + 2 <= n_space:
                    # Smooth pasting: just above S*, V - payoff ~ c (x - x*)^2, so
                    # sqrt(V - payoff) is ~linear in x. Extrapolate it to zero from the two
                    # nodes above (the top exercise node alone is biased LOW, i.e. it makes
                    # assignment look farther away than it is: review, E3).
                    g1 = math.sqrt(max(v[top + 1] - payoff[top + 1], 0.0))
                    g2 = math.sqrt(max(v[top + 2] - payoff[top + 2], 0.0))
                    x_star = xs[top + 1] - g1 * dx / (g2 - g1) if g2 > g1 else xs[top]
                    star = math.exp(min(max(x_star, xs[top]), xs[top + 1]))
                elif top is not None:
                    star = ss[top]
                boundary.append((tau, star))
        return v, prev, prev2, boundary

    euro, euro_prev, euro_prev2, _ = march(False)
    if american:
        vals, prev, prev2, boundary = march(True)
    else:
        vals, prev, prev2, boundary = euro, euro_prev, euro_prev2, []
    x0 = math.log(s0)
    j = min(max(int((x0 - x_min) / dx), 1), n_space - 2)

    def interp(vec: List[float]) -> float:            # quadratic in x through j-1, j, j+1
        x_m, x_c, x_p = xs[j - 1], xs[j], xs[j + 1]
        y_m, y_c, y_p = vec[j - 1], vec[j], vec[j + 1]
        l_m = (x0 - x_c) * (x0 - x_p) / ((x_m - x_c) * (x_m - x_p))
        l_c = (x0 - x_m) * (x0 - x_p) / ((x_c - x_m) * (x_c - x_p))
        l_p = (x0 - x_m) * (x0 - x_c) / ((x_p - x_m) * (x_p - x_c))
        return l_m * y_m + l_c * y_c + l_p * y_p

    price = interp(vals)
    if american:                                       # exact constraint: never below exercise
        price = max(price, (k - s0) if put else (s0 - k))
    # Central differences at the two nodes bracketing spot, linearly interpolated to spot
    # (second-order; a single-node second derivative is only first-order off-node).
    jl = min(max(int((x0 - x_min) / dx), 1), n_space - 2)
    w = (x0 - xs[jl]) / dx

    def d1(i: int) -> float:
        return (vals[i + 1] - vals[i - 1]) / (2 * dx)

    def d2(i: int) -> float:
        return (vals[i + 1] - 2 * vals[i] + vals[i - 1]) / (dx * dx)

    v_x = (1 - w) * d1(jl) + w * d1(jl + 1)
    v_xx = (1 - w) * d2(jl) + w * d2(jl + 1)
    delta = v_x / s0
    gamma = (v_xx - v_x) / (s0 * s0)
    # Second-order one-sided (BDF2) difference over the last two equal steps; dV/dt = -dV/dtau.
    dt_last = t / n_time
    theta = -(3 * interp(vals) - 4 * interp(prev) + interp(prev2)) / (2 * dt_last)
    euro_price = interp(euro)
    return PdeResult(kind, american, price, delta, gamma, theta, euro_price,
                     max(price - euro_price, 0.0) if american else 0.0, tuple(boundary),
                     (n_space, n_time))


def assignment_risk(s0: float, k: float, t: float, r: float, sigma: float, q: float = 0.0,
                    n_space: int = 300, n_time: int = 300) -> dict:
    """Early-assignment view for a SHORT put: the exercise boundary today and its distance.

    Reference-only research output. It describes when a rational holder would exercise; it is
    not a forecast of assignment, and it is never an order (ADR-0008 C3, ADR-0009).
    """
    res = solve(s0, k, t, r, sigma, "put", q, american=True, n_space=n_space, n_time=n_time)
    s_star: Optional[float] = res.boundary[-1][1] if res.boundary else None
    if s_star is not None and math.isnan(s_star):
        s_star = None
    return {
        "american_put": res.price,
        "european_put": res.european_price,
        "early_exercise_premium": res.early_exercise_premium,
        "exercise_boundary_today": s_star,
        "spot_above_boundary_pct": (None if s_star is None else (s0 / s_star - 1) * 100),
        "model": f"{MODEL_ID} {MODEL_VERSION}",
        "basis": "REFERENCE_ONLY_DELAYED_DATA",
    }


__all__ = ["MODEL_ID", "MODEL_VERSION", "PdeResult", "assignment_risk", "solve"]
