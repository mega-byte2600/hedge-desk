# Hedge-Desk Daily Research — Fri 2026-12-25 (13:30 PT)

Research and input only. Paper-only. No trade authorization, no Risk of Ruin estimate.
Watchlist: SPY, QQQ, AAPL, MSFT, NVDA, TSLA. Lens: value / margin of safety.
Markets closed Christmas Day; spots/IV/futures are Dec 24 early-close marks unless labeled otherwise.

## Synthesis — 5 decision-relevant items

1. **Rates anchor stays high; January hike is base case (INFERENCE).** Desk 7 tally weakened to 4 HIKE / 2 CUT / 4 NEUTRAL (payrolls + housing now CUT), yet Kalshi normalized January 25bp hike = 86.3% (total hike 87.8%) and FedWatch secondhand ~86% — market prices core PCE +3.41% y/y and the unanimous Dec 9 hike, treating labor/housing softness as a size cap. 10Y 5.02% (Dec 22) keeps discount-rate / margin-of-safety math tight.
2. **No rich premium; no clean cheap-IV call either (FACT/INFERENCE).** Jan 15 anchor IV below RV20 on all six, but SPY/NVDA/TSLA WINDOW-CONTINGENT and QQQ/AAPL near threshold. MSFT only clean decisive IV<RV gap. Jan 29 step-ups on MSFT/TSLA/AAPL are earnings-binary premium — avoid treating as harvestable.
3. **No binary calendar risk near term (FACT).** No watchlist earnings Dec 26–Jan 8; next cluster est. MSFT/TSLA Jan 27, AAPL Jan 28, NVDA Feb 24 (all estimates, unconfirmed). No declared regular ex-dividend in next 4 weeks; only SPY potential Dec 31 excise slot, amount undeclared.
4. **Crude prompt tightness vs loose natgas (FACT/INFERENCE).** Brent Feb $90.80, Feb–Mar backwardation $2.58, Brent–WTI $9.87, Hormuz transits 126/week (−41.4%); U.S. crude stocks at 5-yr avg. Natgas Jan $3.444, storage surplus +6.6% vs 5-yr avg, warm outlook — curve needs sustained cold. Weekend headline risk asymmetric in crude.
5. **No quant TEST/INTEGRATE; style-index regime changed (FACT).** 6 new candidates scored, top 57 WATCH (FNUG hedging, Reliability Horizon). S&P style methodology live Dec 21 (growth drops momentum, value adds FCF/intangibles) — watchlist style switchers UNVERIFIED, do not infer flows.

Cross-desk contradiction resolved: Desk 7 indicator tally softened while market pricing firmed — both can hold if softness caps size (25bp not 50bp) rather than stopping January. Premium IV<RV vs high discount rate: trailing RV is jump-inflated; neither signals margin of safety at spot.

---

## 1. Earnings Event desk

**FACT: No watchlist earnings Dec 26, 2026–Jan 8, 2027.** SPY/QQQ ETFs. Next estimated (Yahoo quoteSummary pull 2026-12-25T21:29Z, `isEarningsDateEstimate: true`, unconfirmed = exact date UNVERIFIED; after-close INFERENCE from 21:00 UTC stamp):

| Symbol | Next est. | Consensus EPS / Rev | Spot Dec 24 |
|---|---|---|---|
| MSFT | Wed Jan 27, 2027 AMC est. | $4.85 / $96.67B | $466.63 |
| TSLA | Wed Jan 27, 2027 AMC est. | $0.50 / $29.13B | $393.52 |
| AAPL | Thu Jan 28, 2027 AMC est. | $2.92 / $156.58B | $345.67 |
| NVDA | Wed Feb 24, 2027 AMC est. | $2.87 / $130.45B | $141.83 |

FACT: Calendars disagree (TipRanks AAPL Feb 4, MSFT Jan 26, TSLA Feb 3; fin-node/Zacks agree Jan 27/28) — immaterial, all ≥3 weeks beyond window. Nasdaq earnings API timed out (HTTP 000, 3rd straight run) — Nasdaq leg UNVERIFIED. Consensus unchanged vs Dec 24. TSLA widest EPS dispersion (~104% of mean), NVDA widest revenue (~16%).

