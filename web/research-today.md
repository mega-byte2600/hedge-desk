# Hedge-Desk Daily Research — Wed 2026-12-23

Run: 13:30 America/Los_Angeles. Watchlist: SPY, QQQ, AAPL, MSFT, NVDA, TSLA. Research and input only, paper-only. No trade authorization, no Risk of Ruin estimate. Labels: FACT / INFERENCE / SPECULATION / UNVERIFIED.

## Synthesis — decision-relevant items

1. **Rates anchor hardened (FACT/INFERENCE).** Nov core PCE +3.41% y/y released this morning — last PCE before the Jan 26–27 FOMC — with claims 4-wk avg 184.5k at a joint 57-year low. Desk 7 tally 4 HIKE / 2 CUT / 4 NEUTRAL; Kalshi normalized ~84–85% and FedWatch 85% price a 25bp Jan hike. The two CUT legs (payrolls 3-mo +47k, housing starts −7.0% Aug→Nov) are the unpriced tail. 10Y 5.02% (Dec 22): margin of safety must come from price, not yield-chasing.
2. **No verified rich-IV premium setup (FACT).** IV rank UNVERIFIED (no free IV history); front tenors holiday-distorted (Dec 24 early close 13:00 ET, Dec 25 closed); SPY/NVDA/TSLA realized windows WINDOW-CONTINGENT. At the clean Jan 22 (30 DTE) anchor IV is below jump-inflated realized everywhere; AAPL alone has IV above ex-jump-day realized, modestly.
3. **No earnings binary in window (FACT).** Nothing reports Dec 23–Jan 6. Estimated cluster: MSFT + TSLA ~Jan 27, AAPL ~Jan 28 (unconfirmed), NVDA ~Feb 24. Premium into Feb 19 expiry on MSFT/TSLA/AAPL is into a binary = avoid.
4. **Oil premium partially unwound, not normalized (FACT/INFERENCE).** Brent Feb $90.52 (−3.60%), WTI Feb $81.26 (−3.65%) after "no immediate plans" Iran headline + EIA crude build +0.828M vs −0.764M expected. But Brent Feb→Mar backwardation −$2.13 and reported Hormuz transits ~9/day vs ~88 norm say physical tightness persists. ES +0.84%, NQ +1.25%, VIX 15.70 (−7.65%), gold +0.79%.
5. **Nothing dividend-actionable (FACT).** No declared ex-dates in next 4 weeks; Dec SPY/QQQ distribution jumps are seasonal ETF bulges, not raises — do not annualize. Watch: possible undeclared SPY excise slot ex Dec 31.

Cross-desk consistency: spots agree across desks (SPY 734.44, QQQ 677.26, AAPL 342.43, MSFT 460.21, NVDA 140.81, TSLA 394.02, Dec 23 close). Earnings dates agree between Earnings and Premium desks (all estimates). Parity desk's unverified dividend-into-expiry caveat is resolved by Dividend desk: no declared SPY ex-date before Dec 31 excise slot (amount UNVERIFIED), so Dec 31 expiry parity carries that small unknown. Nasdaq APIs timed out for Earnings and Dividend desks (named failures, Yahoo primary + corroboration used).

---

## 1. Earnings Event Desk

**Verdict (FACT): No watchlist earnings Dec 23, 2026 – Jan 6, 2027.** Earliest next reports estimated late Jan 2027. What would change it: a company-confirmed date pulled into the window or an unscheduled 8-K/pre-announcement — neither observed.

| Symbol | In window? | Next est. date | Timing | Consensus EPS/Rev (Yahoo) |
|---|---|---|---|---|
| SPY/QQQ | No — ETFs, no earnings | — | — | — |
| AAPL | No | Thu 2027-01-28 | After close (est.) | $2.92 / $156.58B |
| MSFT | No | Wed 2027-01-27 | After close (est.) | $4.85 / $96.67B |
| TSLA | No | Wed 2027-01-27 | After close (est.) | $0.50 / $29.13B |
| NVDA | No | Wed 2027-02-24 | After close (est.) | $2.87 / $130.27B |

