# Hedge-Desk Daily Research — 2026-12-10 (Thu 13:30 PST)

Research/input only, paper-only. Watchlist: SPY, QQQ, AAPL, MSFT, NVDA, TSLA. Value lens: mispricings / margin of safety. Every material claim labeled FACT/INFERENCE/SPECULATION/UNVERIFIED.

## Synthesis — decision-relevant items
1. **FACT/INFERENCE (Desk 7):** Nov core CPI +0.2% m/m, +2.9% y/y (headline -0.1%/+3.7%); claims 4-wk 191,750. Tally unchanged **4 HIKE / 1 CUT / 5 NEUTRAL**. 10Y 4.92% Dec 9 (-9bp), 2s10s +14bp flattening, SOFR-EFFR +2bp. January 25bp: Kalshi $0.68, FedWatch ~76-80% secondhand — soft CPI did not reprice the PCE/dots anchor. Discount rate stays ~4.9%; margin of safety stays wide.
2. **FACT/INFERENCE (Desk 3):** Selloff day (SPY $703.72, -2.9% vs Dec 9 spot $724.75): front straddle vol up 2-6 pts SPY/QQQ/MSFT/AAPL, NVDA deflated 98.5%→73.5% (Dec 11). Clean-window AAPL ~29-30% vs 17.8% realized, MSFT ~40-43% vs 30.4% screen rich, but realized window ends Dec 8 and excludes today's move — magnitude soft. SPY/QQQ/NVDA/TSLA WINDOW-CONTINGENT, no clean verdict. IV rank UNVERIFIED all.
3. **FACT (Desks 1-2):** No watchlist earnings Dec 10-24 (next estimates Jan 27-Feb 24, 2027); no single-name ex-div next 4 weeks, nothing declared since Dec 9. SPY ex Dec 18 / QQQ ex Dec 21 amounts still UNVERIFIED undeclared; MSFT $0.98 payable today.
4. **FACT/INFERENCE (Desk 5):** WASDE corn bearish surprise (1.858B bu vs 1.785B survey, corn Mar27 -2.14%); soy/wheat in line. EIA gas -23 Bcf (bearish miss, +169 Bcf vs 5-yr) yet NG Jan27 +10.58% to $4.034 — weather/LNG/short-covering premium over surplus, fragile. Oil front flat (Brent Feb27 $89.73 +0.03%) despite Hormuz headlines; backwardation persists. Senate CR vote pending, funding expires Dec 11.
5. **FACT (Desk 4):** Two TEST: #594 Gupta hindsight-supervision falsification protocol (75), #595 multiplicity-amnesia hypothesis ledger (72). Ledger #594-#600 appended, no INTEGRATE. Desk 6: nothing material.
Contradictions resolved: soft core CPI vs unchanged tally/January pricing — PCE, not CPI, is the decision variable and dots anchor pricing. Rich clean-window IV vs selloff — stale realized denominator flatters gap. Bearish gas storage vs +10.6% NG — positioning/forecast premium, not inventories, mirroring oil prompt premium over surplus strip. Payrolls CUT vs claims/JOLTS — labor flow split unchanged.

## 1. Earnings Event Desk
Question: any watchlist earnings 2026-12-10-24? **No. FACT** — Nasdaq earnings-calendar API checked 2026-12-10 ~13:26 PST, every date Dec 10-24 (151 rows; Dec 24 zero), zero watchlist rows. Yahoo calendarEvents (cookie+crumb, 21:27Z) next estimates, estimate-flagged, timing UNVERIFIED: MSFT 2027-01-27, TSLA 2027-01-27, AAPL 2027-01-28, NVDA 2027-02-24. SPY/QQQ ETFs (FACT); INFERENCE no issuer print. Implied/historical earnings move N/A (INFERENCE: December straddle prices non-earnings variance).
Verdict: thesis no earnings binary, no premium-into-earnings flag; evidence two-source absence; what changes it: company-confirmed December date / Nasdaq row on re-pull.
Sources: https://api.nasdaq.com/api/calendar/earnings?date=2026-12-10 (through 12-24); https://query1.finance.yahoo.com/v10/finance/quoteSummary/{AAPL,MSFT,NVDA,TSLA,SPY,QQQ}?modules=calendarEvents

