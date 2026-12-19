# Hedge-Desk Daily Research — 2026-12-19 (Sat, 13:30 PT)

Research and input only. Paper-only. No trade authorization. No Risk of Ruin estimate.
Watchlist: SPY, QQQ, AAPL, MSFT, NVDA, TSLA. Base close: Fri 2026-12-18.
Lens: value investor — mispricing, intrinsic-value gap, margin of safety.
Every material claim labeled FACT / INFERENCE / SPECULATION / UNVERIFIED.

## Synthesis — the 5 decision-relevant items

1. **No earnings binary for two weeks, after a sharp re-rate (Desk 1, FACT/INFERENCE).** No watchlist print Dec 19–Jan 2; next cluster is late Jan (MSFT/TSLA ~Jan 26–27 est., AAPL Jan 28 *or* Feb 4 — providers conflict, exact date UNVERIFIED; NVDA ~Feb 24 est.). Meanwhile Dec 16→18: NVDA +14.55%, TSLA +8.19%, MSFT +7.07%, QQQ +6.10%, SPY +4.49%, AAPL +3.43% (Yahoo closes, recomputed). Expectations bar for January rose with no verified guidance change — margin of safety did not improve.
2. **No rich-IV premium at the common anchor (Desk 3, INFERENCE).** At 2027-01-15 (28 DTE from Dec 18), ATM IV is at/below trailing RV20 on 6/6 names and below leave-one-out RV20 on 5/6 (AAPL +1.9pp the exception, ≈fair). SPY/QQQ/NVDA/TSLA realized windows are WINDOW-CONTINGENT (single day >30% of variance; TSLA flipped contingent when Dec 18 was included). The richer Feb-19 tenor in AAPL/MSFT/TSLA (+4.4 to +5.9pp) is late-Jan earnings-event vol inside that tenor — premium into a binary, avoid per desk rule. IV rank UNVERIFIED (no free history). Nightly IV file passed the 26h guard (as_of 2026-12-18 13:54 PT) but atm_iv was null 6/6 (expiry-day guard); levels are a labeled live Yahoo pull of Friday-close marks.
3. **Rates: January 25bp hike is base case; discount-rate anchor is 10Y 4.99%, not the post-hike low (Desk 7, INFERENCE).** Tally unchanged 4 HIKE / 2 CUT / 4 NEUTRAL. Kalshi Jan 25bp $0.83 (total hike ≈$0.85), futures-implied ~84% — venues agree, price hotter than the tally alone warrants (dots + Williams Dec 18 hawkish remarks + core PCE anchor; payrolls/housing CUT rows discounted). Resolving prints: Nov core PCE Dec 23, payrolls + Michigan prelim Jan 8. Two prior UNVERIFIEDs closed (housing 3-mo −7.0% CUT verified; HY OAS 3.71% Dec 17); claims labeling corrected (weekly 181k, 4-wk avg 187k).
4. **Front energy prices a Hormuz war premium; back of curve, gold, and gas refuse to confirm structural shortage (Desk 5, INFERENCE).** Brent +6.19% on the week to 90.02, WTI backwardated (Jan–Jun +$4.55), EIA crude −2.1M bbl trade-driven, SPR 263.1M. But Jun WTI 76.70, gold −1.76% wk, natgas −10.07% wk on +6.2% storage surplus. Dec 19 IRGC tanker claims UNVERIFIED. Funding: H.R. 1520 signed Dec 12 funds most agencies through Mar 19, 2027 — no shutdown framing; EIA/USDA on schedule (holiday shifts only).
5. **Calendar mechanics, not mispricing (Desks 2 + 6, FACT).** Only in-window ex-date: QQQ Mon Dec 21 distribution, amount/pay UNVERIFIED (trackers conflict). SPY went ex Dec 18 ($2.33653, pay Jan 29); NVDA $0.25 cash lands Dec 23; MSFT next $0.98 ex Feb 18, 2027 already declared; no cuts/specials. Same Monday, Nasdaq-100 reconstitution (Fast Entry) changes QQQ's basket before the open — Monday tracking reads vs old constituents are composition, not parity violation. Parity intact: SPY/QQQ strike-consistent implied carry, SPY box executable band straddles PV(width), no executable box arbitrage.

**Cross-desk contradiction resolved:** AAPL earnings date — Desk 3's Feb-tenor earnings-hump read uses Yahoo's Jan 28; Desk 1 found GoBull/WallStreetZen at Feb 4. Either date is inside the Feb-19 tenor, so Desk 3's conclusion stands; the exact date is UNVERIFIED until issuer-confirmed. MSFT/TSLA Jan 26 vs 27 similarly immaterial to tenor placement, exact date UNVERIFIED.