- FACT: Yahoo quoteSummary calendarEvents (cookie+crumb, pulled 2026-12-23 21:29 UTC); all dates `isEarningsDateEstimate: true`, not company-confirmed. Independent calendars disagree on exact days (AAPL Jan 28 vs Feb 4; MSFT Jan 26 vs 27; NVDA Feb 23 vs 24) but all place every name ≥3 weeks beyond Jan 6.
- FACT (failure named): Nasdaq earnings-calendar API timed out empty twice; fell back to Yahoo + web calendars.
- Options-implied move: NOT APPLICABLE in window / UNVERIFIED for January (a 5-week straddle measures time/vol, not the jump). Historical avg earnings-day move: UNVERIFIED this run; revisit mid-January when dates confirm.
- INFERENCE: late-January three-name binary cluster (MSFT/TSLA/AAPL) to plan around; NVDA revenue consensus $130.27B has widest dispersion ($116.67B–$138.00B, FACT).

Sources: query2.finance.yahoo.com/v10/finance/quoteSummary/{symbol}; https://www.fin-node.net/finance/earnings ; https://www.cmelitegroup.com/knowledge-hub/earnings-calendar/

## 2. Dividend Opportunity Desk

**FACT: No declared regular ex-dividend date for any watchlist name in Dec 23, 2026 – Jan 20, 2027.** Only in-window item: potential undeclared SPY excise slot ex Dec 31. Pay dates in window: NVDA Dec 23, QQQ Jan 11. Nasdaq dividends API timed out repeatedly — UNVERIFIED via Nasdaq; Yahoo actions + issuer sources used. Prices Dec 23 close (Yahoo, 21:00Z).

| Symbol | Next declared ex | Amount | Pay | Yield (basis labeled) |
|---|---|---|---|---|
| SPY | None declared; last ex Dec 18 | $2.33653 last | Jan 29 | 1.08% TTM |
| QQQ | None declared; last ex Dec 21 | $1.18121 last | Jan 11 | 0.51% TTM |
| AAPL | Not declared; last ex Nov 12 | $0.27 | Nov 16 last | 0.32% fwd |
| MSFT | Feb 18, 2027 declared | $0.98 | Mar 11 | 0.85% fwd |
| NVDA | Not declared; last ex Dec 2 | $0.25 | Dec 23 | 0.71% fwd |
| TSLA | None — pays no dividend | $0 | — | 0.00% |

- FACT: SPY Dec distribution +23.7% vs Sep and QQQ +57.3% vs Sep are seasonal ETF bulges, not raises; annualizing overstates (INFERENCE). SPY potential excise ex Dec 31 (SSGA schedule), no amount declared — UNVERIFIED.
- FACT: MSFT $0.98 declared Dec 2, same rate; 24 consecutive annual increases per dividend-count-standard.md (Sep 2026 raise $0.91→$0.98); Dec declaration is not a 25th increase.
- FACT: AAPL $0.27 (2026 increase +3.8% from $0.26); next declaration pending, Feb timing SPECULATION. NVDA $0.01→$0.25 raise in run rate since Jun 2026. TSLA no dividend, no initiation. No cuts or declared specials.
- Verdict: nothing dividend-actionable in 4 weeks. What would change it: nonzero SPY excise declaration for Dec 31; any issuer declaration/cut/special landing in-window.

Sources: Yahoo v8 chart events=div + quoteSummary (2026-12-23); https://news.microsoft.com/source/2026/12/02/microsoft-announces-quarterly-dividend-30/ ; https://investor.apple.com/dividend-history/default.aspx ; SSGA distribution schedule PDF; stockanalysis.com/etf/spy/dividend

## 3. Overnight Premium Desk (IV)

