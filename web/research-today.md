# Hedge-Desk Daily Research — Mon 2026-12-14 (13:30 PST run)

Watchlist: SPY, QQQ, AAPL, MSFT, NVDA, TSLA. Research/input only, paper-only. Lens: value / margin of safety. Labels: FACT / INFERENCE / SPECULATION / UNVERIFIED.

## Synthesis — decision-relevant items (contradictions resolved)

1. **Rates bind everything (Desk 7 + 5).** FACT: Dec 9 FOMC hiked 12–0, +25bp to 4.00–4.25%, SEP median 4.6% end-2027 (17/18 ≥+50bp more). Desk 7 tally 4 HIKE / 1 CUT / 5 NEUTRAL; Jan 26–27 another 25bp is base case ~80–86% (Kalshi ~82% mid, futures 80–86%). Discount anchor: 10Y 4.88% (Dec 11), cash hurdle EFFR 4.14%, 2s10s +14bp flattening, SOFR−EFFR −1bp (no funding stress). INFERENCE: margin of safety must be bought from price vs ~4.9% bond alternative, not assumed easing. Futures desk agrees: ES/NQ flat, VIX 24.52, DXY +0.8% — tight-money tape; cheaper crude/gas helps input costs but multiple compression is binding constraint.
2. **No earnings binary in window; earnings premium sits in Jan 29 tenor (Desks 1 + 3).** FACT: no watchlist earnings Dec 14–28. Next estimated: MSFT/TSLA Jan 27, AAPL Jan 28 (Yahoo) vs Feb 4 (Nasdaq/Zacks) — exact AAPL date UNVERIFIED, discrepancy named not averaged — NVDA Feb 24. FACT: Jan 29 IV hump vs Jan 15 in MSFT/TSLA/AAPL is that earnings premium; premium into Jan 29 in those names = premium into binary, avoid. Jan 15 and earlier carry no watchlist earnings.
3. **Premium: only MSFT clean rich; rest window-contingent (Desk 3).** IV-inputs file 2026-12-13, as_of 2026-12-13T13:54 PST, 23.6h old — inside 26h guard, levels supplemented with labeled live Dec 14 close Yahoo pull. MSFT Jan15 IV 37.0% vs RV20 34.4%/LOO 33.3%, not contingent — ~3–4pts rich. AAPL rich but WINDOW-CONTINGENT; SPY in line WINDOW-CONTINGENT (21.0% ≈ LOO 21.2%); QQQ/TSLA/NVDA IV below realized, all WINDOW-CONTINGENT — Nov 23 jump (not Nov 5, aged out) drives SPY/QQQ/NVDA variance. Do not read as cheap premium. IV rank UNVERIFIED all names (no free history).
4. **Distribution calendar, not income (Desks 2 + 6).** FACT: SPY ex Dec 18 (amount UNVERIFIED, pay Jan 29; possible Dec 31 excise UNVERIFIED); QQQ ex ~Dec 21 INFERENCE from cadence, amount/pay UNVERIFIED. No single name ex in next 4 weeks; NVDA $0.25 pays Dec 23 (ex Dec 2 passed). MSFT 24 consecutive annual increases per standardized count. Parity desk's SPY Dec 31 chain is consistent only after accounting Dec 18 ex-div + after-hours spot — same event, two desks, consistent.
5. **Futures price surplus, fade unverified Hormuz claims (Desk 5).** WTI $77.59/Brent $84.84 Mon after Fri −~6%; backwardation flattening (Brent Feb/Mar ~$1.50 vs ~$2.84 prior week); EIA builds, natgas +4.6% storage surplus vs weather rally. IRGC mine / Houthi pipeline claims UNVERIFIED/denied — no confirmed supply loss. Next hard catalysts: EIA petroleum Wed Dec 16 10:30 ET, natgas Thu Dec 17, Michigan final Fri Dec 18 (Desk 7 trigger ≥3.6% restores HIKE). Government funded: CR signed Dec 12 through Mar 19, 2027 per Desk 5 (primary bill-text UNVERIFIED) — no shutdown/blackout framing.
6. **Quant lab: validation plumbing (Desk 4).** 8 new candidates #633–#640 appended to ledger; 3 TEST (event-risk distribution #633, free SPY EOD chains #634, phantom mean-reversion accounting trap #635), 4 WATCH, 1 ARCHIVE, 0 INTEGRATE. No signal authorizes anything.