---

## 1. Earnings Event desk

**Question:** Does any watchlist name carry an earnings binary in Sat 2026-12-19–Sat 2027-01-02, and if not, when is the next one?

**FACT: No watchlist company reports in the Dec 19–Jan 2 window.** Yahoo `calendarEvents` (cookie+crumb, 2026-12-19 21:29 UTC) puts every single-name next print in late Jan/Feb 2027, each `isEarningsDateEstimate: true` — vendor estimates, none issuer-confirmed. SPY/QQQ are ETFs. Nasdaq earnings API returned empty body/timeout — a **failed pull, not an empty calendar**; Nasdaq cross-check **UNVERIFIED**. SEC EDGAR (2026-12-19 21:30 UTC): no earnings 8-K among 8 most recent filings for AAPL/MSFT/NVDA/TSLA (one TSLA 8-K 2026-12-07 subject not opened — UNVERIFIED).

| Symbol | In window? | Next print (estimates) | BMO/AMC | Yahoo consensus EPS/rev | Implied move | Hist. avg \|move\| last 4 |
|---|---|---|---|---|---|---|
| SPY/QQQ | No — ETF, FACT | N/A | N/A | N/A | N/A | N/A |
| AAPL | No, FACT | UNVERIFIED: Yahoo Thu 2027-01-28 vs GoBull/WallStreetZen Thu 2027-02-04 | UNVERIFIED (AMC pattern INFERENCE) | $2.92 / $156.58B | UNVERIFIED (basis) | 3.24% |
| MSFT | No, FACT | Wed 2027-01-27 est. (some Tue Jan 26) | UNVERIFIED (AMC INFERENCE) | $4.85 / $96.67B | UNVERIFIED | 7.40% |
| NVDA | No, FACT | Wed 2027-02-24 est. (some Tue Feb 23) | UNVERIFIED (AMC INFERENCE) | $2.87 / $130.27B | UNVERIFIED | 4.72% |
| TSLA | No, FACT | Wed 2027-01-27 est. (some Tue Jan 26) | UNVERIFIED (AMC INFERENCE) | $0.50 / $29.09B, basis UNVERIFIED (range $0.36–$0.88) | UNVERIFIED | 6.15% |

**Implied move UNVERIFIED, not estimated (FACT):** no in-window event; Jan/Feb bracketing expiries sit 5–9 weeks out, so a straddle there prices weeks of non-event vol plus the event — quoting it as an earnings move would be a basis mismatch.

**Historical moves recomputed today (FACT arithmetic, Yahoo v8 closes, report-date → next session, last 4):** AAPL +0.46/+3.24/−7.35/−1.90% → 3.24%; MSFT −9.99/−3.93/+15.51/−0.16% → 7.40%; NVDA −5.46/−1.77/+8.74/−2.89% → 4.72%; TSLA −3.45/−3.56/−14.52/−3.08% → 6.15%. INFERENCE: MSFT/TSLA averages are single-move dominated (~half the sum each); neither is a clean January anchor.

**Most recent prints (FACT):** TSLA 2026-10-21, MSFT 2026-10-28, AAPL 2026-11-02, NVDA 2026-11-17. No new guidance verified since.

**Price context (FACT arithmetic, Yahoo v8; cause UNVERIFIED):** Dec 18 vs Dec 17 — SPY $727.39 (+1.15%), QQQ $677.90 (+1.57%), AAPL $337.76 (+2.75%), MSFT $452.15 (+2.95%), NVDA $141.22 (+2.50%), TSLA $393.33 (+4.60%). Dec 16→18: NVDA +14.55% ($123.28→$141.22), TSLA +8.19%, MSFT +7.07%, QQQ +6.10%, SPY +4.49%, AAPL +3.43%.

**Verdict:** Thesis — no binary Dec 19–Jan 2; next decision point is a clustered late-January risk window, dates still estimates with provider conflicts. Evidence — Yahoo estimate flags, EDGAR check, recomputed moves, price arithmetic; disconfirming checks: Nasdaq (failed, UNVERIFIED), secondary calendars (conflict, reported not resolved). What would change it — issuer-confirmed January dates (esp. AAPL Jan 28 vs Feb 4), pre-announcement/guidance 8-K before Jan 2, successful Nasdaq pull contradicting Yahoo, TSLA consensus basis clarified, expiries tight enough to price a clean event move.

Sources: Yahoo quoteSummary calendarEvents (query2.finance.yahoo.com/v10/finance/quoteSummary/{SYM}), Yahoo v8 chart, Nasdaq API (failed), SEC EDGAR submissions (AAPL CIK0000320193, MSFT CIK0000789019, NVDA CIK0001045810, TSLA CIK0001318605), gobull.ai/asset/earnings, wallstreetzen.com/stock-screener/earnings. As-of 2026-12-19 ~21:29–21:30 UTC.

