# Hedge-Desk Daily Research — Tue 2026-12-29

Run: 13:30 America/Los_Angeles. Watchlist: SPY, QQQ, AAPL, MSFT, NVDA, TSLA.
Research/input only, paper-only. No trade authorization, no Risk of Ruin.
Labels: FACT / INFERENCE / SPECULATION / UNVERIFIED. Value lens: mispricing and margin of safety.

## Synthesis — decision-relevant items

1. **Rates anchor stays ~5%, January hike priced firmer than indicators support (INFERENCE).**
   FACT: Dec 9 FOMC +25bp to 4.00–4.25%, 12–0. Dec 28 FRED: 10Y 5.04%, 2Y 4.85%, 2s10s +19bp, SOFR−EFFR +8bp.
   Desk 7 tally 4 HIKE / 2 CUT / 4 NEUTRAL (housing flipped CUT; payrolls 3-mo +47k CUT; core PCE y/y +3.41% HIKE).
   Kalshi Jan exactly-25bp last $0.87, leg sum $1.05, normalized 82.9%; FedWatch secondhand 82.7% same basis. Any-hike Kalshi normalized 84.8%, separate basis.
   INFERENCE: market prices PCE+guidance; tally erosion argues January likely, not locked. Margin of safety thin at unchanged prices; do not lower discount anchor because December is done. Next test: Dec 30 FOMC minutes 2pm ET.

2. **No earnings or regular dividend binary in the near window; late-January concentration is the event (FACT/INFERENCE).**
   No watchlist earnings Dec 29–Jan 12. Estimated, not issuer-confirmed: MSFT/TSLA Jan 27 AMC, AAPL Jan 28 AMC, NVDA Feb 24 AMC (vendor disagreements noted in Desk 1).
   No declared regular ex-dividend Dec 29–Jan 26; only possible SPY excise Dec 31 undeclared/UNVERIFIED, QQQ pays Jan 11.
   Historical mean |earnings reaction| n=4: MSFT 7.40%, TSLA 6.15% (median 3.51%), NVDA 4.72%, AAPL 3.24%.

3. **No certifiable rich premium (INFERENCE).**
   Nightly IV file 2026-12-28 as_of 2026-12-28T14:54:32−07:00, ~23.6h old, inside 26h guard, but atm_iv null 6/6 (expiry-day guard). Live Yahoo supplement Dec 29 close used and labeled.
   Anchor Jan 29 (31d) IV vs RV20 to Dec 24: SPY 12.8 vs 21.1, QQQ 18.6 vs 28.7, NVDA 47.6 vs 71.2, TSLA 46.4 vs 55.1 — all WINDOW-CONTINGENT (single day >30% variance; TSLA 55.1%), so no clean cheap/rich verdict. Clean names AAPL 23.6 vs 21.3 and MSFT 39.0 vs 39.2 price Jan 27–28 earnings inside anchor: premium into binary = avoid. IV rank UNVERIFIED (no 30d IV history).

4. **Hormuz premium sits in Brent–WTI spread, not WTI flat price; natgas winter premium collapsed (FACT/INFERENCE).**
   WTI $78.74, −1.44% Dec 29; Brent Dec 29 move UNVERIFIED (Feb expiry roll; level $86.87 withheld as move). Dec 28 Brent−WTI $10.26. EIA next Wed Dec 30 10:30 ET; latest crude +828K to 423.3M, refineries 98.2%.
   Natgas Jan settled Dec 28 $2.987, −13.3% from Dec 24; Feb $2.771, Mar $2.216; storage +6.6% vs 5-yr avg. Curve prices winter risk out. Gold $3,553, −1.39%.

5. **No parity dislocation; index methodology change does not alter SPY/QQQ parents (FACT).**
   SPY Jan 22 2027 parity implied forwards 738.32–738.44 across strikes 731–741, spot 736.27 — internally consistent. S&P value/growth definitions changed Dec 21 (>$375B passive affected reported); Nasdaq-100 reconstitution Dec 21, no watchlist adds/removes.
   Quant lab: 3 new WATCH candidates #705–707 appended to ledger; none TEST/INTEGRATE.

Contradictions resolved: Earnings dates from Premium desk (Yahoo timestamps) match Earnings desk estimates; exact days remain UNVERIFIED/vendor-estimated. Premium “IV below RV” does not contradict “no rich premium” because four RV windows are contingent and clean names contain earnings. Rates market pricing vs tally disagreement is named, not averaged away.

---

## 1. Earnings Event Desk