**Cross-desk contradiction check:** Premium desk flags front-tenor SPY/QQQ call-put IV split / parity fail vs 16:00 ET spot; Parity desk finds SPY Dec 31 chain consistent vs after-hours spot. Resolution (INFERENCE, both desks agree on mechanism): non-synchronous marks — options trade past equity close; stale-spot artifact, not violation. Earnings AAPL date conflict and Kalshi-vs-futures 3.5–5.5pp gap are carried as named disagreements, not averaged.

---

## 1. Earnings Event Desk

**Question:** Does any watchlist name report earnings during December 14–28, 2026, creating a binary event inside the research window? **As of:** Dec 14, 2026, 13:28 PST.

- **FACT:** No watchlist company scheduled Dec 14–28. Nasdaq calendar returned no AAPL/MSFT/NVDA/TSLA/SPY/QQQ entries any date in window (daily totals checked: Dec 14:17, 15:21, 16:21, 17:32, 18:16, 19–20:0, 21:6, 22:9, 23–27:0, 28:4).
- **FACT:** SPY/QQQ are ETFs, no corporate earnings.
- **INFERENCE:** No earnings binary for Premium desk to avoid in this window; does not establish premium attractive.
- **What would change it:** issuer announcement / SEC filing / updated calendar moving any name into Dec 14–28.

| Symbol | Earnings Dec 14–28? | Implied move | Next estimated beyond window |
|---|---|---|---|
| SPY/QQQ | No — ETF (FACT) | N/A | N/A |
| AAPL | No | N/A | UNVERIFIED exact: Yahoo Jan 28, 2027; Nasdaq/Zacks + MarketBeat Feb 4, 2027 |
| MSFT | No | N/A | Jan 27, 2027 est. (sources agree; still estimate) |
| NVDA | No | N/A | Feb 24, 2027 est. Yahoo/MarketBeat; Nasdaq/Zacks no date |
| TSLA | No | N/A | Jan 27, 2027 est. (sources agree; still estimate) |

FACT: Yahoo `isEarningsDateEstimate=true` all; Nasdaq dates algorithmically estimated. None issuer-confirmed.

Historical context only (INFERENCE — next-session close vs report-date close, last 4 prints, timing not separately verified): AAPL avg |move| 3.24%, MSFT 7.40% (incl +15.51% Jul), NVDA 4.72%, TSLA 6.15% (incl −14.52% Jul). One outsized move dominates MSFT/TSLA; not clean baselines.

Sources: Nasdaq earnings calendar API `https://api.nasdaq.com/api/calendar/earnings?date=YYYY-MM-DD` (every date Dec 14–28); Nasdaq/Zacks `https://api.nasdaq.com/api/analyst/{AAPL,MSFT,NVDA,TSLA}/earnings-date`; Yahoo quoteSummary calendarEvents/earnings; Yahoo v8 chart; MarketBeat cross-check https://www.marketbeat.com/compare-stocks/?Symbols=NASDAQ:NVDA,NASDAQ:GOOGL,NASDAQ:MSFT,NASDAQ:AAPL,NASDAQ:TSLA

## 2. Dividend Opportunity Desk

Window Dec 14, 2026–Jan 11, 2027, as of Dec 14 ~13:30 PST.

