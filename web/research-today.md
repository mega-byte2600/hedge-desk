# Hedge-Desk Daily Research — 2026-12-09 (Wed 13:30 PST)

Research/input only, paper-only. Watchlist: SPY, QQQ, AAPL, MSFT, NVDA, TSLA. Value lens: mispricings / margin of safety. Every material claim labeled FACT/INFERENCE/SPECULATION/UNVERIFIED.

## Synthesis — decision-relevant items
1. **FACT/INFERENCE (Desk 7):** FOMC hiked 25bp to 4.00–4.25%, 12–0; SEP median end-2027 dot 4.6% (Sep 4.1%), 17/18 participants ≥4.625%. Tally unchanged **4 HIKE / 1 CUT / 5 NEUTRAL**. January 25bp pricing: Kalshi $0.69, CME via Reuters 75.9% — markets price the dots, not the payrolls CUT (+47k 3-mo). 10Y 5.01% Dec 8, 2s10s +18bp (flattening), SOFR−EFFR +2bp. Discount-rate anchor stays high; required margin of safety stays wide.
2. **INFERENCE (Desk 3):** Post-FOMC front premium flat Dec 10–14 on straddle-implied basis (Yahoo published IV clock-biased, not used). Clean-window names screen rich: MSFT 38.9–40.3% vs 25.6% realized, AAPL 23.3–24.0% vs 17.3% — inference only (wide/inverted post-close quotes). SPY/QQQ/NVDA/TSLA WINDOW-CONTINGENT, no clean verdict. IV rank UNVERIFIED all.
3. **FACT (Desks 1–2):** No watchlist earnings Dec 9–23 (next estimates Jan 27–Feb 24, 2027); no single-name ex-div in next 4 weeks. SPY ex Dec 18 / QQQ ex Dec 21, amounts undeclared UNVERIFIED; SPY Dec 18 = monthly expiry, assignment risk Dec 17.
4. **FACT/INFERENCE (Desk 5):** EIA Dec 9: crude +2.361M, gasoline +4.415M, distillate +5.894M — all above consensus, second consecutive build. Brent Feb-27 $90.04 −0.78%, Dec-27 $77.32 (+0.12%, −14.13% backwardation). No new Hormuz strike Dec 9; Gulf exports >80% prewar. Contained prompt premium over surplus strip. WASDE + EIA gas Dec 10; House passed CR to Mar 19, 2027 (344–74), Senate concurrence pending.
5. **FACT (Desk 4):** One TEST: #590 Kharitonov/Algazinov news-evaluation checks (score 72) — falsification checks, not the return claim. Ledger #587–#593 appended (5 WATCH, 1 ARCHIVE, no INTEGRATE).
Contradictions resolved: Desk 3 flat post-event term structure is consistent with Desk 7's priced-and-delivered hike — event variance left with the dead Dec 9 expiry. Desk 5 surplus strip vs Hormuz headlines mirrors Desk 7 anchored breakevens (2.13/2.13%): prompt disruption priced, sustained inflation/flow-stoppage not. Payrolls CUT vs dots/Kalshi January pricing: claims (194k) sides against payrolls, as in December.

## 1. Earnings Event Desk
Question: any watchlist earnings 2026-12-09–23? **No. FACT** — Nasdaq earnings-calendar API checked 2026-12-09 13:26 PST, every date Dec 9–23, zero watchlist rows. Yahoo calendarEvents (13:27 PST, cookie+crumb) next estimates, all estimate-flagged, timing UNVERIFIED: MSFT 2027-01-27, TSLA 2027-01-27, AAPL 2027-01-28, NVDA 2027-02-24. SPY/QQQ ETFs, no fundamentals data (FACT); INFERENCE no issuer print. Last prints: TSLA 2026-10-21, MSFT 2026-10-28, AAPL 2026-11-02, NVDA 2026-11-17 (FACT). Implied/historical earnings move N/A (INFERENCE: December straddle prices non-earnings variance; quoting it as earnings-implied mislabels basis).
Verdict: thesis no earnings binary, no premium-into-earnings flag; evidence two-source absence; what changes it: company-confirmed December date / Nasdaq row on re-pull.
Sources: https://api.nasdaq.com/api/calendar/earnings?date=2026-12-09 (through 12-23); https://query1.finance.yahoo.com/v10/finance/quoteSummary/{AAPL,MSFT,NVDA,TSLA,SPY,QQQ}?modules=calendarEvents