Question: watchlist earnings binary Dec 29 2026–Jan 12 2027? As of Dec 29 21:28 UTC, Yahoo first, Zacks/Seeking Alpha corroboration.

FACT: None in window. SPY/QQQ are ETFs, no corporate earnings. Next dates vendor-estimated, `isEarningsDateEstimate: true`, not issuer-confirmed.

| Symbol | In window | Next earnings est. | Timing | Implied move | Hist avg \|reaction\| n=4 |
|---|---|---|---|---|---|
| SPY | No, ETF | N/A | — | N/A | N/A |
| QQQ | No, ETF | N/A | — | N/A | N/A |
| AAPL | No | Thu 2027-01-28 | AMC | UNVERIFIED for Jan | 3.24%, median 2.57% |
| MSFT | No | Wed 2027-01-27 | AMC | UNVERIFIED | 7.40%, median 6.96% |
| TSLA | No | Wed 2027-01-27 | AMC | UNVERIFIED | 6.15%, median 3.51% |
| NVDA | No | Wed 2027-02-24 | AMC | UNVERIFIED | 4.72%, median 4.18% |

Date conflicts FACT: AAPL some aggregators Jan 27 vs Yahoo/Seeking Alpha Jan 28; MSFT Seeking Alpha Jan 28 vs Yahoo/Zacks Jan 27; NVDA Seeking Alpha Feb 17 vs Yahoo/Zacks Feb 24. Exact day UNVERIFIED; none-in-window robust.
Implied move: no in-window binary; a Jan straddle today prices ~30d diffusion plus print, so no earnings-implied number issued (fail closed).
Historical method FACT: Yahoo v8 adjusted closes, first trading day after AMC report vs report-day close, last 4 quarters. AAPL +0.46,+3.24,−7.35,−1.90; MSFT −9.99,−3.93,+15.51,−0.16; NVDA −5.46,−1.77,+8.74,−2.89; TSLA −3.45,−3.56,−14.52,−3.08 (%). INFERENCE: n=4 small/regime-specific, includes guidance/macro.
What changes verdict: issuer date into window, preannouncement 8-K, guidance update.
Failures: Nasdaq earnings calendar timeout/empty; fallback Yahoo + corroboration. EDGAR not needed for future estimated dates.
Sources: Yahoo quoteSummary calendarEvents/earnings https://query2.finance.yahoo.com/v10/finance/quoteSummary/{AAPL,MSFT,NVDA,TSLA}?modules=calendarEvents,earnings ; Yahoo v8 chart; Zacks and Seeking Alpha earnings pages for MSFT/TSLA/NVDA/AAPL as cited by desk (zacks.com, seekingalpha.com/symbol/{}/earnings).

## 2. Dividend Opportunity Desk

Window Dec 29 2026–Jan 26 2027. As of Yahoo v8 Dec 29 21:00 UTC.

FACT: No declared regular ex-dividend in window. Only possible SPY excise Dec 31, amount UNVERIFIED/undeclared. Only in-window pay QQQ Jan 11 ($1.1812, ex Dec 21). SPY pays Jan 29, outside window. No cuts/specials found.

| Symbol | Last ex / amount | Pay | Next declared | Vs prior | Price 12/29 | Yield basis |
|---|---|---|---|---|---:|---|
| SPY | 2026-12-18 / $2.3365 | 2027-01-29 | excise slot 12/31 undeclared | +23.7% vs Sep, fund seasonality | 736.27 | TTM $7.927 = 1.08% |
| QQQ | 2026-12-21 / $1.1812 | 2027-01-11 | none | +57.3% vs Sep, seasonality | 674.72 | TTM $3.478 = 0.52% |
| AAPL | 2026-11-12 / $0.27 | 2026-11-16 | none; Feb cadence INFERENCE | flat; May raise $0.26→$0.27 +3.85% | 343.40 | forward 0.31% |
| MSFT | 2026-11-19 / $0.98 | 2026-12-10 | ex 2027-02-18 pay 2027-03-11 $0.98 | flat; Sep raise $0.91→$0.98 +7.69% | 461.84 | forward 0.85% |
| NVDA | 2026-12-02 / $0.25 | 2026-12-23 | none; Mar cadence INFERENCE | flat; Jun $0.01→$0.25 | 140.11 | forward 0.71% |
| TSLA | none, never paid cash dividend | — | none | — | 384.24 | 0% |