**Freshness (FACT):** latest `nightly/2026-12-22-iv-inputs.json`, as_of 2026-12-22T14:54:29-07:00, age ~23.6h at pull — PASS inside 26h, but yesterday's post-close pull, labeled as such; its single-name IVs were 1-DTE Dec 23 (expired) and SPY/QQQ null. IV levels below are a labeled live Yahoo pull 2026-12-23 ~21:28Z.

**Stale-jump screen (FACT):** max-single-day variance share — SPY 31.6% WINDOW-CONTINGENT, NVDA 32.8% WINDOW-CONTINGENT, TSLA 48.9% WINDOW-CONTINGENT; QQQ 27.9%, AAPL 27.9%, MSFT 14.8% not contingent. No clean IV-vs-realized verdict for SPY/NVDA/TSLA. Live RV caveat: Yahoo chart missing Dec 22 bar for all six; file flags primary.

**Live ATM IV (vendor mean call/put; IV rank UNVERIFIED all six — no free history):**

| Sym | Spot | Dec 24 (1 DTE) | Dec 28 (5 DTE) | Dec 30/31 (7–8 DTE) | Jan 22 (30 DTE) anchor |
|---|---|---|---|---|---|
| SPY | 734.44 | 7.4% | 6.9% | 8.8% | 12.7% |
| QQQ | 677.26 | 9.7% | 10.2% | 13.5% | 18.1% |
| AAPL | 342.43 | 11.8% | 11.8% | 16.6% | 20.9% |
| MSFT | 460.21 | 16.6% | 15.9% | 23.2% | 28.3% |
| NVDA | 140.81 | 31.2% | 30.2% | 40.5% | 47.2% |
| TSLA | 394.02 | 22.5% | 22.3% | 30.4% | 36.7% |

Straddle check at Jan 22: implied IV within 0.2pp of vendor mean (MSFT 0.9pp) — anchor validated.

- FACT: Dec 24 early close 13:00 ET, Dec 25 closed. INFERENCE: steep upward slope is largely holiday basis + January normalization, not an event hump; front IV is not "cheap vol."
- FACT/INFERENCE: no earnings inside Jan 22 anchor (est. MSFT/TSLA Jan 27, AAPL Jan 28, NVDA Feb 24); Feb 19 premium on MSFT/TSLA/AAPL = into binary, avoid.
- IV vs RV20 at anchor: SPY 12.7 vs 21.3 (WINDOW-CONTINGENT), QQQ 18.1 vs 29.5, AAPL 20.9 vs 21.3 (ex-max-day RV 18.6 — only IV > ex-jump RV), MSFT 28.3 vs 38.9, NVDA 47.2 vs 68.5 (WINDOW-CONTINGENT), TSLA 36.7 vs 58.5 (WINDOW-CONTINGENT). INFERENCE: IV < trailing RV proves realized was violent (mid-Dec jump regime), not that IV is cheap.
- Verdict: no verified elevated-IV premium-selling setup. What would change it: real IV-history series; post-holiday front vol staying elevated on full sessions; jump day rolling out of window (mid-Jan) with IV still above cleaned RV; confirmed earnings dates moving into a priced tenor.

Sources: Yahoo v7 options + v8 chart + quoteSummary (cookie+crumb, 2026-12-23T21:28Z); nightly/2026-12-22-iv-inputs.json; NYSE/Nasdaq holiday calendars via insiderfinance.io / admiralmarkets.com.

## 4. Open Quant/AI Model Lab

Sweep: arXiv Dec 22 submissions + SSRN + free-API legs, deduped vs ledger. FACT: no new earnings-drift, dividend-forecasting, or free-API candidate. All claims abstract-level, UNVERIFIED beyond abstract. Scorer `hedge_desk.research_intelligence.assess_source` run this session; all five `MONITOR_FOR_EVIDENCE / REPRODUCIBILITY_NOT_ESTABLISHED / LICENSE_REVIEW_REQUIRED`. No TEST/INTEGRATE — no verified code.