| Symbol | Ex-date in window | Amount | Pay | Yield | Status |
|---|---|---:|---|---|---|
| SPY | Fri Dec 18, 2026 FACT | UNVERIFIED not declared | Jan 29, 2027 FACT | 1.08% FACT | Quarterly; potential excise ex Dec 31 UNVERIFIED. Last $1.889 ex Sep 18. |
| QQQ | Mon Dec 21, 2026 INFERENCE (cadence) | UNVERIFIED | UNVERIFIED | 0.47%/$3.00572 ann. FACT | Ex Sep 21 $0.75143; Dec 22 2025 $0.79408. No declared Dec row Nasdaq/Yahoo at pull. |
| AAPL | None | — | — | 0.32%/$1.08 FACT | Last $0.27 ex Nov 12 paid Nov 16; +3.85% May; no cut/special. |
| MSFT | None | — | — | 0.89%/$3.92 FACT | Last $0.98 ex Nov 19 paid Dec 10; next declared $0.98 ex Feb 18, 2027 pay Mar 11. **24 consecutive annual increases** incl Sep 15 raise $0.91→$0.98 +7.69%, per dividend-count-standard.md. |
| NVDA | None (passed) | $0.25 | Dec 23, 2026 | 0.78%/$1.00 FACT | Ex Dec 2 declared Nov 17; $0.01→$0.25 Jun, held. |
| TSLA | None | — | — | N/A | FACT no dividend history/initiation. |

Verdict: thesis — nothing changes dividend-quality ranking; MSFT only long streak + ~0.9%; SPY/QQQ calendar events not income at these yields. What would change it: declared QQQ/SPY amounts, sizable excise, any declaration/initiation/cut/special before Jan 11.

Sources: Nasdaq dividends API `https://api.nasdaq.com/api/quote/{symbol}/dividends?assetclass=stocks` (QQQ etf); Yahoo v8 div events; State Street schedule https://www.ssga.com/library-content/products/fund-data/etfs/us/distribution/SPDR_Dividend_Distribution_Schedule.pdf and SPY page https://www.ssga.com/us/en/intermediary/etfs/state-street-spdr-sp-500-etf-trust-spy ; `~/workspace/hedge-desk-research/dividend-count-standard.md`


## 3. Overnight Premium Desk (IV)

**Freshness guard PASS with label.** FACT: `nightly/2026-12-13-iv-inputs.json`, as_of 2026-12-13T14:54:28-07:00 (13:54 PST Dec 13), age 23.6h at run start, inside 26h. Sunday pull on Dec 14 expiry (DTE 1) — weekend marks; IV levels from labeled live Yahoo pull Dec 14 close (21:27 UTC, cookie+crumb v7 + v8), file used for realized/stale-jump screen. Dec 14 expiry died 16:00 ET, excluded. Closes Dec 14: SPY 697.33 −1.13%, QQQ 631.80 −1.37%, AAPL 332.67 −1.77%, MSFT 428.19 −2.66%, NVDA 123.62 −3.07%, TSLA 362.57 +3.84%. IV rank/percentile UNVERIFIED all six.

Stale-jump screen (file window Nov 13–Dec 11):

| Symbol | File ATM IV | RV20 | Max 1-day var share | Contingent |
|---|---|---|---|---|
| SPY | 20.7% | 28.4% | 35.3% | YES |
| QQQ | 27.6% | 42.8% | 34.4% | YES |
| AAPL | 22.9% | 19.8% | 33.4% | YES |
| MSFT | 39.6% | 33.7% | 17.1% | No |
| NVDA | 60.3% | 129.4% | 61.1% | YES |
| TSLA | 46.4% | 73.5% | 30.5% | YES |

FACT (recomputed Yahoo v8 closes): Nov 5 aged out; dominant day now Nov 23 SPY/QQQ/NVDA, Dec 10 AAPL, Dec 7 TSLA, Dec 9 MSFT (clean).

Live term structure (Yahoo Dec 14 close, ATM mean call/put IV):

