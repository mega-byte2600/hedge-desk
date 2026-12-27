# Hedge-Desk Daily Research — 2026-12-27 (Sun, 13:30 PST)

Paper-only research input. No trade authorization, no Risk of Ruin estimate. Watchlist: SPY, QQQ, AAPL, MSFT, NVDA, TSLA. Last cash close Thu Dec 24; Fri Dec 25 holiday, weekend closed. All seven desks reported; none failed.

## Synthesis — decision-relevant items
1. **FACT/INFERENCE — Rates anchor high, market firmer than tally:** Desk 7 tally 4 HIKE / 2 CUT / 4 NEUTRAL unchanged; 10Y 5.02% (Dec 22), 2s10s +17bp, SOFR−EFFR +5bp. Kalshi Jan exactly-25bp normalized 86.5% (lasts, leg sum 1.04) / 88.2% (mids, sum 1.015), any-hike 88.5%/89.7% — firmer than Dec 26 on no new data = weekend drift, not information. FedWatch ~85–86.1% secondhand. Payrolls/housing cap size at 25, not hold.
2. **FACT/INFERENCE — No verified rich premium; one in-window binary:** Jan 15 ATM IV below RV20 all six; SPY/QQQ/NVDA/TSLA WINDOW-CONTINGENT, AAPL/MSFT clean but not rich; IV rank UNVERIFIED. No earnings Dec 27–Jan 10; TSLA Q4 deliveries ~Jan 2–4 (unconfirmed) is sole in-window catalyst. Jan 29 tenor contains estimated AAPL/MSFT/TSLA earnings — premium there is binary compensation, avoid.
3. **FACT/INFERENCE — Oil = Hormuz transit premium, not US scarcity:** Brent Dec 24 $90.80, Brent–WTI $9.87, Feb–Mar backwardation $2.58; reported Dec 26 tanker strike NE of Al Jubail, Hormuz transits far below norm. Against: EIA commercial crude built to 5-yr average, gas storage +6.6% vs 5-yr avg. No Sunday reopen print at 13:30 PST (reopen 15:00 PT) — Monday price discovery pending.
4. **FACT — Quiet calendar:** No watchlist earnings to Jan 10, no declared ex-dividend Dec 27–Jan 24. MSFT 24 consecutive annual increases; next ex Feb 18, 2027 ($0.98 flat). QQQ Jan 11 is pay date only.
5. **FACT/INFERENCE — Quant/parity discipline:** 3 new ledger candidates #699–701; only #701 OperyaAI/Equity TEST (73) gated on license/provenance — potential IV-history fixture, not yet usable. S&P style methodology change effective Dec 21 breaks growth/value like-for-like history; no new parity-violation finding.

Contradictions resolved: calm equity IV (Dec 24 marks, no earnings binary) vs oil war premium (prompt physical transit) — different channels/tenors, neither overrides. Claims 184.5k NEUTRAL vs payrolls +47k CUT: hiring stalled, layoffs absent. Kalshi firming vs unchanged data: drift, labeled.

## 1. Earnings Event desk
**FACT: no watchlist earnings Dec 27, 2026–Jan 10, 2027.** SPY/QQQ ETFs, no issuer earnings. Yahoo calendarEvents cookie+crumb pull this session; all dates `isEarningsDateEstimate:true`, exact dates UNVERIFIED, AMC INFERENCE from 21:00 UTC stamp. Nasdaq earnings API timed out — no cross-check.

| Symbol | Next earnings est. | Consensus EPS/Rev | Hist avg \|move\| last 4q | Straddle to 1st post-earnings expiry* |
|---|---|---|---|---|
| MSFT | Wed Jan 27, 2027 AMC | $4.85 / $96.67B | 7.40% (tail-inflated: −9.99%, +15.51%) | 9.16% to Jan 29 |
| TSLA | Wed Jan 27, 2027 AMC | $0.50 / $29.13B | 6.15% (−14.52% tail) | 10.58% to Jan 29 |
| AAPL | Thu Jan 28, 2027 AMC | $2.92 / $156.58B | 3.24% | 5.69% to Jan 29 |
| NVDA | Wed Feb 24, 2027 AMC | $2.87 / $130.45B | 4.72% | 18.90% to Mar 19 |