Options-implied move: NOT APPLICABLE in-window; for Jan/Feb prints UNVERIFIED (straddle prices weeks of tenor vol, basis mismatch vs 1-day move).

Historical earnings-day move (FACT, computed: EDGAR 8-K Item 2.02 dates, next-session close vs report-day close, Yahoo v8):

| Symbol | 2026 next-session moves | Mean \|move\| | Median \|move\| |
|---|---|---|---|
| AAPL | +0.46%, +3.24%, −7.35%, −1.90% | 3.24% | 2.57% |
| MSFT | −9.99%, −3.93%, +15.51%, −0.16% | 7.40% | 6.96% |
| NVDA | −5.46%, −1.77%, +8.74%, −2.89% | 4.72% | 4.18% |
| TSLA | −3.45%, −3.56%, −14.52%, −3.08% | 6.15% | 3.51% |

INFERENCE: MSFT/TSLA means are single-print artifacts; medians are planning numbers. TSLA fell after all four 2026 prints. What would change it: confirmed date pulled into window or pre-announcement 8-K — neither observed.

Sources: Yahoo query2 v10 quoteSummary + v8 chart (2026-12-25T21:29Z); SEC EDGAR submissions CIK0000320193 / 0000789019 / 0001045810 / 0001318605 (data.sec.gov); https://www.fin-node.net/finance/earnings

## 2. Dividend Opportunity desk

Window Dec 26–Jan 22. **FACT: No declared regular ex-dividend in window.** Only SPY potential Dec 31 excise slot, amount UNVERIFIED/not declared (State Street schedule) — re-check before year-end.

| Symbol | Ex in window | Latest/next declared | Pay | Flag |
|---|---|---|---|---|
| SPY | None regular; potential excise Dec 31 | $2.3365 ex Dec 18 | Jan 29, 2027 | +17.2% vs Dec 2025 $1.993 (recomputed); variability not a raise |
| QQQ | None | $1.1812 ex Dec 21 | Jan 11, 2027 | +57.2% vs Sep; seasonal Q4 step-up |
| AAPL | None declared | $0.27 ex Nov 12 | Next undeclared; Feb est. UNVERIFIED | Raised $0.26→$0.27 Apr 30 |
| MSFT | None | $0.98 ex Nov 19; next $0.98 ex Feb 18, 2027 declared Dec 2 | Mar 11, 2027 | Raised $0.91→$0.98 Sep 2026; Dec unchanged |
| NVDA | None declared | $0.25 ex Dec 2, paid Dec 23 | Next undeclared; Mar est. | Raised $0.01→$0.25 May/Jun 2026, held |
| TSLA | None | No dividend ever | — | No initiation |

FACT: MSFT 24 consecutive annual increases incl. Sep 2026 raise, per ~/workspace/hedge-desk-research/dividend-count-standard.md; Dec unchanged declaration does not increment. INFERENCE (value): payouts alone give no margin-of-safety entry; direction/durability is the signal. Nasdaq dividend API timed out — fallback Yahoo v8 dividend events + issuer/primary, Nasdaq confirmation UNVERIFIED.

Sources: Yahoo v8 chart events=div pulled 2026-12-25; https://www.ssga.com/library-content/products/fund-data/etfs/us/distribution/SPDR_Dividend_Distribution_Schedule.pdf ; https://investor.apple.com/dividend-history/default.aspx

## 3. Overnight Premium desk (IV)

Freshness: FACT latest file nightly/2026-12-24-iv-inputs.json as_of 2026-12-24T14:54:28-07:00, age 23.6h, inside 26h guard — but atm_iv null all six (pull after Dec 24 expiry death, failed closed). Usable for RV/stale-jump only. IV levels = labeled live Yahoo v7 cookie+crumb pull this session, Dec 24 early-close marks (13:00 ET), not Dec 25 trading. IV rank/percentile UNVERIFIED (no free history).

Anchor expiry 2027-01-15 (22d). ATM IV mean call/put, straddle-checked within 0.7pp all six (FACT):