| Symbol | Front Dec15/16 | Dec 21 | Jan 15 | Jan 29 | Jan15 straddle | RV20 thru Dec14 | LOO RV20 |
|---|---|---|---|---|---|---|---|
| SPY | 19.8% ⚠ | 21.6% | 21.0% | 20.5% | 5.01% | 27.9% | 21.2% |
| QQQ | 27.1% ⚠ | 29.9% | 28.5% | 27.9% | 6.79% | 42.1% | 33.2% |
| AAPL | 26.4% | 27.6% | 25.7% | 27.8% | 6.08% | 20.4% | 17.7% |
| MSFT | 37.2% | 38.6% | 37.0% | 42.7% | 8.68% | 34.4% | 33.3% |
| NVDA | 60.0% | 60.8% | 59.1% | 57.9% | 14.26% | 129.1% | 69.7% |
| TSLA | 48.2% | 49.3% | 48.3% | 52.2% | 11.44% | 74.6% | 64.1% |

Sanity: Jan15 straddle-implied IV matches mean ATM within ~1.2pts all names. ⚠ Front SPY/QQQ call-put splits wide, C−P fails parity vs 16:00 ET spot — non-synchronous marks; front means UNVERIFIED as clean IV, use Dec 21+.

Earnings in window: MSFT Jan 27, TSLA Jan 27, AAPL Jan 28, NVDA Feb 24 (Yahoo estimates). Jan 29 hump MSFT/TSLA/AAPL = earnings premium — avoid premium into Jan 29 there.

Verdict: MSFT IV rich, only clean read (~3–4pts over realized). AAPL rich WINDOW-CONTINGENT. SPY in line WINDOW-CONTINGENT, no edge. QQQ/TSLA/NVDA IV below realized WINDOW-CONTINGENT — one-off vs complacency inseparable; short-gamma into ambiguity is steamroller. What would change: jumps aging out without replacement; 2–3 wks realized near LOO with IV unmoved (complacency) or realized collapsing to IV (one-off).

Sources: Yahoo v7 options/quote query1/query2 cookie+crumb + v8 chart pulled 2026-12-14 21:27 UTC; 2026-12-13-iv-inputs.json.

## 4. Open Quant/AI Model Lab

8 new candidates #633–#640 since Dec 13 sweep (#632): 3 TEST, 4 WATCH, 1 ARCHIVE, 0 INTEGRATE. Scored via `hedge_desk.research_intelligence.assess_source` (≥80 INTEGRATE/≥65 TEST/≥45 WATCH/<45 ARCHIVE). GitHub leg skipped per run ban; code links UNVERIFIED. Ledger checked first (632 rows), dedupe applied.

| # | Candidate | Score/Disp | Read |
|---|---|---|---|
| 633 | Lazarus/Stanton/Walden "Option-Implied Event Risk" 17 Nov 2026 https://ebenlazarus.github.io/EventRisk.pdf | 65 TEST | Nonparametric event-risk distribution from options; reportedly beats implied measures — UNVERIFIED abstract. Distribution/skew upgrade to straddle expected move. |
| 634 | marilux-data SPY EOD chains sample 10 Dec 2026 https://huggingface.co/datasets/marilux-data/spy-options-eod-chains-sample | 70 TEST | FACT card: 252,862 rows, 20d Nov 2026, all strikes incl 0DTE, NBBO/OI/Black-76 IV/Greeks. Free parity/IV fixture; recompute before trust. |
| 635 | Shcherbyna "Phantom Mean Reversion" SSRN 7757379 8 Dec https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7757379 | 66 TEST | Rolling-hedge P&L re-estimation term unearnable; median Sharpe +4.4–14.8 booked vs ~0 tradable — UNVERIFIED abstract. Accounting/placebo check for validation. Highest risk-value. |
| 636 | Shcherbyna "Alpha Readiness Level" SSRN 7764318 9 Dec | 63 WATCH | 1–9 evidence scale; complements purged WF, conditional on truthful declarations — UNVERIFIED. |
| 637 | Mthembu vol-managed momentum SSRN 7763939 8 Dec | 60 WATCH | Pre-registered tournament, finalist failed; protocol transferable, result p=0.05 — UNVERIFIED. |
| 638 | Dekker et al cross-market hedging SSRN 7807302 10 Dec | 56 WATCH | Dealer delta-hedging mechanical in calm, breaks in turmoil — UNVERIFIED; GEX reads regime-contingent. |
| 639 | Song/Ding QuantCrew arXiv:2612.08834 5 Dec https://arxiv.org/abs/2612.08834 | 57 WATCH | Replication agents/QPaperBench thin; steal gate checklist — UNVERIFIED. |
| 640 | Agarwal et al "Hallucinated Risk" SSRN 7733523 2 Dec | 37 ARCHIVE | Conceptual, secondary only; desk labeling protocol already covers. |