*FACT basis warning: straddle = total implied move to expiry (~33d Jan names, ~82d NVDA), NOT earnings-day move; earnings-specific implied move UNVERIFIED (no variance decomposition). Historical recomputed Yahoo v8 closes, first trading day after report vs report-date close.
Secondary calendars disagree 1–7 days; EDGAR check Dec 24: no announced Jan/Feb dates in 8-K 2.02. **FACT/INFERENCE in-window:** TSLA Q4 deliveries expected ~Jan 2–4, unconfirmed, Visible Alpha consensus ~477K cited (admiralmarkets.com, Dec 23) — sole binary.
**Verdict:** no earnings risk through Jan 10. What would change: confirmed date pulled in, guidance 8-K, Tesla deliveries confirmation.

## 2. Dividend Opportunity desk
Window Dec 27–Jan 24, 2027. **FACT: no declared ex-date in window; no new increases/cuts/specials.**

| Symbol | Most recent ex / amt | Next declared | Flag |
|---|---|---|---|
| SPY | Dec 18 / $2.337 | none; ~Mar INFERENCE | variable distribution |
| QQQ | Dec 21 / $1.1812 | none; pay Jan 11 in-window | variable |
| AAPL | Nov 12 / $0.27 | undeclared; Feb est. UNVERIFIED (Feb 2 vs 8 conflict) | Apr 30 raise $0.26→$0.27 |
| MSFT | Nov 19 / $0.98 | Feb 18, 2027 / $0.98, pay Mar 11 | Dec 2 flat; Sep raise to $0.98 |
| NVDA | Dec 2 / $0.25 | undeclared; Mar est. UNVERIFIED | flat |
| TSLA | never paid | none | 10-K: none anticipated |