| # | Candidate | Score → Disp. | Read |
|---|---|---|---|
| 682 | Wiedemann et al., Neural De-Americanisation for IV, arXiv:2612.37692 | 62 WATCH | Transformer American→pseudo-European IV; OOS 2025, 19 equities, >99% reprice in spread. Targets single-name American/dividend IV bias; parity still outranks model IV. |
| 685 | Sun/Jin, Drift Inheritance in Synthetic-Market Backtests, arXiv:2612.37011 | 60 WATCH | Re-scoring retained pool +0.037 Sharpe vs re-searching +0.114. Purged WF doesn't fix selection-pool contamination — re-run search after corrections. |
| 683 | Le Floc'h, Taming SANOS, arXiv:2612.36993 | 57 WATCH | Static-arb-free surface, 151 SPX surfaces, 0.72bp median RMSE, 0.06s/surface. Fast SPY/SPX sanity check; single-name transfer UNVERIFIED. |
| 686 | Sepp/Rakhmonov, Robust SV model, arXiv:2612.36323 | 56 WATCH | Only quadratic-drift lognormal vol closed under all Girsanov kernels + true martingale. Admissibility screen before SV adoption. |
| 684 | Azzone et al., Additive Mixtures SPX/VIX, arXiv:2612.37581 | 51 WATCH | Closed-form SPX+VIX; calibration error −25–50%, >10× faster. Consistency cross-check, not a signal. |

Ledger: appended #682–#686 + run note to quant-lab-ledger.md (828→834 lines, verified). What would change it: code release for #682 or #683 → sandbox TEST.

## 5. Weather/War/Logistics Futures Event Desk

**Thesis (INFERENCE):** partial unwind of Tuesday's geopolitical premium, not supply normalization. FACT: oil fell ~3.5% after Trump "no immediate plans" for military action against Iran + EIA builds; equity futures rose, VIX fell. Backwardation + reported Hormuz transit collapse say curve still prices tightness.

Yahoo v8 named contracts, % vs Dec 22 close same contract, pulled ~21:18Z Dec 23 (continuous tickers roll — named contracts only):

| Contract | Price | Change |
|---|---|---|
| WTI Feb-27 | $81.26 | −3.65% |
| Brent Feb-27 | $90.52 | −3.60% |
| Brent Mar-27 | $88.39 | −3.23% |
| NatGas Jan-27 | $3.559 | −0.56% (settled −1.0% $3.543, WSJ) |
| Gold Feb-27 | $3,635.70 | +0.79% |
| Silver / Copper front | $42.14 / $5.492 | +2.83% / +1.92% |
| ES Mar-27 / NQ Mar-27 | 7,445.25 / 28,163.25 | +0.84% / +1.25% |
| Wheat/Corn/Soy | 553.5¢/447.25¢/$12.84 | +1.10%/+1.02%/+1.30% |
| VIX / DXY | 15.70 / 106.34 | −7.65% / +0.17% |