## 2. Dividend Opportunity Desk
Window Dec 9–Jan 6. Base closes Dec 8 (Yahoo v8, FACT): SPY $724.36, QQQ $649.73, AAPL $354.05, MSFT $476.88, NVDA $129.86, TSLA $364.70.
| Ticker | Ex-date | Amount/status | Payable | TTM yield |
|---|---|---|---|---|
| SPY | Fri Dec 18, 2026 | UNVERIFIED undeclared | Jan 29, 2027 | 1.05% |
| QQQ | Mon Dec 21, 2026 | UNVERIFIED undeclared | UNVERIFIED (Jan 11 vs Dec 28 conflict; Invesco primary not retrieved) | 0.48% |
| SPY | Thu Dec 31, 2026 | UNVERIFIED potential excise only | Jan 29 if declared | — |
FACT: SPY dates on State Street schedule, no amount declared; Nasdaq QQQ record ends Sep 21, 2026, no December row — secondary $0.7941 claim matches Dec 2025 amount, UNVERIFIED not a declaration. No single-name ex-date in window (FACT). Payments in-window: MSFT $0.98 Dec 10, NVDA $0.25 Dec 23 (FACT). Next: MSFT $0.98 declared Dec 2 unchanged, ex Feb 18, 2027, payable Mar 11, 2027 (FACT); AAPL ~Feb 2027 / NVDA ~Mar 2027 undeclared (INFERENCE); TSLA none (FACT).
No new increase/cut/special Dec 8–9 (FACT within sources). Standing: MSFT $0.91→$0.98 +7.7% Sep 15, **24 consecutive annual increases** per dividend-count-standard.md (screeners showing 23 not anchor); AAPL $0.26→$0.27, 14 years; NVDA $0.01→$0.25. TTM yields: SPY 1.05 / QQQ 0.48 / AAPL 0.30 / MSFT 0.78 / NVDA 0.59 / TSLA 0 (FACT); forward AAPL 0.31 / MSFT 0.82 / NVDA 0.77. INFERENCE: SPY Dec 18 ex = monthly expiry, early-assignment risk concentrates Dec 17; yields 0.3–1.0% supply no margin of safety alone.
Verdict: timing/assignment only; changes on declared amounts off run-rate, Dec 31 excise confirmation, QQQ pay-date resolution, any cut/special.
Sources: Yahoo v8 dividend events; Nasdaq api.nasdaq.com/api/quote/{symbol}/dividends; https://www.ssga.com/library-content/products/fund-data/etfs/us/distribution/SPDR_Dividend_Distribution_Schedule.pdf ; https://news.microsoft.com/source/2026/12/02/microsoft-announces-quarterly-dividend-30/ ; https://investor.apple.com/investor-relations/dividend-history/default.aspx

