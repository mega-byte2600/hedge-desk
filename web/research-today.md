# Hedge-Desk Daily Research — 2026-12-20 (Sun, 13:30 PST)

Watchlist: SPY, QQQ, AAPL, MSFT, NVDA, TSLA. Paper-only, research/input only. Value lens: mispricing / margin of safety. Every material claim labeled FACT / INFERENCE / SPECULATION / UNVERIFIED. Sunday: cash market closed; equity/options/futures prices are Fri 2026-12-18 closes unless noted. Globex reopen 18:00 ET Sun is first price on weekend events.

## Synthesis — 5 decision-relevant items

1. **Rates divergence is the week's core tension (FACT/INFERENCE).** Dec 9 FOMC +25bp to 4.00–4.25%, 12–0 (Fed primary); Desk 7 tally weakened to **4 HIKE / 2 CUT / 4 NEUTRAL** (housing flipped CUT, Michigan Dec final 3.5% NEUTRAL at tripwire, payrolls 3-mo +47k CUT) while Jan 26–27 hike pricing firmed to Kalshi $0.84 / FedWatch ~80–84% (secondhand). Market prices guidance/dots (end-2027 median 4.6%), not flow. 10Y 4.99% (Dec 17 FRED) is the discount anchor — re-anchor off Dec 15's 4.84% low; stress 5.08%+.
2. **Hormuz premium meets a thin Christmas week (FACT reported / INFERENCE).** 14 vessels attacked Dec 13–19, transits 25 on Dec 18 (~28% of norm), Sat IRGC tanker claims UNVERIFIED, Sun-morning navigation ban reported. Fri closes (unpriced for weekend): WTI $80.69, Brent $87.80, ^TNX 4.979%, ^FVX 5Y 4.818%, 13W 4.29%. U.S. balances don't justify rally alone (crude draw import-driven, gasoline comfortable, SPR 263.1 MMbbl new weekly-series low, natgas +6.2% vs 5-yr avg, NG −10.1%/wk). Dec 23 is data day (EIA petroleum + natgas, Nov PCE, GDP 3rd est.); Thu early close, Fri closed — 3.5-day gap.
3. **No premium margin of safety at Jan 15 anchor (INFERENCE).** Straddle-solved IV (Fri basis) below RV20 everywhere; clean-window AAPL 21.5% vs 22.7% RV (fair), MSFT 31.2% vs 39.2% (IV 8pp below realized). SPY/QQQ/NVDA/TSLA verdicts **WINDOW-CONTINGENT** (single day 33–67% of 20d variance). IV rank UNVERIFIED (no free history). No earnings inside Jan 15; Feb 19 AAPL/MSFT/TSLA premium = into binary, avoid per rule.
4. **No earnings/dividend binary near-term except QQQ ex-div Mon Dec 21 (FACT).** No watchlist earnings Dec 20–Jan 3; next prints late Jan/Feb, all estimates with provider conflicts (AAPL Jan 28 vs Feb 4, MSFT Jan 26 vs 27, TSLA Jan 27 vs Feb 3, NVDA Feb 23 vs 24). Only in-window ex-div (4wk): QQQ Dec 21 $1.18121, pay Jan 11. SPY ex Dec 18 $2.3365; possible Dec 31 excise slot UNVERIFIED. QQQ basket also changes Dec 21 (Nasdaq-100 reconstitution).
5. **Quant lab quiet Sunday (FACT).** 4 new ledger rows #668–#671, no TEST/INTEGRATE; top #668 Li validation-trinity (60 WATCH) — embargo sized by process memory, formal backing for purged harness.

Contradiction resolved: Futures desk ^TNX 4.979% Fri close vs Desk 7 DGS10 4.99% Dec 17 — same level, different as-of/source; use 4.99% FRED anchor. Earnings dates Yahoo vs other calendars conflict — carried UNVERIFIED, not averaged. Premium desk Sunday vendor IVs inflated 23–35% by weekend time decay — discarded for straddle solves.

---

## 1. Earnings Event desk

**FACT:** Yahoo calendarEvents pulled 2026-12-20 21:29 UTC: all single-name next prints late Jan/Feb 2027, `isEarningsDateEstimate: true`, none issuer-confirmed. SPY/QQQ no calendar (ETF). **INFERENCE:** no binary Dec 20–Jan 3. Nasdaq earnings API timed out empty — failed pull, cross-check UNVERIFIED. EDGAR 2026-12-20: no earnings 8-K in 8 most recent filings AAPL/MSFT/NVDA/TSLA (TSLA Dec 7 8-K subject UNVERIFIED).