## 2. Dividend Opportunity Desk
Window Dec 10-Jan 7. Nothing declared since Dec 9 (FACT). Base closes Dec 10 (Yahoo v8 ~13:26 PST, FACT): SPY $703.72, QQQ $632.60, AAPL $341.43, MSFT $441.60, NVDA $125.57, TSLA $347.87.
| Ticker | Ex-date | Amount/status | Payable | TTM yield |
|---|---|---|---|---|
| SPY | Fri Dec 18, 2026 | UNVERIFIED undeclared | Jan 29, 2027 | 1.08% |
| QQQ | Mon Dec 21, 2026 | UNVERIFIED undeclared | UNVERIFIED (conflicting secondaries; $0.7941 = Dec 2025 amount) | 0.49% |
| SPY | Thu Dec 31, 2026 | UNVERIFIED potential excise only | Jan 29 if declared | — |
FACT: no single-name ex-date in window (Nasdaq+Yahoo). Payments: MSFT $0.98 payable today Dec 10, NVDA $0.25 Dec 23. Next declared MSFT $0.98 ex Feb 18, 2027 payable Mar 11, 2027; AAPL ~Feb / NVDA ~Mar 2027 undeclared (INFERENCE); TSLA none (FACT). No increase/cut/special Dec 9-10 (FACT within sources). Standing: MSFT $0.91→$0.98 +7.7%, **24 consecutive annual increases** per dividend-count-standard.md; AAPL $0.26→$0.27, 14 years; NVDA $0.01→$0.25. Forward yields AAPL 0.32 / MSFT 0.89 / NVDA 0.80 / TSLA 0%. INFERENCE: SPY Dec 18 ex = monthly expiry, assignment risk Dec 17; yields supply no margin of safety alone.
Verdict: timing/assignment only; changes on declared amounts off run-rate, excise confirmation, QQQ resolution from Invesco primary, any cut/special.
Sources: Yahoo v8 dividend events; Nasdaq api.nasdaq.com/api/quote/{symbol}/dividends; https://www.ssga.com/library-content/products/fund-data/etfs/us/distribution/SPDR_Dividend_Distribution_Schedule.pdf ; https://news.microsoft.com/source/2026/12/02/microsoft-announces-quarterly-dividend-30/

## 3. Overnight Premium Desk (IV)
Freshness FACT: nightly/2026-12-09-iv-inputs.json as_of 2026-12-09T14:54:28-07:00, 23.6h at run start, inside 26h guard PASS. atm_iv null all (dead Dec 9 expiry, failed closed). Realized window 2026-11-10-12-08. Live supplement FACT: Yahoo v7 chains 2026-12-10T21:27Z post-close closing marks, cookie+crumb; SPY/QQQ Dec 10 expiry dead/excluded; straddle-implied vol basis, parity checked, parity outranks model; Yahoo published IV 3-11 pts below straddle at 1 day (clock bias, not used). No earnings in window (FACT). IV rank UNVERIFIED all.
| Symbol (spot) | Realized 20d | Max 1d var share | Window | Straddle vol Dec 11/14/16-18 | Dec 11 exp. move |
|---|---|---|---|---|---|
| SPY (703.72) | 27.1% | 39.9% | WINDOW-CONTINGENT | 25.9 / 27.0 / 25.6% Dec 16 | 1.30% |
| QQQ (632.60) | 42.0% | 36.0% | WINDOW-CONTINGENT | 36.8 / 38.8 / 36.1% Dec 16 | 1.85% |
| AAPL (341.43) | 17.8% | 17.9% | clean | — / 29.6 / 28.9% Dec 16 | UNVERIFIED |
| MSFT (441.60) | 30.4% | 21.2% | clean | 40.5 / 42.5 / 40.4% Dec 18 | 2.04% |
| NVDA (125.57) | 128.7% | 61.4% | WINDOW-CONTINGENT | 73.5 / 80.1 / 73.9% Dec 18 | 3.70% |
| TSLA (347.87) | 73.5% | 30.9% | WINDOW-CONTINGENT | 52.0 / 54.9 / 53.2% Dec 18 | 2.62% |
FACT data quality: parity within ~2% of straddle except AAPL. Discarded UNVERIFIED: TSLA Dec 16 call (parity residual +54.38, bad mark, 2nd day); AAPL Dec 11/18 inverted quotes; AAPL Dec 14 parity 4.8% extra uncertainty; wide post-close spreads, mids indicative.
Reads INFERENCE: term structure flat Dec 11-18, no event kink. Clean names rich (AAPL +11-12 pts, MSFT +10-12) but denominator excludes today's selloff. NVDA premium deflating; TSLA flat. Levels only for WINDOW-CONTINGENT names.
Verdict: thesis premium repriced up with selloff except NVDA; rich only where clean, magnitude soft; what changes it: tight intraday Dec 11 confirmation, jump days aging out, Dec 11 move outside expected moves.
Sources: query1.finance.yahoo.com/v7/finance/options/{symbol} 2026-12-10T21:27Z; nightly iv-inputs file above.