FACT: MSFT 24 consecutive annual increases per ~/workspace/hedge-desk-research/dividend-count-standard.md incl Sep 2026; Feb 2027 same $0.98 does not move count; no 2027 raise announced.
INFERENCE: NVDA/AAPL dividend growth real but yields provide no margin-of-safety cushion at these prices; SPY/QQQ Dec jumps are seasonality, not raises — TTM is comparable basis.
What changes: SPY excise declaration, AAPL Feb declaration, TSLA initiation, NVDA/MSFT run-rate change.
Failures: Nasdaq dividends API hung/timeout; Yahoo v8 events primary fallback, pay dates secondary aggregators flagged.
Sources: Yahoo v8 chart events=div https://query1.finance.yahoo.com/v8/finance/chart/{SYMBOL}?range=2y&interval=1d&events=div%2Csplit ; MarketBeat SPY, Seeking Alpha QQQ, dividend tracker/Finbold MSFT, Nasdaq/StockAnalysis NVDA, Investopedia AAPL.

## 3. Overnight Premium Desk (IV)

Question: premium rich vs realized at common ~30d tenor after stale-jump and earnings screens?

FACT freshness: 2026-12-28-iv-inputs.json as_of 2026-12-28T14:54:32−07:00, age ~23.6h, inside 26h guard; atm_iv null 6/6 expiry-day guard; next_earnings null Nasdaq timeout; RV window Nov 27–Dec 24.
FACT live supplement: Yahoo v7 cookie+crumb Dec 29 21:28Z, spot 21:00Z. Front Dec 30 1d, anchor Jan 29 2027 31d all names.
UNVERIFIED IV rank: no free 30d IV history; archive tenor-mismatched.

| Sym | Spot | Front IV | Anchor IV | RV20 | Anchor−RV | Max 1d var share | Window | Skew anchor | Earnings in anchor |
|---|---:|---:|---:|---:|---:|---:|---|---:|---|
| SPY | 736.27 | 8.4% | 12.8% | 21.1% | −8.2pp | 33.1% | CONTINGENT | +6.1pp | — |
| QQQ | 674.72 | 11.8% | 18.6% | 28.7% | −10.1pp | 31.7% | CONTINGENT | +5.5pp | — |
| AAPL | 343.40 | 14.0% | 23.6% | 21.3% | +2.3pp | 29.5% | clean | +1.6pp | Jan 28 est |
| MSFT | 461.84 | 17.6% | 39.0% | 39.2% | −0.2pp | 14.9% | clean | 0.0pp | Jan 27 est |
| NVDA | 140.11 | 28.5% | 47.6% | 71.2% | −23.6pp | 33.9% | CONTINGENT | −1.5pp | Feb 24 outside |
| TSLA | 384.24 | 23.6% | 46.4% | 55.1% | −8.7pp | 55.1% | CONTINGENT | +1.5pp | Jan 27 est |

Term structure FACT: smooth contango, no front hump; MSFT Jan22→29 +9.9pp, TSLA +8.5pp, AAPL +3.4pp = earnings hump INFERENCE. Straddle-mid/spot anchor SPY 3.0%, QQQ 4.4%, AAPL 5.4%, MSFT 8.8%, NVDA 11.1%, TSLA 10.8%, consistent with vendor IV.
Verdict INFERENCE: no clean rich-premium read, nothing clears margin-of-safety bar on evidence. WINDOW-CONTINGENT verdicts SPY/QQQ/NVDA/TSLA; clean AAPL/MSFT price binary. NVDA elevated Jan IV 46–48% but RV basis contingent, richness uncertifiable.
What changes: dominant day ages out, post-earnings clean anchor IV≥RV, real 30d IV history, NVDA IV holds ~47% as window cleans.

## 4. Open Quant/AI Model Lab

INFERENCE: 3 new candidates, all WATCH, none TEST/INTEGRATE. Ledger appended #705–707 (859→863 lines verified), scorer hedge_desk.research_intelligence.assess_source read-only.

| # | Candidate | Source/date | Score | Disposition | URL |
|---|---|---|---:|---|---|
| 705 | Cao et al. QuantitativeFinance-Bench | arXiv:2612.44333v1 Dec 28 2026 | 62 | WATCH, signal3 data3 impl4 risk4 cred4, not reproducible | https://arxiv.org/abs/2612.44333v1 |
| 706 | Goldman/Hendler/Galil idiosyncratic variance forecasts | SSRN 7808138 Dec 21 2026 | 62 | WATCH, signal4 data3 impl4 risk3 cred4 | https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7808138 |
| 707 | KeremTT/crypto-microstructure-20d | Hugging Face from Dec 6 2026 | 55 | WATCH, signal2 data4 impl2 risk2 cred2, licence blocks | https://huggingface.co/datasets/KeremTT/crypto-microstructure-20d |