| Symbol | In window | Next print (estimates, conflicts) | Timing | Yahoo consensus EPS/rev | Implied move | Hist avg \|move\| last 4 |
|---|---|---|---|---|---|---|
| SPY/QQQ | No (ETF) | N/A | N/A | N/A | N/A | N/A |
| AAPL | No | UNVERIFIED Jan 28 (Yahoo) vs Feb 4 (Zacks/TipRanks) | UNVERIFIED, AMC pattern INFERENCE | $2.92 / $156.58B FACT | UNVERIFIED basis | 3.24% |
| MSFT | No | UNVERIFIED Jan 27 vs Jan 26 | UNVERIFIED AMC | $4.85 / $96.67B | UNVERIFIED | 7.40% |
| NVDA | No | UNVERIFIED Feb 24 vs Feb 23 | UNVERIFIED AMC | $2.87 / $130.27B | UNVERIFIED | 4.72% |
| TSLA | No | UNVERIFIED Jan 27 vs Feb 3 | UNVERIFIED AMC | $0.50 / $29.09B basis UNVERIFIED | UNVERIFIED | 6.15% |

Implied move not estimated: bracketing expiries 5–9wk out price non-event vol + event (basis mismatch). Historical moves recomputed 2026-12-19 Yahoo v8 closes, report→next session: AAPL +0.46/+3.24/−7.35/−1.90; MSFT −9.99/−3.93/+15.51/−0.16; NVDA −5.46/−1.77/+8.74/−2.89; TSLA −3.45/−3.56/−14.52/−3.08 (%). INFERENCE: MSFT/TSLA averages single-move dominated. Last prints FACT: TSLA Oct 21, MSFT Oct 28, AAPL Nov 2, NVDA Nov 17. Fri closes: SPY 727.39, QQQ 677.90, AAPL 337.76, MSFT 452.15, NVDA 141.22, TSLA 393.33.

**Verdict:** No binary in window; clustered late-Jan/Feb decision point, dates unconfirmed. **What would change it:** issuer-confirmed dates, pre-announcement 8-K, successful Nasdaq pull contradicting Yahoo.
Sources: Yahoo quoteSummary calendarEvents (cookie+crumb) https://query2.finance.yahoo.com/v10/finance/quoteSummary/{SYM}?modules=calendarEvents,price ; EDGAR https://data.sec.gov/submissions/CIK0000320193.json etc.; Zacks/TipRanks/WallStreetZen calendars as cited by desk.

## 2. Dividend Opportunity desk

Window Dec 20–Jan 17. Nasdaq dividend API timed out; Yahoo v8 events + issuer schedules used (FACT).

| Ticker | Ex in window | Amount | Pay | Label |
|---|---|---|---|---|
| QQQ | **Mon Dec 21** | **$1.18121** | Jan 11 2027 | FACT declared Dec 18, 2 sources |
| SPY | None (ex Dec 18) | $2.3365 | Jan 29 | FACT; Dec 31 excise slot UNVERIFIED, no amount |
| AAPL | None (ex Nov 12) | $0.27 | — | FACT |
| MSFT | None (next ex Feb 18 2027) | $0.98 flat | Mar 11 | FACT declared Dec 2, not an increase |
| NVDA | None (ex Dec 2) | $0.25 | Dec 23 | FACT |
| TSLA | None | — | — | FACT no dividend |

No increases/cuts/specials announced. MSFT = 24 consecutive annual increases incl. Sep 15 2026 raise to $0.98 (+8%), per dividend-count-standard.md. INFERENCE: QQQ +57% vs Sep, SPY +24% vs Sep are ETF December pass-through seasonality, not growth signals. Aggregators showing QQQ $0.7941/pay Dec 28 recycle Dec 2025 — do not use.
**What would change it:** Invesco primary contradicting $1.18121; State Street declaring Dec 31 excise; any special/rate change by Jan 17.
Sources: Yahoo v8 chart events; https://www.ssga.com/library-content/products/fund-data/etfs/us/distribution/SPDR_Dividend_Distribution_Schedule.pdf ; https://news.microsoft.com/source/2026/09/15/microsoft-announces-quarterly-dividend-increase-7/