## 3. Overnight Premium Desk (IV)
Freshness FACT: nightly/2026-12-08-iv-inputs.json as_of 2026-12-08T14:54:30.944479-07:00, ~23.6h at run start, inside 26h guard PASS. Realized window 2026-11-09–12-07. SPY/QQQ atm_iv null in file (dead expiry, failed closed); single-name 1-DTE Yahoo published IVs not used (Dec 6 clock-bias rule). Live supplement FACT: Yahoo chains pulled 2026-12-09T21:26Z post-close, cookie+crumb; Dec 9 expiry dead/excluded; straddle-implied vol = (straddle mid/(0.7979·S))/√(trading-days/252); parity residual (C−P)−(S−K), parity outranks model. FOMC +25bp to 4.00–4.25% 12–0 today (FACT, Fed) — expiries below post-event; realized windows pre-FOMC (basis mismatch). No earnings in expiries (FACT, next_earnings null all). IV rank UNVERIFIED all.
| Symbol | Realized 20d | Max 1d var share | Window | Front straddle vol (expiry) | Expected move |
|---|---|---|---|---|---|
| SPY (724.75) | 27.0% | 39.9% | WINDOW-CONTINGENT | 21.6% Dec 10 / 20.0% Dec 11 / 19.8% Dec 14 | 1.09% / 1.42% / 1.73% |
| QQQ (653.69) | 41.9% | 36.1% | WINDOW-CONTINGENT | 35.2% / 33.1% / 32.3% | 1.77% / 2.35% / 2.81% |
| AAPL (352.27) | 17.3% | 19.0% | clean | 23.3% Dec 11 / 24.0% Dec 14 | 1.66% / 2.09% |
| MSFT (457.89) | 25.6% | 22.4% | clean | 38.9% Dec 11 / 40.3% Dec 14 | 2.76% / 3.51% |
| NVDA (132.82) | 129.6% | 59.9% | WINDOW-CONTINGENT | 98.5% Dec 11 / 100.5% Dec 14 | 7.00% / 8.75% |
| TSLA (349.02) | 73.5% | 31.0% | WINDOW-CONTINGENT | 53.2% Dec 11 / 54.7% Dec 14 | 3.78% / 4.76% |
FACT: Yahoo published IV vs straddle vol diverge 3–15 pts at 1/3 trading days (NVDA Dec 14: 85.5% vs 100.5%) — clock bias; apparent published-IV term-structure fall is artifact, straddle basis roughly flat (INFERENCE). Parity within ~4% of straddle all rows shown. UNVERIFIED/excluded: TSLA Dec 16 (parity residual +52.81, bad mark, discarded); AAPL/NVDA Dec 11 inverted call quotes (mids used, parity reconciled, extra uncertainty); wide single-name spreads — mids indicative not executable.
Reads INFERENCE: AAPL modestly rich, cleanest read; MSFT rich (~13–15 vol pts, too large for spread noise alone, exact level soft, no event variance left to justify). SPY/QQQ/NVDA/TSLA levels only, no clean verdict — jump-inflated realized denominator.
Verdict: thesis post-FOMC premium flat, rich only where window clean; evidence table above; what changes it: tight intraday confirmation of MSFT/AAPL, jump days aging out, Dec 9–10 realized outside expected moves.
Sources: query1.finance.yahoo.com/v7/finance/options/{symbol} pulled 2026-12-09T21:26Z; nightly iv-inputs file above; https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm

## 4. Open Quant/AI Model Lab
Method FACT: arXiv Dec 5–8 + SSRN/journal sweep (options microstructure, vol, earnings drift, dividend, purged CV), deduped vs ledger (arXiv:2612.09863 = already-ledgered #582, not re-appended), scored via hedge_desk.research_intelligence.assess_source (run, not hand-scored), appended #587–#593; tail readback contiguous, run note final line. GitHub leg skipped per run ban — code links NOT verified. Abstract-only = UNVERIFIED.
- #590 Kharitonov/Algazinov news/next-day returns arXiv:2612.03979, 72 **TEST**: 86,048 obs, 43 names; shuffled-text/feature-removal checks expose split-dependence — evaluation checks transfer to desk text inputs; return claim UNVERIFIED.
- #591 GovE2E arXiv:2612.12578v1, 63 WATCH: OOS Sharpe claims UNVERIFIED, weak transfer.
- #588 Yang specification census arXiv:2612.08991v1, 54 WATCH: 29.4% QuantLib bug fixes flaggable by property list.
- #592 Zhu extra LLM calls arXiv:2612.13402v1, 51 WATCH: voting gains small, cascades fail non-inferiority — extra calls ≠ verification.
- #587 adverse selection/fill timing arXiv:2612.12087v1, 45 WATCH (paid LOB, no code); #589 Merton-Garman surrogates arXiv:2612.09638v1, 45 WATCH (calibration objective changes IV fit regions).
- #593 Bates American put arXiv:2612.10106, 36 ARCHIVE (no general convergence order).
Verdict: one TEST (#590 sandbox checks within weekly cycle), no INTEGRATE; changes on full-paper/code verification. No new dividend/purged-CV candidate beyond ledgered.

## 5. Weather/War/Logistics Futures Event Desk
Futures FACT (Yahoo v8 named contracts, pulled Dec 9 ~13:16 PST, same-contract recomputed): WTI Jan-27 $82.28 −0.01%, Brent Feb-27 $90.04 −0.78%, WTI Dec-27 $72.05 +0.08% (−12.43% vs front), Brent Dec-27 $77.32 +0.12% (−14.13%), NG Jan-27 $3.707 +2.77%, NG Feb-27 $3.223 (−13.06% vs Jan), corn Mar-27 455.5¢ +0.44%, soy Jan-27 1,271.0¢ +0.51%, wheat Mar-27 566.5¢ −2.29%. Basis warning FACT: continuous BZ=F $88.10 has spliced to Mar-27 — do not compare vs yesterday's $90.79. INFERENCE: prompt gave back part of Tuesday Hormuz gain, strip up — disruption decaying into surplus, not flow stoppage.
EIA FACT: petroleum released on schedule Dec 9 10:30 ET, w/e Dec 4: crude +2.361M to 424.6M (1% below 5-yr avg), gasoline +4.415M, distillate +5.894M, Cushing −0.53M; second consecutive build; runs 97.7%, product supplied 20.7M b/d +1.4% y/y. Consensus conflict named FACT: Reuters +1.3/+1.7/+1.9M vs other secondaries +1.5/+1.68/+1.62M — all builds beat either basis. INFERENCE supply outrunning offtake, not demand collapse; disconfirming: Cushing drew, stocks below 5-yr avg.
Hormuz FACT: no new UKMTO strike Dec 9; Qatar blamed Iran Dec 8 for Nakilat LNG carrier Umm Slal hit (UKMTO unattributed); mine claims UNVERIFIED, not merged. Houthi strikes Khamis Mushait (Tue) and Riyadh Kingdom Tower (Wed, 13 injured, Reuters); US sanctions on Iranian-oil shipping network Tue. Gulf exports >80% prewar in Nov; Qatar LNG ~2 cargoes/day (Kpler). INFERENCE escalation at incident level, flows adapting.
NG FACT: LNG feedgas ~19.8–20 Bcf/d, output ~115.46 Bcf/d, storage 3,834 Bcf +2.6% vs 5-yr; EIA gas Dec 10 10:30 ET, expectations −28 to −41 Bcf vs −96 norm. Forecast conflict FACT: CWG colder Dec 13–22 vs LSEG warm thru Dec 23. INFERENCE Jan pop = short-covering on contested cold + LNG pull vs bearish storage.
WASDE FACT: Thu Dec 10 12:00 ET (USDA primary), demand-side only; DJ survey corn 1.785B bu vs 1.758 Nov, soy 298M vs 300M, wheat 747M vs 743M. Funding FACT: expires Dec 11; House passed CR Dec 9 344–74 through Mar 19, 2027; Senate had not passed identical text at pull. Dec 10 releases inside funded window either way.
Verdict: thesis contained prompt premium over surplus strip, EIA builds support strip; what changes it: Fujairah/flow halt, prompt+strip rising together, WASDE outside ranges, gas draw ≥41 Bcf with cold convergence, no Senate concurrence by Dec 11.
Sources: Yahoo v8 CLF27/BZG27/CLZ27/BZZ27/NGF27/NGG27/ZCH27/ZSF27/ZWH27; https://www.eia.gov/reports/upcoming.php ; https://www.eia.gov/petroleum/supply/weekly/ ; https://www.usda.gov/farming-and-ranching/plants-and-crops/commodity-markets/wasde-report ; https://live.euronext.com/en/financial-news/oil-climbs-hormuz-shipping-risks ; https://www.naco.org/news/house-and-senate-release-separate-short-term-bills-fund-government-and-delay-omb-rule-through

## 6. Box/Parity Observer
FACT: fresh Dec 9 search, no new index-methodology document or published parity-violation analysis since Dec 8; S&P DJI style-index change eff Dec 21 and Cboe SPXO AM-settled Dec 16 expiry stand, no material update. FACT: Dec 9 Russell notices = constituent additions under FTSE Russell Dec 4 reconstitution eff after Dec 11 close — INFERENCE flow event, not methodology/parity signal. Verdict: nothing material; parity outranks models, apparent violations = stale-quote/settlement/dividend inputs first. What changes it: primary methodology notice or dated parity study with executable quotes.
Sources: https://www.globenewswire.com/news-release/2026/12/09/3418109/0/en/nervgen-to-join-russell-2000-3000-and-microcap-indexes.html ; https://www.cboe.com/notices/content?id=62365

## 7. Bonds & Rates Desk
FOMC FACT: pull 13:26 PST after 14:00 ET decision — **+25bp to 4.00–4.25%, 12–0**; IORB 4.15% eff Dec 10; statement activity "strong pace", "Inflation remains elevated" (Fed primary). SEP median end-2027 4.6% (Sep 4.1%), end-2026 4.1%, 17/18 ≥4.625% end-2027 (FACT).
Rates module REAL_FRED_RATES as_of 2026-12-09, latest obs Dec 8 pre-decision (FACT): DFF/EFFR 3.89%, SOFR 3.91%, OBFR 3.88%, DTB3 13W 4.26% (front anchor, not 2Y), DGS2 4.83% (Dec 7 4.79%), DGS5 4.85%, DGS10 5.01% (flat Dec 7; Dec 3 5.08%). 2s10s **+18bp** UPWARD_SLOPING, flattening (−4bp Dec 8; +22bp Dec 3/4/7). SOFR−EFFR **+2bp**, INFERENCE orderly funding. Post-decision Dec 9 yields UNVERIFIED (FRED ends Dec 8; secondhand intraday 10Y ~4.97% not carried).
Tally unchanged **4 HIKE / 1 CUT / 5 NEUTRAL**; no flip today.
| Indicator | Read | Score | Broker POV |
|---|---|---|---|
| Core PCE | Oct y/y +3.26%, m/m +0.29% | HIKE | Both tripwires; anchor discount rate high |
| Breakevens T5/T10 | 2.13/2.13% Dec 8 | NEUTRAL | Anchored; 25bp steps, no forced 50 |
| Michigan | Dec prelim 3.5% (at tripwire), Nov final 3.7% | NEUTRAL | Household leg out; Dec 18 final ≥3.6% restores HIKE |
| Payrolls 3mo | +47k (Nov −6, Oct +144, Sep +3) | CUT | Caps pace, doesn't lower anchor while PCE fires |
| Claims 4wk | 194k | NEUTRAL | Contradicts payrolls CUT; >300k flips labor |
| JOLTS | Oct 7,739k, +404k/3mo | HIKE | Demand not rolling over |
| Real GDP | Q3 +4.3% ann. | HIKE | Above trend; backdrop |
| Housing starts | Oct 1,309k, −4.4%/3mo | NEUTRAL | Soft, CUT not firing |
| HY OAS | 3.60% Dec 8 (Dec 3 3.48%) | NEUTRAL | No credit stress; watch >5.00% |
| FOMC vote/guidance | +25bp 12–0, dots 4.6% end-2027 | HIKE | Two more 2027 hikes in median; margin widens |
Market vs indicators: December Kalshi H25 finalized yes last $0.98; FedWatch secondhand 94.6% 25bp / 5.4% 50bp pre-decision — disagreement named: size tail (FedWatch 5.4% vs Kalshi ~1%). January 2027 post-decision: Kalshi H25 last $0.69 (68/69), H0 $0.31, C25 $0.02; CME via Reuters 75.9% (from 67% pre) — disagreement ~7pp hotter futures. INFERENCE tally supports continued 25bp tightening; January pricing consistent; no venue prices January cut >~2%.
Verdict INFERENCE: cycle continues into 2027 at 25bp pace; PCE dominates payrolls flow; discount anchor high (10Y 5.01%), margin wide. Disconfirming checked: payrolls CUT, Michigan at tripwire, housing soft — none flipped Committee/market. What changes it: claims 4wk >300k; PCE m/m ≤+0.25% with y/y toward 2.5%; Nov CPI Dec 10 / PCE softening January odds; Michigan ≥3.6% pushes other way.
Sources: rates_desk.rates_environment() FRED; https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm ; https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20261209.htm ; Kalshi api.elections.kalshi.com KXFEDDECISION-26DEC / -27JAN