| Sym | S Dec 24 | ATM IV | RV20 thru Dec 23 | IV−RV pp | Max-day var share | Window |
|---|---|---|---|---|---|---|
| SPY | 740.23 | 11.6% | 21.6% | −10.0 | 31.2% | WINDOW-CONTINGENT |
| QQQ | 680.84 | 17.0% | 30.0% | −13.0 | 28.5% | clean, near threshold |
| AAPL | 345.67 | 19.8% | 21.2% | −1.4 | 29.7% | clean, near threshold |
| MSFT | 466.63 | 27.9% | 38.8% | −10.9 | 15.1% | clean |
| NVDA | 141.83 | 47.0% | 71.2% | −24.2 | 33.9% | WINDOW-CONTINGENT |
| TSLA | 393.52 | 34.7% | 58.2% | −23.5 | 49.2% | WINDOW-CONTINGENT |

FACT: IV below RV20 all six — no rich premium. INFERENCE: gap is mostly jump-inflated RV window (Nov 25–Dec 23); contingent verdicts not clean "cheap IV". Second-basis RV thru Dec 24 barely moves (SPY 21.0, QQQ 29.2, AAPL 21.0, MSFT 38.2, NVDA 69.5, TSLA 56.7%). VIX Dec 24 close 14.82 (different tenor, cross-check only).

Term structure ATM IV: Dec 28 / Dec 31 / Jan 15 / Jan 29 — SPY 5.7/9.6/11.6/12.7; QQQ 8.3/13.9/17.0/18.3; AAPL 10.6/16.3/19.8/23.5; MSFT 14.9/25.6/27.9/37.7; NVDA 25.8/39.5/47.0/47.0; TSLA 19.3/29.8/34.7/43.0 (%). FACT/INFERENCE: Dec 28 has one trading day, calendar artifact; Jan 29 hump on MSFT/TSLA/AAPL matches est. earnings Jan 27–28 inside it, NVDA flat (Feb 24). Premium into Jan 29 for those three = binary, avoid as harvestable richness. What would change it: jump days aging out with RV staying high, confirmed earnings inside Jan 15, post-holiday repricing.

Sources: query1.finance.yahoo.com/v7/finance/options cookie+crumb, v8 chart, v10 calendarEvents; nightly IV-inputs file above.

## 4. Open Quant/AI Model Lab

Sweep Christmas Day; deduped vs ledger. All scored via hedge_desk.research_intelligence.assess_source this session, reproducible=False (no code verified, no GitHub ops). **No TEST/INTEGRATE.**

| # | Candidate | Score | Disp. |
|---|---|---|---|
| 692 | Zhong/Ouyang/Wu FNUG factor-neutral gated option hedging, arXiv:2612.30542 Dec 18 | 57 (4/3/3/4/3) | WATCH |
| 694 | Agrawal Reliability Horizon, arXiv:2612.37000 Nov 14 | 57 (3/3/4/4/3) | WATCH |
| 695 | Xu/Zheng/Yang CV inference near-tied procedures, arXiv:2612.26897 Dec 16 | 56 | WATCH |
| 691 | Iosifidis HERMES intraday foundation model, arXiv:2612.35709 Dec 21 | 51 | WATCH |
| 693 | Zhang GenAI moves prices / PEAD, SSRN 7811199 Dec 22 | 48 | WATCH |
| 696 | Sonntag Price of Being Right, arXiv:2612.40434 Dec 24 | 36 | ARCHIVE |

FACT (abstracts): FNUG daily SPX 2018–2025, ATM-call CVaR95 −16.9% vs delta-vega anchor, 27/27 settings — INFERENCE best design transfer (learned updates constrained, Greeks in control), blocker licensed chain history. Reliability Horizon: Kalshi calibration degrades with horizon, protocol blocks weak LLM recalibration — touches Desk 7. Zhang: GenAI shifts drift into announcement day, small/mid-cap concentrated — do not assume mega-cap PEAD persists; magnitudes UNVERIFIED. CV inference: paired-difference inference for near-tied models under purged walk-forward. HERMES: minutes horizon mismatch, design pattern only. No new dividend-forecasting/free-API candidate (FACT search returned ledgered items only).
Ledger: appended #691–#696 + run log to ~/workspace/hedge-desk-research/quant-lab-ledger.md (846 lines verified).
Sources: https://arxiv.org/abs/2612.30542 ; https://arxiv.org/abs/2612.37000 ; https://arxiv.org/abs/2612.26897 ; https://arxiv.org/abs/2612.35709 ; https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7811199 ; https://arxiv.org/abs/2612.40434v1

## 5. Weather/War/Logistics Futures Event desk