Verdict: value is validation plumbing not signals. What would change: sandbox failures demote each. Ledger: #633–#640 appended to `~/workspace/hedge-desk-research/quant-lab-ledger.md` lines 733–740 + process note, verified re-read (776 lines).

## 5. Weather/War/Logistics Futures Event Desk

Futures snapshot Yahoo v8 ~13:27 PT Dec 14 (delayed; % vs Dec 11 close): WTI Jan27 $77.59 +0.5%, Brent Feb27 $84.84 +0.1%, Natgas Jan27 $3.905 −1.7%, Gold $3,685 −1.6%, Copper $5.306 −1.5%, ES 7,068.50/NQ 26,329 ~flat, ZN/ZB ~flat, DXY 105.92 +0.8%, VIX 24.52 +1.27pts, Soy Jan27 1,252.25¢ −0.9%, Corn Mar27 445.75¢/Wheat 557¢ (⚠ continuous roll basis break, not rally).

FACT curve: WTI backwardation flatter Jan/Feb +$0.66, Jan/Dec27 +$7.86; Brent Feb/Mar +$1.50; natgas Jan/Mar +$1.45 winter cliff. INFERENCE: oil prices near-term tightness not scarcity; natgas weather optionality.

Catalysts Dec 11–14:
- FACT UKMTO tanker projectile strikes Dec 11 (Captain Leon, Khasab) + Dec 14 (Limah, Oman), fire, no casualties. UNVERIFIED IRGC mine claims (CENTCOM denies, lanes clear) + Houthi Jeddah/pipeline claim (no Saudi confirmation). Claims ≠ supply losses.
- FACT Fri Dec 11 crude −~6% four-month lows after Dec 9 hawkish hike; Mon rebound faded (WSJ settle WTI $77.52 Brent $84.78).
- FACT IEA Dec 11 cut 2027 surplus to 2.5 mb/d; OPEC Dec 14 cut 2026 demand growth +0.12 mb/d, 2027 +2.55. ~2.8 mb/d OPEC vs IEA/EIA dispute central.
- FACT CR passed Dec 11, signed Dec 12, funding through Mar 19, 2027 (secondary; primary bill-text UNVERIFIED). No shutdown/blackout.
- FACT EIA petroleum Dec 9: crude +2.4mb to 424.6mb, gasoline +4.4, distillates +5.9 builds. Next Wed Dec 16 10:30 ET. Natgas storage Dec 10: 23 Bcf draw, 3,811 Bcf +4.6% vs 5yr avg; next Thu Dec 17.
- FACT Jan natgas +10.8% prior week on cold/LNG/short-cover, Mon −1.7% models warmed; GFS/ECMWF HDD gap ~31.
- FACT Dec WASDE Dec 10: corn stocks +100mbu to 1,858, soy 300 unchanged, wheat 748. Next Jan 12, 2027.