## 4. Open Quant/AI Model Lab
Method FACT: arXiv Dec 8-9 + SSRN/journal sweep, deduped vs ledger (MDPI Bates = #469, not re-appended), scored via hedge_desk.research_intelligence.assess_source (run), appended #594-#600, tail readback contiguous. GitHub leg skipped per run ban — code links NOT verified. Abstract-only = UNVERIFIED.
- #594 Gupta hindsight supervision futures arXiv:2612.14486v1, 75 **TEST**: persistence beats hindsight/direct arms all cells; falsification protocol (matched controls+persistence+MCS) transfers, signal does not.
- #595 Eldridge et al. multiplicity amnesia arXiv:2612.15333v1, 72 **TEST**: hypothesis-counting ledger cut spurious subgroups 18/28→0/28 null sessions; count every hypothesis desk agents evaluate.
- #599 Rome PEAD replication 55 WATCH: 60d decile spread +0.23pp, interval includes zero — INFERENCE PEAD not assumed harvestable in large names.
- #597 look-ahead/PIT survey 51, #596 earnings-call semantic dispersion 48, #598 performance-as-path 48, #600 earnings-call LLM 46 — all WATCH.
FACT: no INTEGRATE/ARCHIVE; no new dividend/microstructure candidate.
Verdict: edge is killing false signals, not finding new ones; changes on full-paper/code verification in sandbox.

## 5. Weather/War/Logistics Futures Event Desk
WASDE FACT (Dec 10 12:00 ET; USDA primary date confirmed, figures corroborated secondaries citing WASDE-678, PDF not directly retrieved): corn ending 1.858B bu vs 1.785B survey (+73M, exports -100M), soy 300M vs 298M, wheat 748M vs 747M; production unchanged. EIA gas FACT: -23 Bcf to 3,811 Bcf w/e Dec 4 vs ~-27..-30 expected, +169 Bcf (+4.6%) vs 5-yr avg.
Futures FACT (Yahoo v8 named contracts, same-contract recomputed Dec 9→10): WTI Jan27 $81.44 -0.70%, Dec27 $72.11 +0.28%; Brent Feb27 $89.73 +0.03%, Dec27 $77.57 +0.57%; NG Jan27 $4.034 +10.58%, Feb27 $3.435 +7.71% (Jan-Feb spread $0.599); corn Mar27 445.75c -2.14%, soy Jan27 1,271.75c +0.18%, wheat Mar27 566.25c +0.13%. Basis note: yesterday's intraday levels differ from prior closes used here — do not splice.
Hormuz FACT/UNVERIFIED: CENTCOM >2B bbl exports/mine-clear claim UNVERIFIED; IRGC two tankers burned Dec 9 UNVERIFIED; >=6 daughter tankers reluctant near Fujairah/Sohar (Bloomberg/gCaptain); AIS counts conflict (37-38 vs 61 Dec 9). Weather FACT: warmer thru ~Dec 25, colder revisions Dec 13-22; LNG feedgas ~20.5 Bcf/d Dec 9; funds net short 251,457 (Dec 1). Funding FACT: expires Dec 11; House CR to Mar 19, 2027 passed Dec 9; Senate cloture on House measure filed, Friday vote implied, passage may slip weekend; no lapse yet.
INFERENCE: oil prices contained disruption over surplus strip (backwardation WTI +$9.33, Brent +$12.16 front-Dec27); gas premium is forecast/positioning vs surplus — fragile; corn-specific loosening only.
Verdict: contained but brittle; what changes it: verified transit halt/STS shutdown, cold verifying with larger draws Dec 17/24 or warm unwind, Senate CR failure by Dec 11, corn export recovery.
Sources: Yahoo v8 CLF27/CLZ27/BZG27/BZZ27/NGF27/NGG27/ZCH27/ZSF27/ZWH27; https://www.usda.gov/farming-and-ranching/plants-and-crops/commodity-markets/wasde-report ; https://www.eia.gov/reports/upcoming.php ; https://gcaptain.com/more-oil-tankers-appear-reluctant-to-pick-up-cargoes-near-hormuz/

## 6. Box/Parity Observer
FACT: nothing material new since Dec 9 — no new S&P DJI/Cboe/FTSE Russell methodology document, no published executable parity-violation analysis. Standing: S&P style change eff Dec 21, Cboe SPXO AM-settled Dec 16, Russell reconstitution after Dec 11 close; FTSE Russell style consultation closes Dec 11 (deadline, not new methodology). INFERENCE: no parity signal; parity math outranks models.
Verdict: nothing material; changes on primary methodology notice dated Dec 10+ or documented parity breach net of spreads/financing/borrow.
Sources: https://www.lseg.com/en/media-centre/press-releases/ftse-russell/2026/ftse-russell-begins-december-2026-semi-annual-russell-us-indexes-reconstitution ; https://www.cboe.com/notices/content/?id=62780

## 7. Bonds & Rates Desk
Releases FACT: Nov CPI (BLS USDL-26-1764 Dec 10): headline -0.1% m/m +3.7% y/y, core +0.2% m/m (breaks three +0.3%) +2.9% y/y, energy -4.6%. Claims w/e Dec 5: 193k, 4-wk avg 191,750 (DOL/FRED). INFERENCE: mildly dovish pace, not direction; PCE is decision variable.
Rates module FACT (REAL_FRED_RATES as_of 2026-12-10, latest obs Dec 9): DFF/EFFR 3.89% (pre-hike print; target 4.00-4.25%), SOFR 3.91%, OBFR 3.88%, SOFR-EFFR **+2bp** orderly (INFERENCE). DTB3 13W 4.26% flat (front anchor, not 2Y), DGS2 4.78% (-5bp), DGS5 4.78% (-7bp), DGS10 **4.92%** (-9bp). 2s10s **+14bp** UPWARD_SLOPING flattening. Dec 10 yields UNVERIFIED (FRED ends Dec 9).
Tally unchanged **4 HIKE / 1 CUT / 5 NEUTRAL**.
| Indicator | Read | Score | Broker POV |
|---|---|---|---|
| Core PCE | Oct +3.26% y/y, +0.29% m/m | HIKE | Both tripwires; soft CPI does not re-anchor |
| Breakevens T5/T10 | 2.14/2.11% Dec 9 | NEUTRAL | Anchored; 25bp steps |
| Michigan | Dec prelim 3.5%, Nov final 3.7% | NEUTRAL | Dec 18 final >=3.6% restores HIKE |
| Payrolls 3mo | +47k | CUT | Caps pace, lone dissent |
| Claims 4wk | 191,750 | NEUTRAL | Contradicts payrolls; >300k flips |
| JOLTS | Oct 7,739k +404k/3mo | HIKE | Demand not rolling over |
| Real GDP | Q3 +4.3% ann. | HIKE | Above trend backdrop |
| Housing starts | Oct 1,309k -4.4%/3mo | NEUTRAL | Soft, CUT not firing |
| HY OAS | 3.65% Dec 9 | NEUTRAL | No stress; watch >5.00% |
| FOMC/guidance | +25bp 12-0, dots 4.6% end-2027 | HIKE | Margin of safety stays wide |
Market vs indicators FACT: Jan 2027 Kalshi H25 $0.68 (67/68), H0 $0.30, cut ~1%; FedWatch secondhand ~76-80% (timestamps conflict). Disagreement: futures 8-12pp hotter; both base-case January hike, neither prices cut >2%. INFERENCE markets price dots/PCE, not payrolls/CPI flow. Graham arithmetic: 10Y 5.01→4.92% lifts Gordon multiple at g=3% 49.75x→52.08x (+4.7%), earnings power unchanged.
Verdict INFERENCE: tightening continues 25bp pace, January hike base case, anchor ~4.9%. Disconfirming checked: payrolls CUT, Michigan tripwire, core CPI cooling, housing soft — none flipped market/Committee. What changes it: claims >300k; core PCE m/m <=+0.25% toward 2.5% y/y; Michigan >=3.6% hawkish; Dec CPI Jan 13 core >=+0.3%.
Sources: rates_desk.rates_environment() FRED; https://www.bls.gov/news.release/pdf/cpi.pdf ; Kalshi api.elections.kalshi.com KXFEDDECISION-27JAN; FedWatch secondhand Dec 10.