---

## 2. Dividend Opportunity desk

**Question:** Which watchlist names go ex-dividend Dec 19–Jan 16, at what amount, and is any increase/cut/special decision-relevant? As-of Sat Dec 19 ~13:30 PT; Dec 18 closes Yahoo v8. Nasdaq dividend API empty/timed out — UNVERIFIED via Nasdaq.

| Ticker | Type | Ex-date | Amount | Pay | Label |
|---|---|---|---|---|---|
| QQQ | ETF distribution (pass-through, not corporate declaration) | Mon Dec 21, 2026 | UNVERIFIED (trackers $0.7941 = Dec 2025 amt; estimates $0.5253/$0.912) | UNVERIFIED (Dec 28 vs Jan 7) | Ex FACT; amt/pay UNVERIFIED |
| SPY, AAPL, MSFT, NVDA, TSLA | — | None in window | — | — | FACT (Yahoo actions + issuer) |

**Just outside / cash in window:** SPY ex Dec 18, 2026 $2.33653 pay Jan 29, 2027 (FACT; +23.7% vs Sep $1.889 is December distribution mechanics, not a board raise — INFERENCE; TTM yield 1.09%). NVDA ex Dec 2 $0.25 pay Dec 23 (FACT, declared Nov 17). MSFT ex Nov 19 $0.98 paid Dec 10; next declared Dec 2: $0.98 ex Feb 18, 2027 pay Mar 11 (FACT issuer). AAPL ex Nov 12 $0.27 paid Nov 16; next undeclared, normally late-Jan declaration (INFERENCE cadence). TSLA: no dividend (FACT).

**Increases/cuts/specials:** No cuts, no specials (FACT as of Dec 19 searches). MSFT 2026 raise $0.91→$0.98 (+7.7%) in effect. AAPL $0.26→$0.27 (+3.8%) in effect. NVDA $0.01→$0.25 (25×) May 2026, held Sep/Dec (FACT); 0.71% forward yield — cash-return signal, not income thesis (INFERENCE). SPY/QQQ amounts float with constituent payouts — not dividend growth (FACT).

**Consecutive-increase counts (dividend-count-standard.md):** MSFT 24 (FACT, incl. Sep 2026 raise; screener 23 excludes 2003 initiation — do not drift). AAPL 15 (INFERENCE applying standard; screeners 14). NVDA 1 (INFERENCE: no increase announced 2025, streak reset; 2026 starts new run). SPY/QQQ n/a; TSLA none.

**Value read (FACT arithmetic):** forward yields MSFT 0.87%, NVDA 0.71%, AAPL 0.32%, SPY 1.09% trailing, QQQ ~0.46% trailing. Dividend value here is capital-allocation signal, not margin of safety; capturing QQQ Dec 21 / SPY Jan 29 cash creates no mispricing (INFERENCE).

**Verdict:** Thesis — nothing in the calendar changes intrinsic value; only QQQ Dec 21, amount/pay undeclared. Evidence above. What would change it — Invesco declaring materially different QQQ amount or capital-gains component; any special/cut/TSLA initiation; AAPL late-Jan declaration breaking raise pattern; NVDA holding $0.25 through 2027.

Sources: Yahoo v8 dividend actions (all six, this session); MSFT issuer https://news.microsoft.com/source/2026/12/02/microsoft-announces-quarterly-dividend-30/ ; AAPL https://investor.apple.com/dividend-history/default.aspx ; SPY https://stockanalysis.com/etf/spy/dividend/?s=eod ; QQQ trackers marketchameleon.com, algovestiq.com, divtrkr.com; NVDA zacks.com dividend history. As-of Dec 19, 2026.

---

## 3. Overnight Premium desk (IV)

**Question:** At one common expiry, is IV rich vs trailing realized — margin of safety in premium — or already discounting the jump regime?

**Anchor (basis rule):** All comparisons at **2027-01-15, 28 calendar DTE from Fri Dec 18 close** (27 DTE from Dec 19). Term structure Jan 15 → Feb 19, 2027 (63 DTE), both common to all six. No front-tenor vendor IV compared across expiries or vs realized. Every symbol straddle-checked at anchor.

