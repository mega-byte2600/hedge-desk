# Hedge-Desk Daily Research — 2026-12-26 (Sat, 13:30 PST)

Paper-only research input. No trade authorization, no Risk of Ruin estimate. Watchlist: SPY, QQQ, AAPL, MSFT, NVDA, TSLA. Last cash close Thu Dec 24 (early close); Fri Dec 25 Christmas, Sat Dec 26 closed. All seven desks reported; none failed.

## Synthesis — decision-relevant items
1. **FACT/INFERENCE — Rates anchor stays high:** Desk 7 tally 4 HIKE / 2 CUT / 4 NEUTRAL, unchanged; 10Y 5.02% (Dec 22), Kalshi normalized exactly-25bp Jan 27 hike 85.4% (lasts) / 87.2% (mids), FedWatch ~85% secondhand. Market firmer than tally; payrolls/housing argue 25 not 50, not hold.
2. **FACT/INFERENCE — No premium richness, no binary:** No watchlist earnings Dec 26–Jan 9; Jan 15 ATM IV below RV20 all six, below leave-one-out RV on 5/6 (AAPL only above). SPY/QQQ/NVDA/TSLA IV-vs-RV WINDOW-CONTINGENT. Front Dec 28 IV is holiday-T artifact — use straddle % not IV.
3. **FACT/INFERENCE — Oil is transit premium, not US scarcity:** Brent Feb $90.80, Feb–Mar backwardation $2.58, Brent–WTI $9.87, while EIA showed crude/gasoline/distillate builds; JMIC SEVERE Dec 20, no verified Dec 24–26 Hormuz incident. Sunday Globex 17:00 CT is first price discovery.
4. **FACT — Quiet income/calendar:** No declared regular ex-dividend in Dec 26–Jan 23 window (SPY potential Dec 31 excise undeclared); MSFT 24 consecutive increases, next ex Feb 18, 2027.
5. **FACT/INFERENCE — Quant discipline, no alpha claim:** 2 new WATCH candidates (#697–698 ledger), both headline effects shrink under honest checks; no TEST/INTEGRATE.

Contradiction resolved: premium "calm" IV vs futures war premium — different tenors/channels; IV is Dec 24 marks with no earnings binary, oil front curve prices transit risk. Neither overrides the other. Claims (claims 184.5k NEUTRAL) vs payrolls (+47k CUT): hiring stalled, layoffs absent.

## 1. Earnings Event desk
**FACT: No watchlist earnings Dec 26, 2026–Jan 9, 2027.** SPY/QQQ ETFs, no issuer earnings. Single names Yahoo-estimated (`isEarningsDateEstimate:true`, exact dates UNVERIFIED, AMC INFERENCE from 21:00 UTC stamp), pulled 2026-12-26T21:27Z Yahoo query2 v10 quoteSummary cookie+crumb; unchanged vs Dec 25.

| Symbol | Next earnings est. | Consensus EPS/Rev | Spot Dec 24 |
|---|---|---|---|
| MSFT | Wed Jan 27, 2027 AMC | $4.85 / $96.67B | $466.63 |
| TSLA | Wed Jan 27, 2027 AMC | $0.50 / $29.13B | $393.52 |
| AAPL | Thu Jan 28, 2027 AMC | $2.92 / $156.58B | $345.67 |
| NVDA | Wed Feb 24, 2027 AMC | $2.87 / $130.45B | $141.83 |

**FACT dispersion:** TSLA EPS range $0.36–$0.88 (~103% of mean, 29 analysts); NVDA revenue $116.67–138.00B (~16% mean, 43); MSFT tightest EPS $4.78–4.97. **INFERENCE:** use low end for margin-of-safety on TSLA/NVDA, not mean.
Nasdaq earnings API timed out Dec 28/Jan 4/Jan 8 — UNVERIFIED leg. SEC EDGAR: no 8-K 2.02/pre-announcement since Dec 20 (AAPL Form 4 Dec 23, 144 Dec 22 only) — FACT.
Implied move: N/A in-window; Jan/Feb UNVERIFIED (tenor basis mismatch). Historical 2026 mean|move| carried Dec 25 (EDGAR dates, Yahoo v8, not recomputed): AAPL 3.24%, MSFT 7.40%, NVDA 4.72%, TSLA 6.15%.
**Verdict:** Thesis no earnings binary 2 weeks. What would change: confirmed date pulled in, guidance 8-K, material consensus revision — none observed.

## 2. Dividend Opportunity desk
Window Dec 26–Jan 23, 2027. **FACT: no declared regular ex-date in window.** Only SPY potential Dec 31 excise slot, amount UNVERIFIED/not declared. QQQ pays Jan 11 but ex Dec 21 passed.

| Symbol | Latest/next declared | Pay | Flag |
|---|---|---|---|
| SPY | $2.3365 ex Dec 18; potential excise Dec 31 | Jan 29, 2027 | +23.7% vs Sep $1.889 recomputed; ETF variability not raise |
| QQQ | $1.18121 ex Dec 21 | Jan 11, 2027 | +57.2% vs Sep ~$0.7514; seasonal |
| AAPL | $0.27 ex Nov 12 paid Nov 16; next UNVERIFIED Feb estimates conflict | — | $0.26→$0.27 in 2026 +3.8% |
| MSFT | $0.98 ex Nov 19 paid Dec 10; next $0.98 declared Dec 2 ex Feb 18, 2027 | Mar 11, 2027 | Sep raise $0.91→$0.98 +7.7%; Dec unchanged |
| NVDA | $0.25 ex Dec 2 paid Dec 23; next undeclared | — | Held, no cut/special |
| TSLA | none ever | — | No initiation |

**FACT:** MSFT 24 consecutive annual increases incl Sep 2026 per dividend-count-standard.md; Dec unchanged does not increment. Scale Dec 24: SPY quarter 0.316%, QQQ 0.173%; annualized AAPL 0.31%, MSFT 0.84%, NVDA 0.71%.
**INFERENCE:** no payout margin-of-safety entry; durability signal only. **What would change:** State Street declares Dec 31 excise (recheck Dec 29–31) or any ex ≤Jan 23.
Nasdaq dividends: 200 no hits Dec 29/Jan 20, timeouts Dec 30/31 Jan 5/12 UNVERIFIED; conclusion rests Yahoo v8 events=div + issuers. Sources: https://www.ssga.com/library-content/products/fund-data/etfs/us/distribution/SPDR_Dividend_Distribution_Schedule.pdf ; https://news.microsoft.com/source/2026/12/02/microsoft-announces-quarterly-dividend-30/ ; Yahoo v8 chart events=div pulled Dec 26.

## 3. Overnight Premium desk (IV)
**Freshness FACT:** latest `nightly/2026-12-25-iv-inputs.json` as_of 2026-12-25T14:54:29-07:00 (13:54 PST Dec 25), age 23.6h at run — passes 26h guard, not STALE/MISSING. But Dec 24 closing marks: live Yahoo pull Dec 26 ~13:28 PST regularMarketTime 2026-12-24T18:00Z all six. Labeled last-close, not Dec 26 trading. File `_failover` unavailable, next_earnings null (Nasdaq timeout) supplemented Yahoo calendarEvents. Dec 23/24 files atm_iv null 6/6 post-expiry guard fail-closed.
**Front tenor artifact FACT/INFERENCE:** Dec 28 ATM IVs SPY 6.55% QQQ 9.60% AAPL 12.26% MSFT 17.25% NVDA 29.79% TSLA 22.29% vs yesterday file ~15% lower on identical Dec 24 prices — T shrink √(4/3). Do not compare to RV20. Tangible Dec 28 straddle % spot: SPY 0.47 QQQ 0.69 AAPL 0.88 MSFT 1.15 TSLA 1.58 NVDA 2.12.

Anchored Jan 15, 2027 (20 DTE), Yahoo v7 cookie+crumb Dec 26 / Dec 24 marks:
| Sym | Spot | Jan15 ATM IV | Straddle check | Jan8 IV | RV20 file | Max-day share | Contingent | LOO RV |
|---|---|---|---|---|---|---|---|---|
| SPY |740.23|11.92%|12.09%|11.14%|21.07%|33.08%|**YES**|~17.4%|
| QQQ |680.84|17.42%|17.76%|16.09%|28.68%|31.69%|**YES**|~24.6%|
| AAPL|345.67|20.26%|20.56%|19.15%|21.29%|29.54%|No|~18.6%|
| MSFT|466.63|28.51%|28.54%|27.21%|39.16%|14.86%|No|~37.4%|
| NVDA|141.83|48.11%|48.98%|46.78%|71.20%|33.94%|**YES**|~57.8%|
| TSLA|393.52|35.50%|36.09%|35.26%|55.11%|55.06%|**YES**|~37.1%|
LOO recomputed Yahoo v8 closes 19 returns Nov27–Dec24 ×√252 drop max day (Dec17 SPY/QQQ/NVDA, Dec7 TSLA). Vendor vs straddle agree 0.03–0.87pp FACT. Jan8→15 mild contango, no front hump.
Earnings: MSFT/TSLA Jan27, AAPL Jan28, NVDA Feb24 estimates — none inside Dec28/Jan15; Jan29 straddles estimates, not clean.
**Verdict INFERENCE:** no name rich; IV<RV20 all six, <LOO 5/6. WINDOW-CONTINGENT SPY/QQQ/NVDA/TSLA — do not quote clean. AAPL/MSFT clean, neither rich. NVDA level≠richness. IV rank UNVERIFIED all six (no free 52wk history). What would change: Dec28 reopen marks, jump days aging out (~mid-Jan), earnings moving in, sourced IV history.

## 4. Open Quant/AI Model Lab
Sweep arXiv Dec24–25 q-fin, SSRN, dividend, purged WF, APIs deduped ledger (696 pre). Other legs only already-ledgered/stale. Scored via `hedge_desk.research_intelligence.assess_source` read-only.
| # | Candidate | Score | Disp |
|---|---|---|---|
|697|He/Rachev Which Covariance Errors Matter for Interest Rate Hedging? arXiv:2612.40368v1 Dec24 https://arxiv.org/abs/2612.40368v1|54 (3/3/3/4/3 repro False)|WATCH|
|698|Kailasam et al Collective Dynamics Eigen-Entropy arXiv:2612.41379v1 Dec24 https://arxiv.org/abs/2612.41379v1|51 (3/3/3/3/3 repro False)|WATCH|
697 FACT abstract: exposure weighting 9/9 unhedged reconstruction, 1/9 at model positions; selection 7/9 none survives multiplicity; vs fixed sample cov 3 cells, turnover up (UNVERIFIED beyond abstract). INFERENCE judge rates models by constrained loss, multiplicity-adjust.
698 FACT abstract: 347 S&P stocks 2001–Nov2026, mean-correlation-only mixture reproduces transition rarity/persistence; synchronised state 102/285 crisis windows; AI basket diverges at times (retrospective, UNVERIFIED beyond abstract). INFERENCE cheap mean-correlation read testable, touches NVDA/MSFT concentration.
**Verdict:** thin holiday, discipline not alpha, no TEST/INTEGRATE. What would change code/data or prototype beating IV rank. **FACT ledger rows #697–698 appended + Jidoka entry, re-grep verified.**

## 5. Weather/War/Logistics Futures Event desk
Last close Thu Dec24 shortened, Fri closed. **FACT CME:** energy/metals early close Dec24 12:45 CT grains 12:05, Globex reopen Sun Dec27 17:00 CT energy/metals/index 19:00 grains; Dec31 normal, Jan1 closed. https://www.cmegroup.com/trading-hours
**FACT funding:** Further Continuing Appropriations H.R.1520 House Dec9 344–74 Senate Dec11 82–14 signed Dec12, most agencies thru Mar19, 2027. No shutdown/blackout. https://www.crapo.senate.gov/media/newsreleases/12/11/2026/crapo-statement-on-continuing-resolution
Energy Feb2027 Dec24: Brent $90.80 (+0.15), WTI $80.93 (−0.36), spread $9.87, Brent Mar $88.22 backwardation $2.58. FACT both >3% down Dec23 after Trump ruled out immediate Iran action, >40% annual gains track. INFERENCE near-term transit premium headline-elastic, not long shortage.
EIA week ended Dec18 released Dec23 FACT: crude +0.828M to 423.3M, gasoline +0.877M 227.2M, distillate +1.7M 115.0M (−3% 5yr), SPR −3.7M 259.4M, util 98.2%, prod ~14.2M b/d. Next WPSR Wed Dec30 10:30 ET. INFERENCE US not tightening.
Natgas Jan2027 $3.444 −2.8% Dec24 lowest since Nov30, Feb ~$3.10–18, expiry Dec29; storage −101 Bcf to 3,655 Bcf week Dec18 above 5yr (exact % UNVERIFIED), next Dec31 10:30 ET; warm Dec29–Jan6 forecast FACT-as-forecast. INFERENCE weather marginal.
Hormuz FACT JMIC124 Dec20 SEVERE, 12 struck since Dec1, no confirmed prior 72h, facilitated ~33/day Dec17–19 vs 138 baseline; AIS 225 crossings Dec1–21 avg10.7. UNVERIFIED no primary Dec24–26 incident. https://www.ukmto.org/-/media/ukmto/products/jmic_advisory_update_124_final_20-dec-2026.pdf
Ag Dec24 FACT Mar corn $4.45¾ Jan soy $12.79 Mar wheat $5.50¼; Dec WASDE yields unchanged corn179.6 soy53.3 ending 1.858B; next WASDE Jan12, 2027 12:00 ET, export sales Dec31 08:30 ET. Metals up Thu direction FACT exact close UNVERIFIED basis conflict (gold $3,646–3,668 range sources).
**Verdict:** transit/war crude premium vs loose US balances, warm natgas, no ag catalyst til Dec31/Jan12. What would change Hormuz attack/downgrade, Dec30 EIA draw, cold flip, Jan12 yields.

## 6. Box/Parity Observer
**FACT:** SPX + certain S&P indices 23h/5d calculation effective Sun Dec6, 2026, Cboe dissemination extended — overnight prints fresher, SPY American early-exercise/dividend still applies. https://www.cboe.com/indices/notices/general-notices/derivative/2026/
**FACT:** S&P growth style removed 12m momentum before Dec21 open — IVW/SPYG, not SPX/SPY parity. **FACT:** no material new parity-violation evidence; Dec results educational/hypothetical.
**INFERENCE verdict:** nothing material watchlist. European C−P=S−PV(K) after div; American gaps clear exercise/div/borrow/rate/timestamp/spread first. What would change synchronized executable box outside PV band or primary settlement notice.

## 7. Bonds & Rates desk
Sat no new prints, tally unchanged, live question Jan26–27 FOMC (Dec9 hike landed). desk7-core-indicators.md header stale Dec9 framing noted, no second page. Module `rates_desk.rates_environment()` REAL_FRED_RATES fred-public-csv as_of Dec26 FACT:
| DFF 4.14% Dec22 | EFFR 4.14% Dec23 | SOFR 4.19 / OBFR 4.13 Dec23 | 2Y DGS2 4.85% Dec22 | 10Y DGS10 5.02% Dec22 | 2s10s +17bp UPWARD | SOFR−EFFR +5bp |
Direction FACT 2s10s +22 Dec3 →+14 Dec9 →+17 Dec18 →+16 Dec21 →+17 Dec22; 10Y 5.08→4.92→5.02. INFERENCE funding orderly. (^FVX is 5Y, not used; 13W not in module pull.)
Core tally **4 HIKE / 2 CUT / 4 NEUTRAL** unchanged Dec24–25:
| Indicator | Read source as-of | Score | Broker POV |
|---|---|---|---|
|Core PCE|Nov +3.41% y/y +0.246% m/m FRED today|HIKE y/y leg|higher anchor, last PCE pre-Jan27|
|Breakevens|5y2.16 10y2.17 Dec24|NEUTRAL|anchored, real-yield 10Y|
|Michigan|3.5% Dec final U-M Dec18, FRED MICH Nov3.7 lags unused|NEUTRAL at tripwire|Jan8 >3.5 restores HIKE|
|Payrolls 3mo|+47k Nov−6 Oct+144 Sep+3 FRED|CUT|caps 25, Dec payrolls key|
|Claims 4wk|184.5k w/e Dec19|NEUTRAL|layoffs absent, flip >300k|
|JOLTS|7,739k Oct +404k Jul→Oct|HIKE|demand intact, stale|
|Real GDP|Q3 +4.25% ann recomputed|HIKE|backdrop|
|Housing starts|Nov1,191k −7.0% Aug→Nov|CUT|transmission, pace not anchor|
|HY OAS|3.55% Dec23 peak3.91 Dec15|NEUTRAL|no stress, watch >5|
|FOMC|Dec9 +25 to4.00–4.25 12–0, SEP end27 4.6%|HIKE|Dec30 minutes checkpoint|
Pricing FACT Kalshi KXFEDDECISION-27JAN lasts Hike25 $0.88 Hold $0.11 >25 $0.02 Cut25 $0.01 Cut> $0.01 sum1.03 normalized exactly25 85.4% any-hike87.4 hold10.7; mids sum1.015 exactly25 87.2 any88.7 hold10.3. Vs Dec24 hold faded. FedWatch ~85% exactly25 Dec24 settle secondhand corroborated; 100% outlier internally inconsistent UNVERIFIED unused. Disagreement venues 0–2pp same basis; market vs tally gap INFERENCE pricing PCE/vote/dot, softness = size cap.
Graham FACT 10Y5.02 Gordon g3% multiple 49.5x unchanged; earnings-yield spread UNVERIFIED no pull.
**Verdict INFERENCE:** 25bp Jan27 base, anchor 5.02% 10Y, support narrower than ~86% price. What would change claims>300k, Dec payrolls, Nov JOLTS −500k/3mo, Michigan Jan8, HY>5, breakeven>2.75, minutes pause, SOFR−EFFR ≥+10bp; any two dovish flips hold.
Sources repo module + FRED helper today, Kalshi direct, U-M sca.isr.umich.edu, Fed via JPM/AGNC summaries labeled.

---
*All desks: FACT/INFERENCE/SPECULATION/UNVERIFIED as labeled; no speculation relied upon. Paper-only.*