## 3. Overnight Premium desk (IV)

Freshness guard PASS: nightly/2026-12-19-iv-inputs.json as_of 2026-12-19T14:54:31-07:00, 23.6h old, inside 26h. Live Yahoo pull 2026-12-20T21:27Z = Fri Dec 18 closes. **Basis trap FACT:** Sunday vendor IVs re-solved on weekend-decayed T inflate front IV 23–35% (NVDA Dec 21 vendor 47.2% vs straddle 34.9%); all IVs below straddle-solved from Fri mids, parity forward, T from Fri 16:00 ET.

Jan 15 2027 anchor (26 DTE):

| Symbol | Spot Fri | ATM K | Straddle | Solved IV | RV20 | IV−RV | Max 1d var share | Window |
|---|---|---|---|---|---|---|---|---|
| SPY | 727.39 | 727 | 23.18 (3.19%) | 14.3% | 27.1% | −12.8pp | 39.0% | WINDOW-CONTINGENT |
| QQQ | 677.90 | 680 | 30.05 (4.43%) | 20.0% | 38.8% | −18.8pp | 40.2% | WINDOW-CONTINGENT |
| AAPL | 337.76 | 340 | 16.18 (4.79%) | 21.5% | 22.7% | −1.2pp | 26.4% | clean |
| MSFT | 452.15 | 450 | 31.28 (6.92%) | 31.2% | 39.2% | −8.0pp | 14.7% | clean |
| NVDA | 141.22 | 140 | 15.93 (11.28%) | 51.0% | 125.1% | −74.1pp | 66.6% | WINDOW-CONTINGENT |
| TSLA | 393.33 | 395 | 34.08 (8.66%) | 39.1% | 70.3% | −31.2pp | 33.0% | WINDOW-CONTINGENT |

IV rank UNVERIFIED all six (no free 52wk history); NVDA/TSLA highest level, not rank. Term structure contango front→Jan all six (SPY 9.2→11.6→14.3→15.8% Feb; QQQ 12.4→16.3→20.0→21.6; AAPL 14.6→17.9†→21.5→25.8; MSFT 20.0→25.1†→31.2→36.6; NVDA 34.9→42.6→51.0→50.0; TSLA 27.1→32.3→39.1→43.6; †wide quotes UNVERIFIED precise). Earnings (Yahoo tentative): MSFT/TSLA Jan 27, AAPL Jan 28, NVDA Feb 24 — Jan 15 pre-earnings clean; Feb 19 contains AAPL/MSFT/TSLA prints = avoid.
**Verdict INFERENCE:** Nothing rich vs realized; short premium no demonstrated margin of safety. **What would change it:** Monday live quotes; jump day rolling out; verifiable IV history; confirmed earnings moving into window.
Sources: nightly iv-inputs file above; Yahoo v7 options + v10 calendarEvents, cookie+crumb, Fri close.

## 4. Open Quant/AI Model Lab

Sunday, no new arXiv announcement; Dec 17–19 covered #656–#667. Sweep deduped vs ledger. No new dividend-forecasting or Dec 19–20 candidate (FACT within legs). 4 earlier misses surfaced, scored via hedge_desk.research_intelligence.assess_source, appended ledger #668–#671 (verified on disk):

| # | Candidate | Score | Disp. |
|---|---|---|---|
| 668 | Li, Impossible Trinity of Time-Series Validation, arXiv:2609.29530 https://arxiv.org/abs/2609.29530 | 60 | WATCH (top) |
| 669 | DiPasquale, Firm Characteristics & PEAD, SSRN 7440260 | 54 | WATCH |
| 670 | Mboum Options Chain/IV Rank API free plan https://mboum.com/pages/api/options-chain-api | 49 | WATCH |
| 671 | Noronha, PEAD Micro/Small-cap, SSRN 7689018 | 43 | ARCHIVE |