**Freshness guard (FACT):** `nightly/2026-12-18-iv-inputs.json` exists, as_of 2026-12-18T14:54:31-07:00 (13:54 PT Dec 18), age ~23.6h — within 26h guard, PASS. But atm_iv null 6/6 (nearest expiry dead at pull; failed closed), RV window 2026-11-19→12-17, next_earnings null (Nasdaq timeout). **Supplement labeled:** IV levels from live Yahoo v7 pull Sat 2026-12-19 21:27 UTC (cookie+crumb); underlying/option marks are Fri Dec 18 close re-read Saturday, not new pricing. Live pull reproduces `2026-12-18-jan15-iv-check.json` quote-for-quote (SPY ATM strike 727 vs 725 only) — consistency check, not independent basis.

### Anchor table — Jan 15, 2027 (28 DTE)

| Sym | Spot | ATM K | Call IV | Put IV | ATM IV | Straddle mid (% spot) | Straddle-implied IV | Vendor−straddle |
|---|---|---|---|---|---|---|---|---|
| SPY | 727.39 | 727 | 16.14% | 12.92% | 14.53% | 23.18 (3.19%) | 14.42% | +0.11pp |
| QQQ | 677.90 | 680 | 20.83% | 19.47% | 20.15% | 30.05 (4.43%) | 20.06% | +0.09pp |
| AAPL | 337.76 | 340 | 23.57% | 20.24% | 21.90% | 16.18 (4.79%) | 21.67% | +0.23pp |
| MSFT | 452.15 | 450 | 33.62% | 30.71% | 32.17% | 31.28 (6.92%) | 31.30% | +0.87pp |
| NVDA | 141.22 | 140 | 52.99% | 49.89% | 51.44% | 15.93 (11.28%) | 51.03% | +0.41pp |
| TSLA | 393.33 | 395 | 41.05% | 38.48% | 39.77% | 34.08 (8.66%) | 39.20% | +0.57pp |

INFERENCE: vendor vs straddle-implied agree within 0.9pp on all six — levels internally consistent. No skew verdict from single strike.

### IV vs realized — stale-jump screen

RV20 recomputed this session, Yahoo v8 closes 2026-11-20→12-18, 19 log returns, sample stdev ×√252.

| Sym | Jan-15 IV | RV20 incl Dec 18 | RV20 file thru Dec 17 | Max-day var share (incl/file) | Contingent? | IV−RV20 | IV−LOO RV20 |
|---|---|---|---|---|---|---|---|
| SPY | 14.53% | 26.97% | 30.37% | 39.6%/32.1% | YES | −12.4pp | −7.3pp |
| QQQ | 20.15% | 38.80% | 45.02% | 40.2%/31.5% | YES | −18.7pp | −11.4pp |
| AAPL | 21.90% | 22.72% | 20.97% | 26.4%/29.3% | No | −0.8pp | +1.9pp |
| MSFT | 32.17% | 39.18% | 38.01% | 14.7%/14.8% | No | −7.0pp | −5.4pp |
| NVDA | 51.44% | 125.15% | 137.23% | 66.5%/55.6% | YES | −73.7pp | −21.9pp |
| TSLA | 39.77% | 70.30% | 75.26% | 33.0%/29.5% | YES (flipped) | −30.5pp | −16.1pp |

LOO excludes largest squared-return day (SPY/QQQ/NVDA Nov 23: +4.6/+6.8/+27.4%; TSLA Dec 7 −10.9%; AAPL Dec 10 −3.1%; MSFT Dec 9 −4.1%). FACT: TSLA flips contingent including Dec 18. Four of six WINDOW-CONTINGENT — gaps are jump-window magnitudes, not clean verdicts. INFERENCE: IV below RV20 on 6/6, below LOO on 5/6 — market pricing vol normalization, no demonstrably rich name; clean reads AAPL ≈fair, MSFT IV discount. **IV rank UNVERIFIED all six.**

### Term structure Jan 15 → Feb 19, 2027

| Sym | Jan IV | Feb IV | Slope | Earnings in Feb window? |
|---|---|---|---|---|
| SPY | 14.53% | 16.16% | +1.63pp | n/a ETF |
| QQQ | 20.15% | 21.86% | +1.71pp | n/a ETF |
| AAPL | 21.90% | 26.45% | +4.54pp | Yes (Jan 28 Yahoo / Feb 4 secondary — either inside) |
| MSFT | 32.17% | 38.08% | +5.91pp | Yes ~Jan 27 est. |
| NVDA | 51.44% | 50.53% | −0.92pp | No — ~Feb 24, after expiry |
| TSLA | 39.77% | 44.17% | +4.41pp | Yes ~Jan 27 est. |

FACT: no earnings inside Jan-15 anchor. INFERENCE: steep AAPL/MSFT/TSLA contango is the earnings hump in Feb tenor — premium sold into Feb 19 there is premium into a binary (avoid). NVDA slight backwardation consistent with event vol in neither tenor. MSFT Feb put market wide (23.55/26.20), widest error bar.