Verdict thesis: curves price surplus + tight money, not disruption; headline premium to fade absent physical evidence (SPECULATION until confirmed). What would change: confirmed pipeline damage/mined tanker in lanes; EIA draws >> estimates; verified Dec 17–20 cold; Brent Feb/Mar >$2.

Sources: Yahoo v8 futures Dec 14 13:27 PT; WSJ Dec 14; IEA https://www.iea.org/reports/oil-market-report-december-2026 ; OPEC via Argus Dec 14; EIA https://www.eia.gov/petroleum/reports.php ; USDA WASDE https://www.usda.gov/about-usda/general-information/staff-offices/office-chief-economist/commodity-markets/wasde-report ; USA Today CR Dec 11–12; Reuters/UKMTO via Dec 14 summaries.


## 6. Box/Parity Observer

FACT: S&P DJI Dec 21 quarterly rebalance adds LNG/ROIV, removes ARE/MOS — composition not methodology, no watchlist name. UNVERIFIED (secondary): Growth/Value framework revision same date. FACT: Shin arXiv Sep 18, 2026 — 2–3bp unannualized jump in option funding basis crossing Dec 31; year-end box rate embeds funding wedge https://arxiv.org/pdf/2609.20224v1

Parity check SPY Dec 31 expiry, Yahoo cookie+crumb pulled Dec 14 21:28 UTC: close 697.33, after-hours 699.35, ^IRX 4.263%, T=0.0466y, ex-div Dec 18 amount unannounced (last $1.8888).
- ATM K=697 C−P mid 1.61 band [1.41,1.81], implied F 698.61 band [698.41,698.81]; cross-check S_AH+carry−div ≈698.59 inside band. Vs stale close fake ~$1.9 violation = stale-spot artifact; math wins, input wrong.
- Cross-strike F K=695/697/699 = 698.7/698.6/698.7 consistent.
- Box 695/699 mid 4.02 vs PV width 3.99, executable [3.58,4.45] — deviation inside bid-ask noise, consistent with year-end wedge.

Verdict INFERENCE: no parity violation; nothing alpha. What would change: simultaneous regular-hours pull with F outside executable band > dividend uncertainty ±10¢, or box band excluding PV(width).

## 7. Bonds & Rates Desk

Question: after Dec 9 hike, another 25bp Jan 26–27, 2027? INFERENCE yes base case firmer; tally 4 HIKE / 1 CUT / 5 NEUTRAL unchanged (no new core print, latest FRED Dec 11), Jan pricing firmed ~6pp Kalshi, futures 80–86%. Dec 9 call closed: it happened.

FOMC FACT primary: Dec 9, 2026 12–0 +25bp to 4.00–4.25% https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm ; SEP median 4.6% end-2027 (Sep 4.1%), 17/18 ≥+50bp more 2027, 4.1% end-2028, 3.4% longer run, core PCE 3.3% 2026/2.7% 2027 https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20261209.htm

Rates module FACT run this session: `rates_desk.rates_environment()` mode REAL_FRED_RATES as_of 2026-12-14 latest obs Dec 11, keyed-FRED cross-check identical.

| Series | Dec 11 | Prior | Read |
|---|---|---|---|
| EFFR/DFF | 4.14% | 3.89% Dec 9 | +25bp pass-through clean |
| SOFR/OBFR | 4.13%/4.13% | SOFR 4.15% Dec 10 | SOFR−EFFR −1bp, no stress |
| 13W DTB3 (labeled 13W) | 4.26% | 4.25% Dec 10 | Front above EFFR pricing Jan |
| 2Y DGS2 | 4.74% | 4.83% Dec 8 | −12bp since Dec 3 |
| 10Y DGS10 | 4.88% | 5.01% Dec 8 | −20bp since Dec 3 |
| 2s10s | +14bp UPWARD | +18bp Dec 8 | Flattening, long end leading down |