FACT abstract-level: QF-Bench 86 tasks >3,300 assertions incl parity, best 61.7% pass@1 vs 42.6% baseline, source-reported UNVERIFIED beyond abstract. Goldman pooled GBM OOS 2014–2024 median RMSE ~10% below ARMA, 74% firms better, UNVERIFIED; bias diagnostic transferable INFERENCE. KeremTT 8.68M rows L2, no single licence FACT.
No new dividend-forecasting candidate. Queries and dedup list in desk return; already-ledgered items not re-appended.
What changes: code/data release #705/#706, licence clearance #707.

## 5. Weather/War/Logistics Futures Event Desk

As of Yahoo v8 Dec 29 ~21:16 UTC energy/metals, ~19:20 UTC grains. Continuous =F vendor mappings; moves withheld where mapped month rolled.

| Ticker | Dec 29 | Dec 28 | Change | Note |
|---|---:|---:|---:|---|
| CL=F WTI | 78.74 | 79.89 | −1.44% | Feb |
| BZ=F Brent | 86.87 | 90.15 | UNVERIFIED withheld | Feb expires Dec 30, likely roll |
| NG=F | 2.791 | Feb settle 2.771 | +0.72% like-for-like | Jan expired Dec 29 |
| GC=F gold | 3553.0 | 3603.1 | −1.39% | Feb |
| SI=F | 41.315 | 41.553 | −0.57% | |
| HG=F | 5.436 | 5.395 | +0.76% | |
| ZC=F corn | 445.25c | 437.50c | +1.77% | |
| ZW=F wheat | 548.25c | 538.00c | +1.90% | |
| ZS=F soy | 1260.25c | 1256.75c | +0.28% | |
| ES=F / NQ=F | 7451.5 / 27996.75 | 7480.25 / 28184.75 | −0.38% / −0.67% | context |

Catalysts FACT: Hormuz effectively closed Day 304 since Feb 28 2026, 14 transits Dec 23 vs ~88 norm, JMIC 16 vessels struck Dec 1–27 SEVERE, two ships hit Dec 28 incl Bu Samra; Iran mine claims UNVERIFIED. EIA petroleum next Wed Dec 30 10:30 ET week ending Dec 25; latest Dec 23 crude +828K to 423.3M, gasoline +0.9M, distillate +1.7M (~3% below 5yr avg), refinery 98.2%. EIA gas Thu Dec 31; latest −101 Bcf, 3,655 Bcf, +6.6% vs 5yr avg; poll ~78 Bcf draw. Natgas Jan −13.3% Dec 28 warm Jan forecasts + record output ~115.8 Bcf/d. USDA WASDE Dec 10, next Jan 12 2027 12:00 ET with Crop Production + Grain Stocks. EU gas storage 54.84% Dec 27.
Curve FACT: natgas Jan 2.987 → Feb 2.771 → Mar 2.216 → Apr 2.219 backwardation. Crude curve UNVERIFIED named-contract; Dec 28 Brent−WTI $10.26 FACT arithmetic.
INFERENCE: crude not pricing incremental Hormuz shock this week; spread/freight carries premium; US stocks at average buffer watchlist. Grain bounce positioning, no USDA catalyst until Jan 12.
UNVERIFIED: Brent move/crude curve, Iran mines, federal funding post-Dec 11 (not assumed; releases on schedule).
Sources: Yahoo v8; eia.gov petroleum weekly; usda.gov WASDE; UKMTO/JMIC; hormuz SITREP Dec 29; Reuters/LSEG via reports.

## 6. Box/Parity Observer

As of Dec 29 21:28 UTC.
FACT: S&P DJI value/growth methodology rebuilt effective Dec 21 2026; value 4 measures incl intangibles-adjusted book/price, growth drops momentum; >$375B passive affected reported Dec 28. INFERENCE: breaks style backtest comparability, no SPY parent/parity impact.
FACT: Nasdaq-100 reconstitution Dec 21: ANT, GM, HLT, KMB, MDLN in; ALNY, CRWV, DXCM, MCHP, ODFL out; no watchlist change.
FACT: no fresh parity-violation/box research; hits stale/educational. No new Cboe methodology late Dec found.
Parity snapshot FACT live Yahoo: SPY spot 736.27, Jan 22 2027 K736 call 10.31/10.40 put 7.92/8.01, Cmid−Pmid +2.390, implied forward 738.39, band [738.30,738.48]; strikes 731–741 forwards 738.32–738.44. INFERENCE forward premium +2.12 (+0.29%/24d) financing net dividends, not violation. Caveats American exercise, post-close quotes, undiscounted.
Sources: fool.com Dec 28 S&P value; SEC SPDR supplement Dec 18; nasdaq.com reconstitution Dec 12; cboe.com notices 2026.
What changes: primary methodology notice after Dec 21 affecting parents, executable parity study.