- FACT curve: WTI Feb→Apr −$1.90, Brent Feb→Mar −$2.13, Brent-WTI Feb $9.26; NatGas Jan→Mar $3.559→$2.380 seasonal; gold contango and rising — INFERENCE: hedge demand has not left.
- FACT EIA petroleum (released today on schedule, week ended Dec 18): crude +0.828M bbl to 423.3M vs −0.764M expected (+1.592M surprise); gasoline +0.9M (7th build); distillates +1.7M (still −3% vs 5-yr avg); utilization 98.2%; production ~14.2M b/d. INFERENCE: bearish vs expectations, not a glut (0.2% of stocks).
- FACT EIA gas (holiday-advanced to Wed 12:00 ET): −101 Bcf to 3,655 Bcf, in line, smaller than 5-yr avg 109; +6.6% above 5-yr avg. Warm forecast Dec 28–Jan 6 (Vaisala). INFERENCE: Jan gas premium is weather optionality.
- FACT USDA Export Sales (holiday-advanced Wed 08:30 ET): corn 2.038M t (+56% vs 4-wk avg); soybeans 421.6k t marketing-year low; wheat 458.8k t. Next WASDE Jan 12, 2027. Ag futures rose ~1% anyway — cause UNVERIFIED.
- FACT (Reuters Dec 23): ≥4 tankers struck off Iraq/UAE this week; Houthi claims vs Saudi sites, damage UNVERIFIED. REPORTED single-source: Hormuz 9 transits Dec 22 vs ~88/day norm, day 298 of closure — not primary-verified. Iranian mine claims UNVERIFIED.
- FACT: all three federal releases landed today on holiday-adjusted schedules — no blackout in evidence. Appropriations beyond Dec 11 CR: UNVERIFIED, not asserted.
- Transmission (INFERENCE): modest tailwind to SPY/QQQ/watchlist discount-rate/energy inputs; tail trimmed, not removed (Brent $90.52, gold up). TSLA net UNVERIFIED. What would change it: verified transit recovery, Brent contango, repeated draws (genuine unwind) vs strikes disabling export capacity or Brent re-taking $93.90.

Sources: Yahoo v8 pull; eia.gov WPSR archive 2026_12_23; Reuters EIA + Gulf Dec 23; WSJ oil/gas settles; USDA FAS schedule; Barchart natgas/weather.

## 6. Box/Parity Observer

- FACT: S&P 500 Growth/Value revised methodology effective before open Mon Dec 21, 2026 (growth: 3-yr sales growth + earnings-change/price, momentum dropped; value adds fwd E/P, FCF/P, intangibles-adj B/P). Plain S&P 500/SPY untouched. Secondary reporting: TSLA and Berkshire dropped Growth→Value. Sources: SEC supplement Dec 18, 2026; etf.net Dec 22.
- FACT: Nasdaq-100 annual reconstitution effective Dec 21; no watchlist name added/removed. Cboe: only BXMW methodology v2.1 (Dec 6), no parity implication verified.
- FACT: no new Dec 2026 parity-violation analysis found. Nearest: Shin (arXiv May 2026) — SPX/RUT parity tightly compressed, residual is carry/funding wedge, not literal failure. https://arxiv.org/pdf/2605.12250v5.pdf
- Live SPY check (Yahoo chain ~13:28 PT): Dec 31 expiry K=734, C−P mid 1.705, executable bounds [1.61, 1.80]; SPY close 734.44, ^IRX 13W 4.335%. European parity ≈1.45 at S≈734.75 — below band, but INFERENCE: non-simultaneous quotes, American exercise, ~6% implied financing, and Dec 31 SPY excise unknown (Dividend desk) mean no violation established. Cross-strike C−P+K = 735.66–735.73 (K 732–737): chain internally parity-consistent/box-clean. What would change it: simultaneous spot + executable quotes outside bounds after dividend/American adjustments.

## 7. Bonds & Rates Desk

**FOMC (FACT):** Dec 9, 2026 hike 25bp to 4.00–4.25%, 12–0; IORB 4.15% eff. Dec 10; Dec SEP median end-2027 4.6% (two more hikes). Next meeting Jan 26–27, 2027. Source: federalreserve.gov press release 20261209a.

**Rates — repo module `rates_desk.rates_environment()`, REAL_FRED_RATES, as_of 2026-12-23, latest obs Dec 22 (normal lag):**

| Series | Level | As-of |
|---|---|---|
| Fed funds effective (DFF/EFFR) | 4.14% | Dec 22 |
| SOFR / OBFR | 4.17% / 4.14% | Dec 22 |
| Treasury 2Y (DGS2) | 4.85% | Dec 22 |
| Treasury 10Y (DGS10) | 5.02% | Dec 22 |
| 2s10s | +17bp UPWARD_SLOPING | Dec 22 (+16 Dec 21, +14 Dec 9) |
| SOFR−EFFR | +3bp | Dec 22 |