#668 FACT (abstract): α+β≤1+Λ bounds; expanding walk-forward Pareto frontier; purged k-fold+embargo cannot repair non-stationarity; shuffled 5-fold IC +0.32 on noise vs contiguous +0.004 (UNVERIFIED beyond abstract). INFERENCE: embargo by process memory. #669: LightGBM OOS R² 1.04%, Q5−Q1 4.29%/21d vs SUE 3.27% (source-reported UNVERIFIED, proprietary data, mega-cap transfer UNVERIFIED). #670: free chain+IV-rank, lagged quotes, methodology/allowance UNVERIFIED — cross-check only. #671: micro-cap universe opposite watchlist, ARCHIVE.
**Verdict:** No TEST/INTEGRATE. **What would change it:** Monday arXiv announcement; code release #668/#669.

## 5. Weather/War/Logistics Futures Event desk

As-of 16:30 ET Sun; Globex not reopened (18:00 ET), prices Fri closes, weekend Hormuz unpriced.
Funding FACT (secondary corroborated, bill # UNVERIFIED): stopgap passed Dec 9/11, signed Dec 12, most agencies through Mar 19 2027; no shutdown, no blackout. Federal offices closed Dec 24+25, releases shift earlier.
Geopolitics: FACT reported 14 vessels attacked Dec 13–19, Dec 16 ≥8 tankers; targets spread to Fujairah/Basra/Ras Al Khafji. UNVERIFIED IRGC Sat claims 4 tankers exploded/mines (Reuters unverified, CENTCOM/AFP contradict mines). FACT reported Iran temporary navigation ban Sat eve–Sun morn (weather); normalization UNVERIFIED. Windward: 25 transits Dec 18, 17 dark.
EIA petroleum wk Dec 11 (Dec 16): crude ex-SPR 422.5 MMbbl −2.1, SPR 263.1 −4.0 new weekly low, imports −944kb/d, exports +746, gasoline +3.1 to 226.3, distillates +0.6 to 113.3. EIA gas: 3,756 Bcf −55 (5yr avg draw 105), +219 vs 5yr avg. USDA Dec WASDE Dec 10, next Jan 12; corn stocks 1.858 Bbbl +100M (export cut), soy 300M, wheat 748M. Mato Grosso Dec 23–27 heat +6.9°F live soy tail. East mild Christmas week (DC proxy; national HDD UNVERIFIED).

Fri closes Yahoo v8: WTI 80.69, Brent 87.80, NG 3.571 (−10.1% wk), HO 3.3354, RBOB 2.4525, corn 441.25¢, soy 1269¢, wheat 550.5¢, ES 7372, NQ 28118.25, ^TNX 4.979%, ^FVX 5Y 4.818%, ^IRX 13W 4.29%. Contract-roll caution: secondary Jan WTI 81.25/Feb Brent 90.02; don't mix pairs for spread.
INFERENCE: prompt seaborne scarcity premium, not demand boom; no natgas scarcity; no flight-to-quality in Fri close — fragile combo into reopen.
Calendar: Mon USDA inspections; Tue API; **Wed Dec 23 EIA WPSR 10:30 ET, WNGSR 12:00 ET, USDA export sales 8:30**; Thu early closes (NYSE 13:00 ET); Fri closed; Globex reopens Sun Dec 27 18:00 ET.
**What would change it:** Sun reopen gap; verified Dec 19–20 transits; Dec 23 EIA; Mato Grosso rain/heat; ^TNX through 5.00%.
Sources: Yahoo v8; https://ir.eia.gov/wpsr/overview.pdf ; USDA WASDE page; Nasdaq holiday hours; Hormuz sitreps cited by desk.

## 6. Box/Parity Observer

FACT: Nasdaq-100 reconstitution effective before open Mon Dec 21 — Anthropic (ANT, Fast Entry, Nasdaq Dec 3 release https://www.nasdaq.com/press-release/anthropic-pbc-join-nasdaq-100-indexr-inclusion-coincide-annual-december ), plus GM/Hilton/Kimberly-Clark/Medline in, Alnylam/CoreWeave/DexCom/Microchip/Old Dominion out (secondary). INFERENCE: changes QQQ basket/forward inputs at margin, not parity math; check stale basket/dividend + bid-ask before calling any gap arbitrage. UNVERIFIED secondary S&P growth/value style change Dec 21 — not SPY basket, no primary located. Cboe methodology PDFs revised Dec 6, no substantive SPY/QQQ change found. No new parity-violation study found; SPX box financing ~4.8–5.2% Dec 8, ~0.4–0.5pp over Treasuries = wedge, not violation.
**Verdict:** Nothing material to parity; QQQ Dec 21 basket is the item. **What would change it:** primary S&P500/Nasdaq-100 calculation change; executable box rate outside Treasury+wedge band.

## 7. Bonds & Rates desk

Module run this session: rates_environment() REAL_FRED_RATES as_of 2026-12-20, latest obs Dec 17. **Dec 9 FOMC +25bp to 4.00–4.25%, 12–0 FACT primary** https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm ; SEP end-2027 median 4.6% (Sep 4.1%).

| Series | Read | As of |
|---|---|---|
| DFF | 4.14% | Dec 17 |
| DGS2 | 4.81% | Dec 17 |
| DGS10 | 4.99% | Dec 17 |
| 2s10s | +18bp upward | Dec 17 (Dec 3 +22, Dec 9/11 +14) |
| SOFR/EFFR/OBFR | 4.17/4.14/4.14% | SOFR−EFFR +3bp, no stress INFERENCE |

Gordon 1/(r−g), g=3%: 50.25x at 4.99% vs 48.08x at 5.08% Dec 6 (+4.5% arithmetic). Margin ~4–5% wider vs Dec 6 at unchanged prices; +15bp backup Dec 15→17 is live direction.

Core indicators (trigger / read / score / broker POV):
- Core PCE HIKE >2.5% y/y: Oct +3.26% y/y, +0.29% m/m **HIKE**; Nov due Dec 23. Pillar under Jan pricing; soft m/m can't flip score.
- Breakevens HIKE >2.75%: 5Y 2.13%, 10Y 2.14% Dec 18 **NEUTRAL** — anchored.
- Michigan HIKE >3.5%: Dec final 3.5% (Nov 3.7%, long-run 3.2%) **NEUTRAL** at tripwire; FRED MICH lags, not used.
- Payrolls HIKE >150k/CUT <50k: 3-mo +47k (Nov −6, Oct +144, Sep +3) **CUT**.
- Claims CUT >300k: 4-wk 187k **NEUTRAL** — no deterioration.
- JOLTS HIKE if 3-mo +: Oct 7,739k, +404k vs Jul **HIKE** (stale Oct data).
- Real GDP HIKE >2.5%: Q3 +4.3% ann. **HIKE**; 3rd est Dec 23.
- Housing CUT if −5%/3mo: Nov 1,191k, −7.0% vs Aug **CUT ⬅ flip**.
- HY OAS CUT >5%: 3.71% Dec 17 (+23bp vs Dec 3) **NEUTRAL**, widening direction.
- FOMC guidance: 12–0 hike, dots up **HIKE**.

**Tally 4 HIKE / 2 CUT / 4 NEUTRAL** (Dec 6: 4/1/5). Context: Nov CPI +3.7% y/y, core +2.9% (secondary).
Market vs read: Kalshi KXFEDDECISION-27JAN-H25 $0.84 bid/ask 84/85 direct ~21:28 UTC, total hike ~86%, +28pp vs Dec 6 56%. FedWatch UNVERIFIED direct, secondhand 80.4% Dec 17 / 82.7% Dec 19 / futures 84%. INFERENCE: venues agree; markets vs tally disagree — guidance priced, flow discounted. Jan +25bp base case for front end; 10Y embeds most.
**Verdict INFERENCE:** Jan hike base case priced on guidance, tally weakest while odds firmest — two-sided anchor risk. **What would change it:** Nov PCE Dec 23 (≤+0.17% m/m undercuts pillar narrative, ≥+0.30% confirms); claims >300k; Dec payrolls Jan 8; Michigan Jan prelim >3.5%; HY OAS >5% or breakevens >2.75%; minutes/speakers for pause; CPI Jan 13.
Graham line: ~5% contractual bond vs 50.25x Gordon anchor — margin must come from price; Dec 15 4.84% anchor overstates ~7%.
Sources: module + FRED helper (--limit=14) PCEPILFE/T5YIE/T10YIE/PAYEMS/ICSA/JTSJOL/GDPC1/HOUST/BAMLH0A0HYM2/MICH; Fed statement/SEP primary; Michigan https://www.sca.isr.umich.edu ; Kalshi direct API. Desk 7 ran clean, no Yahoo substitution. desk7-core-indicators.md read/worked, not edited this run.

---
*All seven desks reported; none FAILED. Nasdaq earnings + dividend APIs timed out (fallbacks used, labeled). No trade authorization, no Risk of Ruin.*