## 7. Bonds & Rates Desk

Question: after December hike, do indicators support another January 25bp, and discount anchor?
FACT: FOMC Dec 9 +25bp to 4.00–4.25%, 12–0, IORB 4.15% Dec 10; next Jan 26–27 2027. Source federalreserve.gov monetary20261209a1.pdf. SEP reported two more 2027 hikes median ~4.6%, secondhand.
Module rates_desk.rates_environment() REAL_FRED_RATES fred-public-csv, latest Dec 28.

| Series | Latest Dec 28 | Read |
|---|---:|---|
| EFFR/DFF | 4.14% | 1bp below IORB |
| DGS2 | 4.85% | |
| DGS10 | 5.04% | Dec 3 5.08, Dec 9 4.92 |
| 2s10s | +19bp | +14 Dec 9, steepened +5bp; UPWARD_SLOPING |
| SOFR | 4.22% | SOFR−EFFR +8bp, was +4 Dec 3 |
| OBFR | 4.14% | = EFFR |

INFERENCE: +8bp into year-end seasonal funding, not yet stress; anchor ~5.04%, Gordon at g3% 49.0x vs 48.1x at 5.08 arithmetic only.

Core tally 4 HIKE / 2 CUT / 4 NEUTRAL, was 4/1/5 Dec 6 housing flipped.

| Indicator | Read | Score | Broker POV |
|---|---|---|---|
| Core PCE Nov | y/y +3.41%, m/m +0.246% | HIKE y/y | anchor fires, keep higher discount |
| Breakevens 5/10y Dec 28 | 2.17/2.17% | NEUTRAL | anchored, trip >2.75 |
| Michigan Dec final | 3.5% yr-ahead, 3.2 long | NEUTRAL at tripwire | Jan 8 prelim test |
| Payrolls 3mo | Nov −6k Oct +144k Sep +3k avg +47k | CUT | hold case evidence |
| Claims 4wk | 184.5k, w/e Dec 19 181k | NEUTRAL | no labor break |
| JOLTS Oct | 7,739k, +404k/3mo, stale no Nov | HIKE stale | do not overweight |
| Real GDP Q3 | +4.25% ann recomputed | HIKE | backdrop |
| Housing starts Nov | 1,191k, −7.0%/3mo | CUT new | transmission firing |
| HY OAS Dec 28 | 3.52% | NEUTRAL | no credit stress |
| FOMC guidance | 12–0 hike, minutes Dec 30 | HIKE | minutes test |

Market pricing Jan 2027 FACT Kalshi pull Dec 29 21:28Z last_price_dollars legs: cut>25 $0.01, cut25 $0.01, hold $0.14, hike exactly25 $0.87, hike>25 $0.02, sum $1.05. Normalized exactly25 82.9%, hold 13.3%, >25 1.9%, cuts 1.0% each; any-hike 84.8% separate basis. FedWatch secondhand exactly25 82.7% hold 17.3%; outlier 100% carried not lead.
Disagreement: market ~83% firmer than weakening 4/2/4 tally.
Verdict INFERENCE thesis January 25bp base case, tally eroding, discount anchor 5.04%, margin safety thin. Evidence PCE/GDP/guidance/claims/breakevens/HY. Disconfirming payrolls/housing/Michigan at tripwire/SOFR spread.
What changes: Dec 30 minutes pause faction; Dec payrolls 3mo <50k + claims toward 250k; Michigan Jan 8 >3.5; PCE m/m ≤0.15 y/y toward 3.0; HY >5 or claims >300k CUT regime.
Failures: module clean; JOLTS stale Oct; FedWatch/SEP secondhand; FRED lag Dec 28 schedule not outage; no Yahoo yields substituted.
Sources: FRED via module and fred_observations.py --limit=N; federalreserve.gov; sca.isr.umich.edu; api.elections.kalshi.com KXFEDDECISION-27JAN.