**Verdict:** Thesis — no clean rich-IV opportunity at Jan-15 anchor; selling premium has no demonstrated margin of safety. Evidence — IVs straddle-validated, IV−RV negative 6/6, IV−LOO negative 5/6, contingent shares above; disconfirming LOO check performed, discount survives on five. What would change it — Nov 23 jump aging out early Jan with IV holding; IV-rank history available; earnings moving into Jan-15 window; Monday pull repricing IV materially above Friday marks.

Sources: Yahoo v7 options + v8 chart + v10 quoteSummary pulled 2026-12-19 21:27 UTC (Friday marks); nightly 2026-12-18-iv-inputs.json, 2026-12-18-jan15-iv-check.json.

---

## 4. Open Quant/AI Model Lab

**Coverage (FACT):** Saturday, no new arXiv announcement expected; Dec 17–18 covered 2026-12-18 (#656–#661), kaizen already ran today. Sweep: ml-quant week-3 issue 2026-12-18 (https://www.ml-quant.com/issues/2026-12-18/) + search legs (options/IV, earnings drift, dividend forecasting, purged WF, free options API), deduped vs ledger (6 new IDs 0 hits pre-append). No new earnings-drift/dividend/purged-CV/free-API candidate (FACT within searched sources). GitHub leg skipped per run ban — code/license NOT verified.

**6 new candidates, scored via `hedge_desk.research_intelligence.assess_source`, appended to quant-lab-ledger.md as #662–#667 (verified grep, file 811 lines):**

| # | Candidate | Score | Disp. | Read |
|---|---|---|---|---|
| 666 | Wang/Liang, PEG-Bench: Auditing Predictive Rankings Against Post-Cost Performance, arXiv:2612.23048 | 75 | TEST | Run top. Forecasts fixed, predictive ranking vs post-cost proxy + action mappings (90d crypto LOB): leader changes/negative at 3bps in all six settings; positive leading estimates' day-level 95% intervals span zero (source-reported UNVERIFIED, abstract only). Ancillary code + claim-evidence map; license UNVERIFIED. |
| 662 | Hizmeri/Kostakis/Sarno, The Anticipated Jump Risk Premium, SSRN 7774939 | 62 | WATCH | AJR from 1DTE SPX options predicts next-day excess returns, +22.4bp/day after top-quartile AJR, t=3.67 (UNVERIFIED abstract, sample unstated). INFERENCE: other side of overnight premium selling — Premium-desk relevant if replicable from free SPY chains. |
| 663 | Mosrang, Hybrid Econometric-Deep Learning Loss-Matched, SSRN 7779840 | 60 | WATCH | No ML/DL beats HAR-X loss-matched (Nifty/VIX 2010–2026, QLIKE, DM+Holm+MCS); EGARCH adds nothing (UNVERIFIED). Transferable vol-model gate: loss-matching + HAR-X bar. |
| 664 | Kumar/Wani/Shah/Mehta, Gross-to-Net Sharpe Attrition, SSRN 7784305 | 57 | WATCH | Bounded book net Sharpe negative all 3 markets at $1B, none significantly positive; headline cells post-hoc (UNVERIFIED). Desk transfer: gross-to-net accounting, coverage-asymmetry warning. |
| 665 | Sonthonnax, One-smile Dupire Sequential Local Vol, SSRN 7793798 | 51 | WATCH | SPX smile to 1 vol bp in 37 vs 155 iterations (UNVERIFIED abstract). Tooling, not signal. |
| 667 | Akahori et al., Option Pricing under Pólya Urn Processes, arXiv:2612.28464 | 36 | ARCHIVE | Pure theory, no empirical test, no desk lane (UNVERIFIED secondary record). |

**Verdict:** Thesis (INFERENCE) — today's value is validation methodology, not signals: PEG-Bench post-cost audit (#666 TEST), loss-matched HAR-X bar (#663), gross-to-net attrition (#664) attack predictive scores that don't survive costs/loss-matching/capacity; AJR (#662) is a warning label for 1DTE premium. Evidence — scores above, all empirical claims abstract-only UNVERIFIED, no code/license verified. What would change it — PEG-Bench LICENSE + claim-evidence map surviving sandbox read; full-paper AJR replicable from free SPY chains with stated sample (→TEST); code for #663 enabling SPY/QQQ HAR-X run.

---

## 5. Weather/War/Logistics Futures Event desk

**Question:** Fresh catalysts priced as persistent shortage or transitory premium — margin-of-safety input for watchlist?

**Funding (FACT):** H.R. 1520 passed House Dec 9 (344–74), Senate Dec 11 (82–14), signed Dec 12, funds most agencies through Mar 19, 2027. Standing "through Dec 11" note superseded; no shutdown framing. EIA petroleum due Dec 23 (w/e Dec 18); EIA gas storage Wed Dec 23 12:00 ET holiday shift. Sources: crapo.senate.gov Dec 11 statement; ttnews.com Dec 14.

**Energy:** Hormuz effectively closed/restricted since Feb 28, 2026 (reported FACT); Dec 18 transits 25 vessels (~28% of ~88/day norm, Windward), Kpler oil flows ~9.9M b/d Dec 10–16 (~58% pre-war). IRGC Dec 19 tanker/mine claims and storm ban **UNVERIFIED** (CENTCOM disputed similar Dec 13). EIA w/e Dec 11 (rel. Dec 16, FACT primary ir.eia.gov/wpsr/overview.pdf): crude ex-SPR 422.5M bbl −2.1M w/w (first draw in six weeks) vs consensus build; SPR −4.0M to 263.1M; gasoline +3.1M to 226.3M; distillate +0.6M to 113.3M (−5% vs 5-yr); production 14.2M b/d; imports −944k to 5.5M, exports +746k to 4.3M; runs 96.9%. INFERENCE: draw trade-driven, not demand — can reverse Dec 23; SPR thin shock absorber.

**Futures (Yahoo v8, pulled Dec 19, same-contract, % recomputed):**

| Contract | Dec 11 | Dec 17 | Dec 18 | Week | Fri |
|---|---|---|---|---|---|
| Brent BZ=F Feb27 | 84.77 | 89.66 | 90.02 | +6.19% | +0.40% |
| WTI CL=F Jan27 | 77.20 | 81.51 | 81.25 | +5.25% | −0.32% |
| NatGas NG=F Jan27 | 3.971 | 3.607 | 3.571 | −10.07% | −1.00% |
| Gold GC=F | 3,743.70 | 3,734.60 | 3,677.90 | −1.76% | −1.52% |

FACT: WTI backwardated Jan 81.25 > Feb 80.69 > Mar 79.91 > Jun 76.70; Jan–Jun +$4.55. INFERENCE: near-term tightness/war premium in front, not permanently higher long-run price; gold down = no systemic safe-haven confirmation. One secondary Brent ~$87.80 flagged UNVERIFIED outlier vs Yahoo $90.02.

**Gas/weather:** EIA storage w/e Dec 11 (rel. Dec 17): −55 Bcf to 3,756 Bcf, beat ~41–43 consensus, ~half 5-yr avg draw; +219 Bcf/+6.2% vs 5-yr avg (FACT). NG Jan 3.897→3.607→3.571; Feb 3.114. Weather models: cold, warm Dec 22–24, cold Dec 24–26, diverge Dec 27–Jan 1 (ECMWF 375 vs GFS 314 HDD). INFERENCE: curve prices surplus/mild outlook; ECMWF tail = asymmetric Jan upside, weather-binary not value signal.

**Grains:** WASDE-678 Dec 10 (FACT): corn ending stocks +100M bu to 1,858M (exports −100M), soy unchanged 300M, wheat +5M to 748M, world wheat +2.1 MMT; Black Sea disrupting Russia/Ukraine wheat exports each −1.0 MMT. Prices Dec 11→18 (Yahoo, recomputed): corn 427.25→441.25¢ +3.28%, wheat 534.75→550.50 +2.95%, soy 1,264.25→1,271.25 +0.55%. INFERENCE: rising into bearish WASDE = logistics risk or short-covering; cause UNVERIFIED. Food-inflation background for Desk 7 only.

**Verdict:** Thesis — front energy prices Hormuz premium on trade-driven draw + record-low SPR; back curve/gold/gas refuse structural confirmation. Evidence above. What would change it — independent (UKMTO/IMO) confirmation of tanker losses or transits <25/day; Dec 23 EIA net imports staying depressed; Jun WTI rising through front or gold reversing; ECMWF cold verifying with >avg draws. Absent those: transitory premium, discount-rate input, not risk-chasing.

Sources: thehormuzstrait.com SITREP Dec 19; wisewallet.eu; deskterminal.com (UNVERIFIED claims); ir.eia.gov/wpsr/overview.pdf; morningstar.com Dow Jones Dec 16; fxempire.com, naturalgasbrief.com Dec 17–18; getarcresearch.com Dec 19; iowafarmbureau.com, hpj.com WASDE Dec 10–14; Yahoo v8 chart.

---

## 6. Box/Parity Observer

- **FACT (methodology in action):** Nasdaq-100 annual reconstitution effective before open Mon Dec 21: adds Anthropic (ANT), GM, HLT, KMB, MDLN; removes ALNY, CRWV, DXCM, MCHP, ODFL. Anthropic under Fast Entry provisions (methodology implemented 2026-05-01) — first December reconstitution under that rule set. No watchlist name added/removed; QQQ basket changes. Sources: nasdaq.com press releases; morningstar.com GlobeNewswire Dec 11. As-of Dec 19.
- **INFERENCE:** Monday QQQ-vs-old-basket dislocation is composition, not parity violation. Rebalance flow concentrated Fri Dec 18 close; dollar size UNVERIFIED.
- **FACT (parity check, Yahoo cookie+crumb Dec 19 ~13:30 PT, Fri Dec 18 marks):** SPY 727.39, 2027-01-15, K=726/727/728: (C−P) mid − (S−K) = +2.45/+2.57/+2.55 — strike-consistent single implied carry (~4.6% ann.), not localized violation. QQQ 677.90, K=675/680/685: +1.29/+1.09/+1.14 — strike-consistent (dividend in window, amount UNVERIFIED, not needed).
- **FACT (box SPY 726/728 Jan 15):** mid 1.905 vs width 2.00; executable sell 1.50 / buy 2.31 straddles PV(width). No executable box arbitrage; deterministic parity outranks model read.
- **FACT:** no material published parity-violation analysis last ~2 weeks. Secondary S&P growth/value + crypto-benchmark Dec 21 methodology reports UNVERIFIED vs primary S&P DJI.

**Verdict:** Thesis — parity intact; only material item is Monday's QQQ composition change. Evidence — strike-consistent carry, box band, Nasdaq primary releases. What would change it — strike-localized deviation outside executable band on live quotes; primary S&P DJI release confirming Dec 21 changes.

---

## 7. Bonds & Rates desk

**Headline (INFERENCE):** No new indicator print since yesterday (Saturday; FRED daily series end Dec 17) — tally unchanged **4 HIKE / 2 CUT / 4 NEUTRAL** for Jan 26–27, 2027 FOMC. What moved: Williams hawkish Fri Dec 18, Kalshi Jan 25bp $0.82→$0.83, futures-implied ~84%. Two UNVERIFIEDs closed (housing base, HY OAS), one labeling correction (claims). Anchor discount rate at 10Y 4.99% (Dec 17).

**Module (FACT):** `rates_desk.rates_environment()` succeeded, REAL_FRED_RATES, as_of 2026-12-19, fred-public-csv-http-200, trade_authorized false. Latest obs Dec 17 (Dec 18 yields not yet in FRED, verified direct pull). Indicators scored per desk7-core-indicators.md from FRED pulls this session (`--limit=N`) + primary releases.

| Series | Read | As-of |
|---|---|---|
| Fed funds eff. (DFF/EFFR) | 4.14% | Dec 17 |
| 2Y (DGS2) | 4.81% | Dec 17 |
| 10Y (DGS10) | 4.99% | Dec 17 |
| 2s10s | +18bp UPWARD_SLOPING | Dec 17 |
| SOFR / OBFR | 4.17% / 4.14% | Dec 17 |
| SOFR−EFFR | +3bp | Dec 17 |

Curve (FACT module history): 2s10s +22bp Dec 3 → +14 Dec 9 → +17 Dec 15 → +19 Dec 16 → +18 Dec 17; Dec 15→17 near-parallel bear shift (2Y +14bp, 10Y +15bp). INFERENCE: level repricing of discount rate, not shape signal. Funding +3bp: no stress.

| Indicator | Read (source, as-of) | Verdict | Broker POV |
|---|---|---|---|
| Core PCE | Oct +3.26% y/y, +0.29% m/m (FRED Dec 19; BEA Nov 25). Nov print Dec 23 | HIKE (both tripwires) | Anchor; soft CPI doesn't re-anchor. Dec 23 next chance to be wrong |
| Breakevens 5Y/10Y | 2.13%/2.14% Dec 18 (FRED) | NEUTRAL | Anchored; room for 25bp, no forced 50. Tripwire >2.75% far |
| Michigan yr-ahead | Dec final 3.5% (U-M rel. Dec 18; Nov 3.7%). FRED MICH Nov 3.7% cross-check only | NEUTRAL (HIKE >3.5%, exactly at) | 3.5% household vs 2.14% market credibility gap; leg no longer fires. Jan 8 prelim |
| Payrolls 3-mo | +47k (Nov −6k, Oct +144k, Sep +3k; BLS Dec 4). Dec report Jan 8 | CUT (<+50k) | Caps size at 25bp; unemployment stock 4.0% intact. Argues vs paying for duration, not cutting anchor |
| Claims 4-wk | Weekly 181k w/e Dec 12; 4-wk avg 187k (FRED). Correction: Dec 18 package mislabeled 187k as weekly | NEUTRAL (<250k) | Fastest signal contradicts payrolls CUT: hiring stalled, layoffs absent. >300k flips labor first |
| JOLTS | 7,739k Oct, +404k/3mo (BLS Dec 1). Nov Jan 5 | HIKE | Demand not rolled over; stale, weight below claims |
| Real GDP | Q3 +4.3% ann. 2nd est. (BEA Nov 25). 3rd Dec 23 | HIKE (>2.5%) | Above-trend; supports earnings power while discount rises — don't cancel |
| Housing starts | Nov 1,191k SAAR −7.1% m/m; Aug→Nov −7.0%/3mo (FRED). Prior UNVERIFIED base closed | CUT (−5%/3mo) | Transmission biting rate-sensitive sector; housing earnings, not anchor |
| HY OAS | 3.71% Dec 17 (FRED; Dec 16 3.89%). Prior exact UNVERIFIED closed | NEUTRAL (<4.00%) | No credit stress; tightening into hikes = risk appetite, not margin of safety. Watch >5% |
| FOMC/guidance | Dec 9 +25bp to 4.00–4.25%, 12–0; SEP dot 4.6% end-2027, 17/18 ≥2 more 2027 hikes (secondhand). Williams Dec 18 CNBC: AI capex demand "somewhat higher rates," policy "somewhat more restrictive" (secondhand) | HIKE | Vice chair reaffirmed dots 9 days post-hike; strongest January input |

Tally 4/2/4 unchanged. Context (carried Dec 18): Nov CPI −0.1% m/m +3.7% y/y, core +0.2%/+2.9% — consistent with PCE HIKE.

**Market pricing vs read:** Kalshi direct Dec 19 (`_dollars`): Jan 25bp H25 last $0.83 bid/ask $0.83/$0.84, >25bp $0.02, hold $0.17, cut $0.01; total hike ≈$0.85. March 25bp $0.61 unchanged. Futures-implied ~84% Jan hike / 16% hold, implied EFFR ~4.35% (secondhand trackers on Dec 18 settles; CNBC 85%; one 100% tracker rejected on its own arithmetic, implies ~86%). **Disagreement (INFERENCE):** venues agree with each other and direction, price hotter than 4/2/4 warrants — pricing dots+Williams+PCE, discounting payrolls/housing. Resolving: core PCE Dec 23, payrolls/Michigan Jan 8, minutes Dec 30 (secondhand date).

**Graham lens:** 10Y 4.99%, g=3.00% assumed → Gordon multiple 50.25× vs 48.08× at Dec 3 5.08%, 54.35× at Dec 15 4.84% low (FACT inputs, stated assumption). INFERENCE: anchoring to post-hike low overstates intrinsic ~8% on this sensitivity; bond side pays ~5% contractual. Earnings-yield spread UNVERIFIED (no primary source pulled).

**Verdict:** Thesis (INFERENCE) — Jan 25bp base case, 83–85% pricing defensible on dots/Williams, little room for CUT rows to be right; margin of safety must widen into January. Evidence — PCE both tripwires, 12–0 + dots, Williams, claims/JOLTS intact, breakevens 2.14%, HY OAS 3.71%, SOFR−EFFR +3bp. Disconfirming checked — payrolls +47k, housing −7.0%, Michigan at tripwire, soft CPI m/m; none touches PCE/guidance pillars. What would change it — Nov core PCE Dec 23 ≤+0.15% m/m (≥+0.30% validates market); claims 4-wk >250k toward 300k; Dec payrolls Jan 8 sub-+50k with unemployment rising; Michigan Jan 8 >3.5% restores HIKE; HY OAS >5.00%; named speaker guiding January pause. Any two of first three break base case.

Sources: module pull this session; FRED pulls (PCEPILFE, T5YIE, T10YIE, MICH, PAYEMS, ICSA, JTSJOL, HOUST, A191RL1Q225SBEA, BAMLH0A0HYM2, DGS2/DGS10/DFF/SOFR/EFFR/OBFR); Kalshi API KXFEDDECISION-27JAN/27MAR Dec 19; U-M sca.isr.umich.edu Dec 18; FOMC/SEP secondhand Dec 9–11; Williams CNBC secondhand Dec 18; futures trackers secondhand; desk7-core-indicators.md; 2026-12-18.md §7 continuity.

---

*All seven desks reported. No desk FAILED. Research only — no git/GitHub operations, no code changes (sole write besides this package: quant-lab-ledger.md #662–#667 append by Desk 4).*