INFERENCE: parallel bear shift since Dec 9 (2Y +7bp, 10Y +10bp) with mild bear-steepening — pricing more tightening, not growth scare. Funding orderly; Dec 31 turn still ahead. DGS2 is FRED 2Y; no Yahoo 2Y proxy used (^FVX = 5Y, not used).

**Core indicators — 4 HIKE / 2 CUT / 4 NEUTRAL** (triggers per desk7-core-indicators.md; FRED pull this session; Nov PCE + claims released Dec 23 08:30 ET):

| Indicator | Read | Score | Broker POV |
|---|---|---|---|
| Core PCE | Nov +3.41% y/y, +0.246% m/m | HIKE | Last PCE before Jan 27; anchor hardened, keep higher-regime discount rate |
| Breakevens 5Y/10Y | 2.16% / 2.16% (Dec 22) | NEUTRAL | Anchored; 5.02% 10Y mostly real; tripwire >2.75% |
| Michigan yr-ahead | Dec final 3.5% manual marker (FRED MICH Nov 3.7%, lags) | NEUTRAL | At, not above, >3.5% tripwire; Jan prelim >3.5% restores HIKE |
| Payrolls 3-mo avg | +47k (Nov −6k, Oct +144k, Sep +3k) | CUT | Strongest anti-hike evidence; Dec payrolls highest-variance input |
| Claims 4-wk avg | 184.5k (181k w/e Dec 19, DOL Dec 23) | NEUTRAL | Joint-lowest since 1969; contradicts payrolls; flip >300k |
| JOLTS openings | 7,739k Oct | HIKE | Demand not rolled over; Nov JOLTS two-sided risk |
| Real GDP | Q3 +4.3% ann. | HIKE | Above-trend backdrop |
| Housing starts | Nov 1,191k, −7.0% Aug→Nov | CUT | Transmission working; argues pace, not lower anchor |
| HY OAS | 3.58% (Dec 22; peak 3.91% Dec 15) | NEUTRAL | No credit stress; watch >5.00% |
| FOMC vote/guidance | 12–0 hike, SEP 4.6% end-2027 | HIKE | Committee lean stated; nothing walked back |

Staleness: JOLTS Oct, GDP Q3, housing/payrolls Nov, FRED claims lag DOL one week, FRED MICH lags U-M. Daily series Dec 22.

**Market pricing Jan 27 (FACT):** Kalshi KXFEDDECISION-27JAN direct pull ~13:29 PT: hike-25 last $0.88 (0.87/0.88), hold $0.13, hike>25 $0.02, cuts $0.01 each; normalized hike-25 83.8% (lasts) / 85.4% (mids), total hike ~86–87%. FedWatch (secondhand, Dec 23 reports): hike 85%, hold 15%, up from 82.7% Dec 22. INFERENCE: venues agree; disagreement is market (~85%) vs tally (4/2/4) — market weights PCE/vote/SEP/claims, discounts payrolls stall; soft Dec payrolls is the unpriced tail.

**Graham lens:** 10Y 5.02%, Gordon multiple at g=3% = 49.5x (arithmetic). Anchor unchanged Dec 21→22; margin of safety thin vs ~5% bond yield. Earnings-yield spread UNVERIFIED (not pulled primary).

**Verdict:** Thesis — 25bp hike Jan 27 is base case, firmed by today's PCE + claims; support narrower than 85% price implies. What would change it: Dec payrolls deepening/rebounding the 3-mo avg; claims 4-wk >300k; Michigan Jan prelim >3.5% or <~3.2%; Nov JOLTS −500k/3mo; HY OAS >5%; breakevens >2.75%; minutes/speaker framing January as pause.

---

*All seven desks reported; none FAILED. Named source failures: Nasdaq earnings + dividends APIs timed out (Yahoo fallback used); Kalshi first list call rate-limited, event endpoint succeeded; Yahoo chart missing Dec 22 bar. Research only — no git/GitHub operations, no code changes.*