**FACT:** MSFT 24 consecutive annual increases incl. Sep 2026 per dividend-count-standard.md; flat Dec declaration does not increment. AAPL streak UNVERIFIED under standard (screener counts conflict, issuer verification not completed); 2026 increase verified. Nasdaq dividends API timed out twice — conclusion rests Yahoo v8 div events + issuer (Microsoft Dec 2 release https://news.microsoft.com/source/2026/12/02/microsoft-announces-quarterly-dividend-30/). **INFERENCE:** no ex-div price-drop/early-exercise catalyst through Jan 24. What would change: new declaration ex ≤Jan 24 or special.

## 3. Overnight Premium desk (IV)
**Freshness FACT:** latest `nightly/2026-12-26-iv-inputs.json` as_of 2026-12-26T14:54:33-07:00, 23.6h at run — passes 26h guard, not STALE/MISSING. All quotes Dec 24 close vintage; Sunday live Yahoo pull returned same quotes re-solved, not new data. File next_earnings null (Nasdaq timeout), supplemented Yahoo calendarEvents estimates.

Jan 15, 2027 anchor (19 DTE), Yahoo v7 cookie+crumb Dec 27 pull / Dec 24 quotes:
| Sym | Spot | Jan15 ATM IV | Jan29 IV | RV20 | Max-day share | Contingent |
|---|---|---|---|---|---|---|
| SPY |740.23|12.2%|n/p|21.1%|33.1%|**YES**|
| QQQ |680.84|17.7%|n/p|28.7%|31.7%|**YES**|
| AAPL|345.67|20.6%|24.1%|21.3%|29.5%|No (borderline)|
| MSFT|466.63|30.0%|38.8%|39.2%|14.9%|No|
| NVDA|141.83|48.7%|48.7%|71.2%|33.9%|**YES**|
| TSLA|393.52|37.1%|44.4%|55.1%|55.1%|**YES**|

**FACT:** front Dec 28 IV unusable — file vs weekend re-solve differ 1.5–5.0pts on identical quotes, crossed quotes; no verdict off front tenor. Straddle cross-check Jan 15 agrees vendor IV within ~0.8pt. Expected move to Jan 15 (straddle/spot): SPY ±2.3%, QQQ ±3.3%, AAPL ±3.8%, MSFT ±5.4%, NVDA ±9.0%, TSLA ±6.8%.
**INFERENCE verdict:** IV<RV20 all six, premium not demonstrably rich; WINDOW-CONTINGENT SPY/QQQ/NVDA/TSLA (jump-inflated RV, gap may sign-flip); AAPL/MSFT clean, at/below RV. IV rank UNVERIFIED all six. Jan29 step-up AAPL/MSFT/TSLA = earnings hump (est. Jan 27/27/28), NVDA flat — binary compensation, avoid. What would change: Dec 28 fresh marks, jump days aging out, sourced IV history, confirmed earnings dates.

## 4. Open Quant/AI Model Lab
Sunday sweep; Dec 22–24 arXiv items already ledgered, not re-appended. Scored via `hedge_desk.research_intelligence.assess_source` this session; 3 new appended ledger #699–701 in `quant-lab-ledger.md` (verified on disk). No INTEGRATE.

| # | Candidate | Score | Disposition |
|---|---|---|---|
| 699 | Fallahgoul, high-dim forecast encompassing vs HAR, arXiv:2612.38230 (Dec 23) https://arxiv.org/abs/2612.38230 | 59 | WATCH |
| 700 | Huang, 38 quant metrics on trial, SSRN 7808961 https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7808961 | 60 | WATCH |
| 701 | OperyaAI/Equity US equity+options dataset, HF updated Dec 27 https://huggingface.co/datasets/OperyaAI/Equity | 73 | TEST |

#699 FACT (abstract): corrected encompassing test; SPY implied variance worse than HAR yet incremental (t 6–7) — source-reported UNVERIFIED, no code. INFERENCE: relevant to Premium IV-vs-RV methodology. #700 FACT: 2.22M futures strategies, 27/38 metrics noise, 0/38 confirm unseen — UNVERIFIED, futures basis transfer UNVERIFIED. #701 FACT (card): 33.68M option quotes 1,188 listings Dec 2024–Dec 2026 + 90.8M rows 2019–2026 with Greeks; license "other" UNVERIFIED, retrospective source-selection bias disclosed. Gate: read SOURCES.md/license, small watchlist subset, parity/IV sanity vs known closes; archive if terms fail.

## 5. Weather/War/Logistics Futures Event desk
**FACT:** futures closed at 13:30 PST; Sunday reopen 15:00 PT — no verified reopen print. Yahoo v8 Dec 24 bars: ES=F 7,490.25 (+0.66%), NQ=F 28,246.50 (+0.37%), CL=F $80.63, corn 446¢, soy 1,276¢, wheat 549.75¢. BZ=F/NG=F Yahoo moves UNVERIFIED (roll/basis contamination) — not quoted as crashes. Reported Dec 24 settlements Brent $90.80 / WTI $80.93, spread $9.87; Brent Feb–Mar backwardation $2.58.
**FACT (reported):** Dec 26 tanker projectile strike/deck fire 69nm NE Al Jubail (UKMTO via Dec 27 sitrep), Dec 25 strike same area; Hormuz transits 14 on Dec 23 vs ~88 norm (Windward), flows 11.9 vs 17.1 mbpd pre-war (Kpler) — commercial estimates. Iranian mine claims UNVERIFIED. TTF €64.42/MWh Dec 27 off >€70 peak.
**FACT EIA (w/e Dec 18, rel. Dec 23):** commercial crude +0.828MMbbl to 423.3 (5-yr avg), gasoline +0.877, distillates +1.7, refinery util. 98.2%, production ~14.2 mbpd; SPR −3.7 to 259.4 (do not conflate). Gas storage −101 Bcf to 3,655, +6.6% vs 5-yr avg. Sources: https://ir.eia.gov/wpsr/overview.pdf
**FACT USDA Dec 10 WASDE:** corn ending stocks +100Mbu to 1.858B (export cut), soy unchanged 300Mbu, wheat +5 to 748Mbu — mildly bearish corn/wheat, neutral soy. https://esmis.nal.usda.gov/sites/default/release-files/796182/wasde1226.pdf
**FACT funding:** stopgap through Mar 19, 2027 signed Dec 12 — no shutdown/blackout framing; EIA/USDA on schedule. Next: EIA petroleum Dec 30, gas + USDA export sales Dec 31, WASDE Jan 12.
Weather FACT: models disagree (GFS HDD 304.5 vs ECMWF ~339–347; competing below-normal El Niño view) — two-sided NG, storage cushion caps scarcity.
**Verdict INFERENCE:** persistent prompt Hormuz/logistics premium, not corroborated broad physical shock; caution energy-sensitive margins, no verified mega-cap supply impairment. What would change: verified loading/refinery/LNG loss, backwardation+spread widening with ES/NQ breaking at reopen, EIA draws erasing cushions.

## 6. Box/Parity Observer
**FACT:** S&P DJI style methodology effective before Dec 21 open — momentum removed from growth score; value now intangibles-adjusted B/P, avg trailing/forward E/P, S/P, FCF/P. Applies S&P 500/MidCap 400/SmallCap 600. Sources: fool.com Dec 24, tradersdaily.com Dec 19. **INFERENCE:** growth/value history no longer like-for-like; watchlist weight effect UNVERIFIED without constituent holdings — no flow direction inferred.
**FACT:** Nasdaq-100 reconstitution effective Dec 21 (Anthropic/GM/Hilton/KMB/Medline in; Alnylam/CoreWeave/DexCom/Microchip/ODFL out) under prior Fast Entry rules, not new methodology. https://www.nasdaq.com/press-release/nasdaq-announces-annual-reconstitution-nasdaq-100-indexr-2026-12-12
**FACT:** no new Dec parity-violation publication found; nearest Shin Aug 2026: 2–3bp unannualized SPX/RUT funding-basis rise crossing Dec 31 — balance-sheet wedge, not parity failure. https://arxiv.org/html/2609.20224 **INFERENCE:** parity remains anchor; test funding/margin/borrow/dividend/exercise wedges before calling arbitrage.

## 7. Bonds & Rates desk
Module `rates_desk.rates_environment()` run this session: REAL_FRED_RATES, fred-public-csv-http-200, as_of 2026-12-27; latest obs Dec 22–24 (holiday lag — no Dec 27 print). Consolidated `desk7-core-indicators.md` worked, not re-derived; its Dec 9 header framing is stale (hike landed; live question January).

| Series | Read | Obs |
|---|---|---|
| DFF / EFFR | 4.14% / 4.14% | Dec 22 / 23 |
| SOFR / OBFR | 4.19% / 4.13% | Dec 23 |
| DGS2 / DGS10 | 4.85% / 5.02% | Dec 22 |
| 2s10s | **+17bp UPWARD_SLOPING** | Dec 22 |
| SOFR−EFFR | **+5bp** | Dec 23 |

Direction FACT: 2s10s +22 Dec 3 → +14 Dec 9 → +17 Dec 18 → +16 Dec 21 → +17 Dec 22. INFERENCE: funding orderly, long end setting discount rate. (^FVX=5Y not used; 13W not in pull — UNVERIFIED, not substituted.)

| Indicator | Read (as-of) | Score | Broker POV |
|---|---|---|---|
| Core PCE | Nov +3.41% y/y, +0.246% m/m recomputed | HIKE | Last PCE pre-Jan 27; anchor high |
| Breakevens 5/10y | 2.16% / 2.17% Dec 24 | NEUTRAL | 10Y mostly real yield; tripwire >2.75% |
| Michigan yr-ahead | 3.5% Dec final (U-M Dec 18, carried) | NEUTRAL at tripwire | Jan prelim >3.5% restores HIKE |
| Payrolls 3-mo | +47k (Nov −6, Oct +144, Sep +3) | CUT | Caps size 25 not 50; Dec print swing |
| Claims 4-wk | 184.5k w/e Dec 19 | NEUTRAL | Layoffs absent; flip >300k |
| JOLTS | 7,739k Oct, +404k Jul→Oct | HIKE | Demand intact; stale, Nov in Jan |
| Real GDP | Q3 +4.25% ann. recomputed | HIKE | Above-trend backdrop |
| Housing starts | Nov 1,191k, −7.0% Aug→Nov | CUT | Transmission biting; pace argument |
| HY OAS | 3.55% Dec 23 (peak 3.91 Dec 15) | NEUTRAL | No credit stress; watch >5% |
| FOMC vote/guidance | Dec 9 +25bp to 4.00–4.25%, 12–0; SEP end-2027 4.6% | HIKE | Minutes Dec 30 next checkpoint |

**Tally 4 HIKE / 2 CUT / 4 NEUTRAL.** Market FACT Kalshi direct `KXFEDDECISION-27JAN` (_dollars): lasts Hike25 .90/Hold .10/>25 .02/Cut25 .01/Cut>25 .01 sum 1.04 → exactly-25 86.5%, any-hike 88.5%, hold 9.6%; mids sum 1.015 → 88.2%/89.7%/9.4%. Firmer vs Dec 26 (85.4/87.2) on no data — drift. FedWatch 85–86.1% exactly-25 secondhand Dec 23–24; one 100% read internally inconsistent UNVERIFIED unused. Disagreement: Kalshi–FedWatch 1.5–3pp same basis (small); real gap market ~86–88% vs tally 4/2/4. INFERENCE: CUTs priced as size cap (>25 tail $0.02), not hold case.
Graham FACT arithmetic: Gordon 1/(0.0502−0.03)=49.5x at g=3%; earnings-yield spread UNVERIFIED (no pull).
**Verdict INFERENCE:** Thesis 25bp hike Jan 27 base case, anchor 5.02%/+17bp, market firmer than indicator support. What would change: claims >300k, weak Dec payrolls holding 3-mo <50k, JOLTS −500k/3mo, HY >5%, breakevens >2.75%, Dec 30 minutes pause signal, SOFR−EFFR ≥+10bp — any two dovish flips → hold.