INFERENCE bottom line: Dec 24 settlements frozen until Sunday reopen. Prompt crude tightness (Hormuz) vs loose natgas (warm outlook, surplus). Next catalysts Dec 28–31 inspections/EIA/USDA, Jan 12 WASDE.

FACT Dec 24 closes (Yahoo v8 pull): ES 7,494.25 +0.71%; NQ 28,272.50 +0.46%; WTI Feb $80.93 −0.44%; Brent Feb $90.80 +0.17%; Henry Hub Jan $3.444 −2.8%; Gold Feb $3,646.70 +0.78%; Corn Mar $4.4575; Soy Jan $12.79; Wheat Mar $5.5025. CME closed Dec 25, reopen Sun Dec 27 evening CT; ICE Brent Mon Dec 28.

Crude/Hormuz FACT: Brent Feb–Mar backwardation $2.58 (90.80/88.22, Jun 82.96), Brent–WTI $9.87. UKMTO three Dec 24 incidents off Oman/Hormuz (tanker struck at anchor N of Sohar, casualties; Shinas tug/tanker; Khasab transit incident). Transits 126 latest week −41.4% from 215; flows 11.9 MMb/d to Dec 22 vs ~17.1 pre-war (Kpler via press). Iranian mine claims UNVERIFIED/disputed. EIA w/e Dec 18: crude +0.828 MMbbl to 423.3 (5-yr avg), gasoline/distillates up, SPR −3.7 to 259.4, utilization 98.2%, production ~14.2 MMb/d. INFERENCE: deliverability premium in prompt seaborne barrels, not U.S. shortage; marginal headline faded unless transits fall further. What would change it: transits <100/week or terminal outage; >180/week sustained no attacks bleeds premium.

Natgas/weather FACT: EIA storage −101 Bcf to 3,655 (w/e Dec 18), +6.3% y/y, +6.6% vs 5-yr avg; next Thu Dec 31 10:30 ET. Jan at Dec low, Feb ~36c under Jan; warmer Dec 29–Jan 6 forecasts; production ~113.7–115.5 Bcf/d near record, LNG feedgas ~20–21.8. SPECULATION/model risk: GFS warm Jan 2–7 vs ECMWF cold (HDD 332 vs 398) — warm January is scenario not settled. Outlier −12.7% crash claim rejected UNVERIFIED vs EIA/Yahoo.

Grains FACT: USDA FAS w/e Dec 17 corn sales 2.038 MMT (+56% vs 4-wk avg), soy 0.422 MMT marketing-year low, wheat 0.459. Dec WASDE corn ending stocks 1.858 bbu; next WASDE Tue Jan 12, 2027 12:00 ET. INFERENCE: soft Dec 24 = holiday squaring + China soy headline risk, Jan 12 adjudicates corn export cut.

Gov-data FACT: H.R. 1520 signed Dec 12 funding most agencies through Mar 19, 2027 — no shutdown/blackout; Dec 24 closure was Christmas holiday pulling releases to Dec 23. Next: USDA inspections Dec 28, EIA petroleum Dec 30, USDA export sales + EIA gas Dec 31, WASDE Jan 12.
Sources: Yahoo v8 chart; https://www.eia.gov/reports/upcoming.php ; https://www.usda.gov/about-usda/general-information/staff-offices/office-chief-economist/commodity-markets/wasde-report ; UKMTO/Kpler via press cited in desk return; NOAA holiday outlook.

## 6. Box/Parity Observer

FACT: S&P Dow Jones revised U.S. style methodology effective before open Dec 21, 2026 — growth drops 12-mo momentum; value intangibles-adjusted B/P, avg trailing/forward E/P, S/P, adds FCF/P. Affects style indexes, not headline S&P 500/SPY constituents directly. UNVERIFIED which watchlist names switched style/weight — do not infer flows. FACT: FTSE Russell 60/40 growth/value consultation closed Dec 22, no decision found Dec 25. FACT: Cboe Dec notices incl. restated VIX closes Dec 7, Russell 2000 covered-call consultation Dec 2, SPX 23/5 dissemination Dec 6 — detail UNVERIFIED. FACT: no new Dec 2026 parity-violation paper; Shin Aug 2026 2–3bp year-end SPX/RUT funding-basis wedge remains relevant — box rates crossing Dec 31 may embed balance-sheet cost, treat small apparent violation as implementation cost first (INFERENCE). Parity math outranks model.
Sources: https://www.cboe.com/indices/notices/general-notices/derivative/2026/ ; https://arxiv.org/html/2609.20224 ; style reporting Dec 18–20 (tradersdaily/basispointblog).