INFERENCE bull-flattening; Gordon multiple 53.19x at 4.88% (g=3% assumed FACT arithmetic) vs 48.08x at 5.08% Dec 3 — re-anchor discount 4.88%; cash hurdle ~4.14%. Earnings-yield spread UNVERIFIED.

| # | Indicator (trigger) | Read FACT source+as-of | Verdict | Broker POV |
|---|---|---|---|---|
| 1 | Core PCE HIKE y/y>2.5% or m/m>+0.25% | Oct y/y +3.26% m/m +0.29% PCEPILFE FRED | HIKE | Decision variable; higher regime anchor |
| 2 | Breakevens HIKE >2.75% | T5/T10 2.09%/2.09% Dec 11 FRED | NEUTRAL | Anchored, 66bp to tripwire |
| 3 | Michigan HIKE >3.5% | 3.5% Dec prelim Dec 4 U-M primary; Nov final 3.7%; FRED MICH Oct 4.7% lag cross-check only | NEUTRAL | At tripwire; Dec 18 final ≥3.6% restores HIKE |
| 4 | Payrolls CUT <+50k | 3mo +47k (Nov −6k Oct +144k Sep +3k) PAYEMS | CUT | Lone CUT, entire hold case, caps 25bp steps |
| 5 | Claims CUT >300k | 4wk 191,750 w/e Dec 5 ICSA | NEUTRAL | No layoff wave, 108k below tripwire |
| 6 | JOLTS HIKE 3mo>0 | 7,739k Oct +404k Jul→Oct | HIKE | Demand not rolled |
| 7 | Real GDP HIKE >2.5% | Q3 +4.3% ann GDPC1 | HIKE | Absorbs tighter policy |
| 8 | Housing CUT −5%/3mo | 1,309k Oct −4.4% Jul→Oct HOUST | NEUTRAL | Soft, 0.6pp inside tripwire |
| 9 | HY OAS CUT >5% | 3.80% Dec 11, +25bp since Dec 4 | NEUTRAL | Direction watch; 20bp from 4% |
| 10 | FOMC vote/guidance | 12–0 hike, SEP above | HIKE | Weight above single print |

Context: Nov CPI headline −0.08% m/m core +0.24% m/m +2.93% y/y recomputed — soft headline, core ~3% ann, does not break PCE HIKE.

Pricing FACT: Kalshi direct KXFEDDECISION-27JAN 25bp $0.80/$0.81 last $0.81, hold $0.20/$0.21, >25bp $0.01/$0.02, mid hike ~82% (+~6pp vs Dec 13); March 25bp $0.57/$0.58. FedWatch/futures secondhand 80.4–86% Jan; 99% read rejected outlier. Disagreements: Kalshi vs futures 3.5–5.5pp; payrolls CUT vs PCE/JOLTS/claims/FOMC HIKE; hawkish dots vs 10Y rally/HY widening.

Verdict thesis INFERENCE: Jan +25bp to 4.25–4.50%, ~80–85%; anchor 10Y 4.88% cash 4.14%. Evidence/disconfirming/what-changes: Michigan Dec 18, Nov PCE m/m ≤+0.15%, claims >300k, HY >4%→5%, Dec payrolls/CPI. Any two CUT prints → hold base; Michigan ≥3.6% + PCE m/m ≥+0.25% → Jan near-locked, argument shifts March.

Sources: rates module REAL_FRED_RATES; keyed FRED fred_observations.py --limit=14 (needs PYTHONPATH=/opt/muse/skills/custom-connector-setup/bin); federalreserve.gov URLs above; U-M sca.isr.umich.edu; Kalshi https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker=KXFEDDECISION ; FedWatch secondhand labeled. Note: desk7-core-indicators.md not edited (last in-file Dec 6, precedent daily packages carry reads); proposed refresh noted in synthesis file record.

---

*All seven desks reported; none FAILED. Paper-only research input; no trade authorization; no Risk of Ruin estimate.*