## 7. Bonds & Rates desk

Holiday: no Dec 25 prints; latest FRED Dec 22–24. Live question Jan 26–27, 2027 FOMC (Dec 9 landed). Consolidated doc worked, triggers unchanged.

Rates module run this session, mode REAL_FRED_RATES, source fred-public-csv-http-200 (FACT):

| Series | Value | As-of |
|---|---|---|
| DFF fed funds eff. | 4.14% | Dec 22 |
| DGS2 2Y | 4.85% | Dec 22 |
| DGS10 10Y | 5.02% | Dec 22 |
| SOFR / EFFR / OBFR | 4.19% / 4.14% / 4.13% | Dec 23 |

2s10s +17bp UPWARD_SLOPING (flattened from +22bp Dec 3, +14bp Dec 9). SOFR−EFFR +5bp, stable, no funding stress (FACT/INFERENCE). Module had no core-indicator block; indicators pulled direct FRED keyed helper (--limit= form) this session.

Tally **4 HIKE / 2 CUT / 4 NEUTRAL** (was 4/1/5 Dec 6; housing flipped CUT):

| Indicator | Read | Trigger | Broker POV |
|---|---|---|---|
| Core PCE | Nov y/y +3.41%, m/m +0.25% | HIKE | Pillar intact, y/y re-accelerated; keep discount anchor high |
| Breakevens 5Y/10Y | 2.16% / 2.17% Dec 24 | NEUTRAL | Anchored, 25bp steps room |
| Michigan yr-ahead | 3.5% Dec final (Nov 3.7) | NEUTRAL | Household leg out of hike case; FRED MICH lags, not used |
| Payrolls 3-mo | +47k (Nov −6k) | CUT | Dissent; caps size at 25bp |
| Claims 4-wk | 184.5k w/e Dec 19 | NEUTRAL | No deterioration; tempers payrolls |
| JOLTS | 7,739k Oct | HIKE | Demand not rolled; stale by construction |
| Real GDP | Q3 +4.25% ann. | HIKE | Above-trend backdrop |
| Housing starts | Nov 1,191k, −7.0% Aug→Nov | CUT (flipped) | Transmission showing; watch broadening |
| HY OAS | 3.55% Dec 23 (peak 3.91 Dec 15) | NEUTRAL | No credit stress |
| FOMC | Dec 9 +25bp to 4.00–4.25%, 12–0, IORB 4.15% | HIKE | Lean stated; end-2027 dot 4.6% secondhand UNVERIFIED vs SEP |

Market pricing January: Kalshi KXFEDDECISION-27JAN direct pull — Hike25 $0.88/$0.89, Hold $0.11/$0.12, normalized 25bp hike 86.3%, total hike 87.8%, hold 11.2% (arithmetic). FedWatch secondhand ~85–86% hike Dec 24–25. Disagreement: ~2pp venue gap, same direction; real gap indicators (softened) vs market (firmed from 56% Dec 6) — INFERENCE market prices PCE/vote/dots, softness = size cap.

Verdict INFERENCE: January 25bp hike base case; discount anchored 10Y 5.02%. Evidence PCE/JOLTS/claims/GDP/12–0 vote/market 86–88%; disconfirming payrolls/housing/Michigan argue 25 not 50, not hold. What would change it: claims >300k; Dec core PCE m/m ≤+0.15% y/y toward 3.0%; Nov JOLTS −500k/3mo; HY OAS >5%; Dec 30 minutes/speaker signaling pause — any two flip to hold.
Sources: repo rates_desk.rates_environment() today; FRED helper today; federalreserve.gov Dec 9 statement; sca.isr.umich.edu; Kalshi public API direct; FedWatch secondhand labeled. No Yahoo yields substituted.

---

*All seven desks returned. Source failures labeled in-section: Nasdaq earnings + dividend APIs timed out; IV-inputs atm_iv null (failed closed); FedWatch/dot secondhand. Paper-only research input.*
