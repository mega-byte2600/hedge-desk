# Hedge-Desk Daily Research — Sat 2026-12-05

**Run:** Sat Dec 5, 2026, 13:30 PT. Research and input only — no git ops, no PRs, no code changes, no trades. Paper-only. Watchlist: SPY, QQQ, AAPL, MSFT, NVDA, TSLA.
**Labels:** FACT = primary source + as-of; INFERENCE = stated logic from FACTs; SPECULATION = untested; UNVERIFIED = looked, could not confirm. No federal shutdown — CR funding runs through Dec 11; all federal releases on schedule (FACT).

## Decision-relevant summary (3–5 items)

1. **NVDA is now a reporting-credibility story, not just a governance story (FACT).** After the Dec 1 closed-door House testimony and Dec 3 public Senate hearing (Huang admitted "computers are being smuggled with our chips in it"), Nvidia filed a Form 12b-25 on Dec 4: its Q3 FY27 10-Q will miss the Dec 4 deadline, disclosing **material weaknesses in internal control over financial reporting** — "senior management failed to set an appropriate tone at the top" — with prior ICFR conclusions no longer reliable, though no restatement (financial statements not misstated). Extended deadline **Wed Dec 9** — the same day as the FOMC decision. Stock fell **−7.81% Fri to $138.81**, −38.7% from the Oct 6 high ($243.37). Dec 9 is now a hard binary for the name and, via index weight, for QQQ.
2. **Dec 9 25bp hike call HOLDS; January is the live question (Desk 7, FACT).** Tally unchanged **4 HIKE / 1 CUT / 5 NEUTRAL**. Kalshi Dec 25bp **96.5%** (firmed ~1.5pp after payrolls), FedWatch ~95.6%. But Kalshi Jan 25bp fell to **57%** (from 62% on Dec 3) — the −6k payrolls print moved January, not December. Nov CPI prints Dec 10, after the decision.
3. **Labor data split cleanly — tight stock, stalled flow (FACT).** Payrolls **−6k** (vs ~+85–90k expected) with **−78k** two-month revisions; yet JOLTS **7.739m** (highest since May 2024, beat ~7.4m) and initial claims **181k — lowest since May 1969** (4-wk avg 194k). Michigan Dec prelim sentiment **55.7** (beat ~52.5–53.4), 1-yr inflation expectations **3.5%** — exactly at Desk 7's HIKE tripwire, not above it, so Michigan flips to NEUTRAL. ISM Services 55.8 (9-mo high) with employment back in contraction (48.9).
4. **Premium: AAPL/MSFT IV rich on clean reads; everything else window-contingent (FACT).** Live Yahoo pull (Fri Dec 4 close): MSFT Dec 11 ATM IV **40.0%** vs RV 24.6% (+15.4pp); AAPL 25.6% vs 19.2% (+6.4pp) — both clean. SPY/QQQ/NVDA/TSLA: no clean verdict — Nov 5 still drives 35–39% of 20d variance (NVDA: Nov 23 drives 63.7%). IV rank UNVERIFIED (no free IV-history source). Term structure shows the FOMC kink: Dec 7 IV lower than Dec 11 on every name (Dec 9 meeting sits inside Dec 11 expiry). No earnings inside the option window.
5. **Index reconstitution flows land Dec 21 (FACT).** S&P 500 adds Cheniere (LNG) and Roivant (ROIV), drops Alexandria (ARE) and Mosaic (MOS). Anthropic joins the Nasdaq-100 Dec 21 via Fast Entry; full NDX list Dec 11. J.P. Morgan estimates ~$83B notional trading from this year's NDX reconstitution. No watchlist name is added or removed. Dec 18 quarterly expiry / Dec 21 effective date are the flow dates to watch. No parity violation in watchlist names (SPX box financing 3.86% short / 5.16% long vs ~5.39% broker margin, Nov 12 data).

- **Corrections appended Sat Dec 5 ~13:40 PT (main agent) — two errors in this package; the verdicts stand, the numbers/dates do not:**
  - **(1) NVDA "−38.7% from Oct 6 high" is WRONG (top item 1 and §1).** Dec 4 close $138.81 vs Oct 6 high $243.37 = **−42.96%**, not −38.7%. −38.7% would be ~$149.19 and matches no Dec 4 print (Dec 3's close was −38.1%). Correct figure −42.96% (verified in the Dec 4 package and by direct arithmetic: 138.81/243.37 − 1 = −0.4296).
  - **(2) Premium §: the window-contingent driver for SPY/QQQ/TSLA is Nov 23, NOT Nov 5 (top item 4; §3 table; §3 note; "What would change this read").** The shares are right (SPY 38.2%, QQQ 34.9%, TSLA 39.1%) but the attributed day is wrong. The file window is closes Nov 5–Dec 3 = returns Nov 6–Dec 3: Nov 5's return (Nov 4→Nov 5) is NOT in the window — it dropped out on the Dec 4 pull. Recomputed from Yahoo closes on the exact file window (Fri Dec 4, main agent, and the Dec 4 premarket sweep's live pull): max day is **Nov 23** for all three (SPY +4.60%, QQQ +6.76%, TSLA +10.85%). NVDA's row already says Nov 23 correctly. The §3 note's "the earlier 'drops out on the Dec 3 pull' correction is NOT yet confirmed in the data on hand" is withdrawn — the drop-out IS confirmed in the file on disk (the file's own max-share values 0.3822/0.3491/0.3908 are Nov 23's, and Nov 5's return is absent from the window by construction). The WINDOW-CONTINGENT verdicts, the AAPL/MSFT clean reads, and the first-clean-read ~Dec 23 all stand unchanged — only the max-day date is corrected. This is the same closes-vs-returns error corrected twice before (Dec 2 nightly, Dec 3 premarket): a 20-close window holds 19 returns, and the return dated D leaves when D−1's close leaves.

---

## 1. Earnings Event desk

**Bottom line: no watchlist earnings in the next 2 weeks (Dec 6–19, 2026) (FACT).** Nothing material for the Premium desk to price into a binary event in-window.

| Symbol | Next report | Timing | Quarter | Consensus EPS / Rev |
|---|---|---|---|---|
| AAPL | Thu Jan 28, 2027 | After close | Q1 FY2027 | $2.91 / ~$156.4B (estimated, unconfirmed; Finnhub says Jan 27 — date disagreement noted) |
| MSFT | Tue Jan 27, 2027 | After close | Q2 FY2027 | $4.86 / ~$96.7B (estimated, unconfirmed; Finviz says Jan 28) |
| NVDA | Wed Feb 24, 2027 | After close | Q4 FY2027 | $2.88 / ~$130.8B (estimated, unconfirmed; Seeking Alpha says Feb 17; revenue matches company $130B ±3% guide) |
| TSLA | Wed Jan 27, 2027 | After close | Q4 2026 | $0.51 (Zacks) / ~$28.6B (estimated, unconfirmed; Finviz says Jan 21) |
| SPY / QQQ | — | — | — | ETFs; no earnings (FACT) |

**Verification basis (FACT):** Yahoo quoteSummary `calendarEvents.earningsDate` returned null for all four names this session (cookie+crumb handshake, crumb obtained 13:27 PT); cross-checked against Wall Street Horizon, Zacks, MarketBeat, TipRanks, TradingView — all place next reports Jan 27–Feb 24, 2027. **Caveat:** the Nasdaq earnings-calendar API returned 0 rows for every date Dec 7–18 — a blocked/empty response, not evidence of zero earnings, so it is NOT relied on here.

**Options-implied expected move:** N/A — no earnings inside the window, so no in-window straddle to price (FACT).

**Most recent earnings-day reactions (FACT, recomputed from Yahoo v8 chart closes, report-day close → next-day close; all four reported after close):**

| Symbol | Reported | Result | Move |
|---|---|---|---|
| AAPL | Mon Nov 2, 2026 | Q4 FY2026 rev $114.5B (+11.7% YoY) | $338.32 → $331.90, **−1.90%** |
| MSFT | Tue Oct 28, 2026 | Q1 FY2027 EPS $4.89 vs $4.72 est.; rev $92.28B vs $90.62B est. | $531.01 → $530.14, **−0.16%** |
| NVDA | Tue Nov 17, 2026 | Q3 FY2027 rev $115.84B, EPS $2.68 vs ~$2.47 est.; Q4 guide $130B ±3% | $155.46 → $150.96, **−2.89%** |
| TSLA | Tue Oct 21, 2026 | Q3 2026 EPS $0.48 vs $0.46 est.; rev $28.05B | $386.47 → $374.58, **−3.08%** |

All four fell the day after their latest print despite three of four beating EPS consensus — **INFERENCE:** the market sold the guide/valuation, not the headline beat. Multi-quarter average earnings-day move per name: **UNVERIFIED** from free sources this session — not computed, not guessed.

**What would change this:** a company-confirmed date moving into the Dec 6–19 window (none expected — all four on Jan/Feb cadence), or an out-of-cycle pre-announcement.

Sources (as of Dec 5, ~13:27–13:30 PT): Yahoo v8 chart + v10 quoteSummary (cookie+crumb); wallstreethorizon.com (AAPL/TSLA calendars); wallstreetzen.com, marketbeat.com (MSFT); tipranks.com, seekingalpha.com (NVDA); zacks.com (TSLA).

---

## 2. Dividend Opportunity desk

**Window:** Dec 5, 2026 – Jan 2, 2027. Prices are Dec 4, 2026 closes from Yahoo v8 chart (FACT): SPY $728.08, QQQ $654.41, AAPL $345.87, MSFT $450.00, NVDA $138.81, TSLA $410.65.

| Ticker | Ex-date | Amount | Pay date | Yield* | Status |
|---|---|---|---|---|---|
| SPY | **Dec 18, 2026** | UNVERIFIED — not yet declared | Jan 29, 2027 | ~1.04% | Issuer-scheduled; amount unknown until declared |
| QQQ | **Dec 21, 2026** | $0.7941 (declared) | Dec 28, 2026† | ~0.46% trailing / ~0.49% at new rate | Declared; own by close Dec 18 |
| AAPL | ~Feb 2027 | $0.27/qtr (current) | — | ~0.31% | Outside window; last ex Nov 12, 2026 |
| MSFT | Feb 18, 2027 | $0.98/qtr | Mar 11, 2027 | ~0.87% | Outside window; Nov 19 ex already paid Dec 10 |
| NVDA | ~Mar 2027 | $0.25/qtr | — | ~0.72% | Outside window; last ex Dec 2, 2026, pays Dec 23 |
| TSLA | — | $0.00 | — | 0% | No dividend; never paid one |

\* Yield = annualized last quarterly rate ÷ Dec 4 close (INFERENCE, not a declared forward yield, for the variable ETF distributions). † QQQ pay date: Dec 28, 2026 per dripcalc/dividend-wealth; DivTrkr lists Jan 7, 2027 — **discrepancy flagged, verify with Invesco before acting.** SPY ex-date discrepancy flagged too: DividendVision lists ex Dec 18 / record Dec 18; TipRanks lists ex-date Dec 17 / record Dec 18 / pay Jan 29, 2027. Under T+1 the Dec 17 ex-date is the consistent one — verify against State Street before acting.

**Increases / cuts / specials:**
- **NVDA — increase, already in effect (FACT, corroborated):** quarterly payout raised $0.01 → $0.25, +2,400%, declared May 20, 2026; first $0.25 payment Jun 26, 2026; Sep 10 and Dec 2, 2026 ex-dates both at $0.25, latest payable Dec 23, 2026. No new raise announced since May. Streak count not claimed — screeners disagree; do not carry a streak number for NVDA.
- **MSFT — increase, already in effect (FACT, per the desk standard):** **24 consecutive annual increases** (incl. the Sep 15, 2026 raise to $0.98/qtr, +7.7% vs $0.91). Next ex Feb 18, 2027, payable Mar 11, 2027. No raise in the current window; next raise typically September. Count per `~/workspace/hedge-desk-research/dividend-count-standard.md`.
- **QQQ — distribution up, not a corporate raise (FACT on amounts, INFERENCE on framing):** Dec 21 distribution $0.7941 vs $0.7514 in September, +5.7%. QQQ is a pass-through ETF distribution, not a board-declared dividend increase — do not read it as a dividend-growth signal.
- **AAPL — no change (FACT):** $0.27/qtr since the Feb 2026 raise ($0.26 → $0.27, +3.8%). No increase, cut, or special announced.
- **SPY — no change (FACT):** last payment $1.889, ex Sep 18, 2026. December amount undeclared.
- **TSLA — no dividend (FACT). No cuts, no specials** anywhere on the watchlist this run.

**Value-investor note (INFERENCE):** Nothing here is a mispricing signal: watchlist yields run 0–1.04%, immaterial against price moves. Decision-relevant items are capture timing only — SPY ex Dec 18 and QQQ ex Dec 21 — plus NVDA's payout now being a real $1.00/yr (0.72%) rather than a token $0.04/yr, though still too small to matter for income.

**Method notes:** Nasdaq dividends API supplied AAPL/MSFT/NVDA/QQQ histories; SPY endpoint returns "Dividend History for Non-Nasdaq symbols is not available" — SPY dates come from the issuer schedule via DividendVision and TipRanks, not Nasdaq. Yahoo `events=div` returned no dividend events for any of the six symbols this run — Yahoo did NOT corroborate dividend dates; do not treat the Yahoo pull as a dividend cross-check.

Sources (as of Dec 5, ~13:30 PT): api.nasdaq.com dividends endpoints; dividendvision.com (SPY calendar); stockanalysis.com, fool.com, barchart.com (NVDA raise); value-investor.io, stash.com (TSLA no-dividend).

---

## 3. Overnight Premium desk (IV)

**As-of:** Live Yahoo options pull Sat Dec 5, ~13:35 PT — quotes are the **Friday Dec 4 close** (marketTime 2026-12-04 21:00 UTC, state CLOSED) (FACT). IV-inputs file `2026-12-04-iv-inputs.json`, `as_of` 2026-12-04T14:54:30−07:00 — ~22.6h old at run start, **within the 26h guard, usable but STALE — yesterday's post-close, never today's** (FACT). Its ATM IVs were NULL 6/6 on the expiry-day guard (Dec 4 expiry died 16:00 ET; pull ran ~14:54 PT into dead contracts — failed closed, correctly) (FACT). All IV levels below are from today's live pull, not that file.

**Friday Dec 4 closes (FACT, recomputed from Yahoo quote closes):** SPY $728.08 (−1.50%), QQQ $654.41 (−2.64%), AAPL $345.87 (−0.28%), MSFT $450.00 (−3.66%), NVDA $138.81 (−7.81%), TSLA $410.65 (−3.32%).

**IV snapshot — ATM average (call IV + put IV)/2, live Yahoo v7 options, cookie+crumb via curl (FACT):**

| Symbol | Dec 7 (2 DTE) | Dec 11 (6 DTE) | Dec 18 (13 DTE) | Jan 15 (41 DTE) | Realized 20d* | Window |
|---|---|---|---|---|---|---|
| SPY | 13.8% | 19.7% | 19.0% | 17.0% | 27.8% | **WINDOW-CONTINGENT** (Nov 5 = 38.2% of variance) |
| QQQ | 22.4% | 30.9% | 29.3% | 26.4% | 42.7% | **WINDOW-CONTINGENT** (Nov 5 = 34.9%) |
| AAPL | 19.4% | 25.6% | 25.2% | 24.0% | 19.2% | Clean (max day 21.9%) |
| MSFT | 30.1% | 40.0% | 38.3% | 34.6% | 24.6% | Clean (max day 14.9%) |
| NVDA | 65.9% | 77.3% | 71.2% | 58.3% | 127.3% | **WINDOW-CONTINGENT** (Nov 23 = 63.7% of variance) |
| TSLA | 34.3% | 49.4% | 50.3% | 47.3% | 62.4% | **WINDOW-CONTINGENT** (Nov 5 = 39.1%) |

\* Realized 20d from the STALE Dec 4 iv-inputs file, window Nov 5–Dec 3. **Nov 5 crash day still in this window** — the file window still starts Nov 5, so SPY/QQQ/TSLA remain contingent until the next pull confirms the drop-out; the earlier "drops out on the Dec 3 pull" correction is NOT yet confirmed in the data on hand (FACT + INFERENCE flagged).

**IV-vs-realized verdicts:**
- **AAPL — premium looks RICH (clean read):** Dec 11 ATM IV 25.6% vs trailing RV 19.2% (+6.4pp); Jan 15 IV 24.0% vs RV 19.2% (+4.8pp). (FACT comparison; "rich" = INFERENCE — IV is forward-looking, RV backward-looking, so this is a relative read, not a trade signal.)
- **MSFT — premium looks RICH (clean read), and notably elevated:** Dec 11 ATM IV 40.0% vs RV 24.6% (+15.4pp); Jan 15 IV 34.6% (+10.0pp). The +40% front-week print follows a −3.66% down day — IV repriced up on realized stress (FACT comparison; elevation cause = INFERENCE).
- **SPY / QQQ / NVDA / TSLA — NO CLEAN VERDICT: WINDOW-CONTINGENT.** IV sits below the jump-inflated RV in all four, but each RV is dominated by a single day. Any "IV cheap vs realized" claim built on these windows is **WINDOW-CONTINGENT**, not a clean verdict (FACT).
- **IV rank: UNVERIFIED.** No IV-history series is available from free sources (Yahoo carries no IV percentile history), so IV rank / percentile cannot be computed — never guessed.

**Term structure — the FOMC kink (FACT levels; interpretation = INFERENCE):** Dec 7 (2 DTE) IV is *lower* than Dec 11 (6 DTE) on every name (SPY 13.8% → 19.7%; NVDA 65.9% → 77.3%). The Dec 9 FOMC decision sits inside the Dec 11 expiry but outside the Dec 7 expiry — the front end is pricing the Dec 9 meeting, not the weekend. Dec 11 → Dec 18 → Jan 15 then slopes gently down (SPY 19.7% → 19.0% → 17.0%; NVDA 77.3% → 71.2% → 58.3%), the normal post-event decay shape. TSLA is the exception: roughly flat (49.4% → 50.3% → 47.3%), no event kink visible.
**Put skew:** Dec 7 ATM puts price above calls on SPY (14.6% vs 13.1%), QQQ (23.3% vs 21.5%), NVDA (67.8% vs 64.1%); roughly symmetric on AAPL, MSFT, TSLA — modest downside-protection bid on the indexes into Monday (FACT; "protection bid" = INFERENCE).
**Parity check:** put/call ATM IVs track closely at every expiry (largest gap ~1.5pp, SPY Dec 7) — no parity-violation signal; deterministic put-call parity is not contradicted by these marks (FACT).

**Earnings inside the window — NONE (FACT).** No watchlist name reports inside the Dec 7–18 option window, so **no binary-event premium-avoid flag** this week. Next prints per Yahoo quote calendar (estimated dates): MSFT Jan 27, TSLA Jan 27, AAPL Jan 28, NVDA Feb 24. The Jan 15 expiry also clears all four earnings.

**What would change this read:** next iv-inputs pull confirming Nov 5 has dropped out of the 20d window (expected Dec 3 pull / Dec 4 run per prior correction — not yet confirmed); a fresh IV-history source unlocking IV rank; the Dec 9 FOMC outcome repricing the Dec 11 kink.

Sources: `~/workspace/hedge-desk-research/nightly/2026-12-04-iv-inputs.json` (STALE-yesterday's-post-close, within 26h guard); live Yahoo v7 options chains via curl cookie+crumb (Sat Dec 5 ~13:35 PT; quotes = Fri Dec 4 close). Note: Python urllib got HTTP 401 on the same endpoints (TLS fingerprint); the curl chain returned 200 on all six symbols — recipe difference recorded, not a data gap.

---

## 4. Open Quant/AI Model Lab

**Coverage note (FACT):** Saturday — no new arXiv q-fin announcement; newest item still 2612.05905 (submitted 3 Dec, already #530). The Dec 4–5 submittedDate range returns 0; Friday submissions announce Mon 7 Dec, so the next run re-covers the Dec 4–6 window. Coverage control this run: no-filter top-25 + the full ml-quant Dec-4 issue (90 papers) + SSRN lists read at source. GitHub leg skipped per the run brief (no repo verification; code links noted NOT verified). 13 ml-quant retitles resolved to already-ledgered items — no duplicates created.

**Run max 60 — no TEST / INTEGRATE movement.** 27 new candidates (#541–#567), all scored with the repo module (`hedge_desk.research_intelligence.assess_source`, never hand-scored). 24 WATCH, 3 ARCHIVE. All findings below are **UNVERIFIED beyond the stated source** unless marked VERIFIED.

### Top candidates (decision-relevant)

| # | Candidate | Score / Disp. | Why it matters |
|---|---|---|---|
| 543 | **Bhatti — Contamination-Adjusted Sharpe Ratio (CASR)** — SSRN 7740484, released 2 Dec 2026 | **60 / WATCH** (run top) | Plug-and-play Sharpe haircut under worst-case contamination: removes 1.72 annualized Sharpe units at 5% daily contamination, no tuning parameters. Direct Build 1 material — a gate check computable from the desk's own purged-WF outputs, complementing DSR/PBO (#5/#22/#54). Abstract not read at source. |
| 544 | **Frongia/Crescenzi — Counting the Attempts** (reproducible protocol, frozen before execution) — SSRN 7687160, released 12 Nov 2026 | 57 / WATCH | Frozen-before-execution protocol for judging systematic strategies — process complement to Build 1; adoptable as standard work for any strategy reaching review. Title + listing only. |
| 554 | **Han — Self-Momentum: Portfolio Choice under Rolling Estimation** — SSRN, featured 4 Dec 2026 | 57 / WATCH | Rolling-window reestimation induces positive serial correlation that can **halve the Sharpe ratio**; horizon-consistent rules mostly outperform single-period ones. Direct warning against the desk's own rolling-window practice — second reason (after #504/#543) to freeze estimation windows. SSRN ID not verified this run. |
| 542 | **Liu/Xu — What Drives Crash Prediction?** (ML ablation, 253 microstructure features) — RePEc:vic:vicddp:2604, Oct 2026 | 54 / WATCH | 3,600+ OOS experiments on SP100 stocks; liquidity + information asymmetry drive mini-flash-crash prediction; **minutes, not milliseconds**, of prior information matter; VPIN the only significant cross-sectional determinant; 90-sec frequency best OOS AUC (min 0.869). Abstract read at source. Crash-risk regime input for the jump-dominated windows. |
| 558 | **GE — Co-Movement and Momentum Crashes** (3 pre-registered tests, 24 markets) — SSRN, featured 4 Dec 2026 | 54 / WATCH | Co-movement predicts weaker momentum by 0.23–0.26pp, but CIs are wide and **trading overlays do not reliably improve Sharpe ratios** — honest pre-registered null that tempers Build 3, same pattern as #531 (long-short TSMOM decay). |

### Rest of the new intake (all WATCH unless noted)

| # | Candidate | Score | One-line reason |
|---|---|---|---|
| 541 | Wang/Wang — Decision-Focused Covariance Hybrid — arXiv:2611.35766v1, 26 Nov 2026 | 51 | Structured + decision-focused covariance hybrid improves OOS Sharpe and conditioning; portfolio input, abstract read at source. |
| 545 | Anirudh — How Much of a Backtested Strategy's Profit Is Signal? — SSRN 7719778, 23 Nov 2026 | 54 | Robustness battery on a one-line momentum rule — mirror it on Build 3's TSMOM gate. |
| 546 | Bonaparte — When Rates Cannot Speak (Fed dot plot as focal point) — SSRN 7726941, 23 Nov 2026 | 48 | Desk 7 adjacent: dot-plot coordination bears on the Dec 9 read and the Kalshi/FedWatch gap. |
| 547 | Acosta — Sub-fill Fragmentation in Real-Time Futures Feeds — SSRN 7728562, 26 Nov 2026 | 45 | Futures-feed hygiene for event-driven reads. |
| 548 | Celik — Peer-Relative Cash Flows Predict Stock Returns — SSRN, 4 Dec 2026 | 45 | 5.61%/yr, Sharpe 0.92, Jul 2000–Dec 2025; persists in mega-caps. Value-lens factor input. |
| 549 | Detzel — Two Idiosyncratic Volatility Puzzles — SSRN, 4 Dec 2026 | 48 | Expected vs transitory IV: mispricing vs short-term reversal. Premium-desk screen. |
| 550 | Neupane — Taming the Tail: Regime-Adaptive Conformal VaR/ES — SSRN, 4 Dec 2026 | 54 | Joint VaR/ES calibration with per-regime adaptive pools; tail method for jump windows. |
| 551 | Tan — Evaluating LLMs in Portfolio Risk Analysis (QL-PRISM, 576 items) — SSRN, 4 Dec 2026 | 45 | Benchmark for LLM risk explanations; desk LLM-gate adjacent. |
| 552 | Acosta — Order-Flow Primitives from CME Tick Streams (38 primitives) — SSRN, 4 Dec 2026 | 48 | Candlesticks destroy >85% of LOB info — warning for any bar-based event read. |
| 553 | Liu — Mutual Fund Outflows, Dealer Intermediation, and Bond Risk Premia — SSRN, 4 Dec 2026 | 48 | Desk 7: dealer-intermediation channel behind HY OAS moves. |
| 555 | Catania/Rizzelli — Multivariate SV with General Leverage — SSRN, 4 Dec 2026 | 48 | Cross-market leverage/spillover measurement for the watchlist's correlated names. |
| 556 | Angarkhe — Variance Risk Premium in NIFTY Options — SSRN, 4 Dec 2026 | 48 | Overnight returns carry 42% of vol; premium sits in OTM wings — overnight-share correction transfers to SPX/QQQ VRP measurement. |
| 557 | Fu/Ai — The Long-Run Impact of Monetary Policy — SSRN, 4 Dec 2026 | 48 | FOMC windows: expansionary shocks raise expected long-run growth ~100bp; rejects long-run neutrality. Desk 7. |
| 560 | Zamani/Goyal — Crowded Carry (crowding does NOT predict carry crashes) — SSRN, 4 Dec 2026 | 48 | Crowding null tempers #529's mechanism: crowding may amplify a crash without predicting one. |
| 561 | Öner — Factor Zoo and the Replication Debate (small markets) — SSRN, 4 Dec 2026 | 45 | Power arithmetic behind the desk's PBO skepticism: hundreds of months to detect modest premiums. |
| 564 | Isik et al — AI Trading Agents and Price Discovery (lab) — SSRN, 4 Dec 2026 | 45 | AI-agent access crowds out fundamental-signal demand 15%, improves price discovery 20%. Agentic-market evidence for the LLM gate. |
| 565 | Li — LLM-Based Agents in Quantitative Finance (review) — SSRN, 4 Dec 2026 | 45 | Four-challenge governance checklist (evidence grounding, temporal validity, economic evaluation, human oversight) for desk LLM use. |
| 566 | Restoring Price Discovery / Reserve Demand / Standing Repo Facility — SSRN, 27 Nov 2026 list | 48 | Reserve demand, not a standing facility, governs repo stress; Fed assets 6.7→5.0T proposed. Bears on the SOFR-vs-EFFR spread. |
| 567 | Code-Paper Consistency in Economics and Finance — SSRN, 13 Nov 2026 list | 45 | Reproducibility audit; complements #504 and #447. Title only. |
| 559 | Sinagl — Who Bears Disaster Risk? — SSRN, 4 Dec 2026 | 42 / ARCHIVE | Macro history (22 countries since 1870; state absorbs crisis losses since 1980), no desk lane. |
| 562 | Unwala — The Informational Edge (KL-divergence taxonomy) — SSRN, 4 Dec 2026 | 39 / ARCHIVE | Theory only, no data, no desk lane. |
| 563 | Sen/Dasgupta — Adversarially Robust Portfolio Optimization — SSRN, 4 Dec 2026 | 42 / ARCHIVE | Portfolio lane, no desk transfer. |

### Movement — abstract verifications (this run)
- **#537 Bhatti — Long Memory and Crash Risk: VERIFIED.** SSRN abstract read at source (SSRN 7742959, 13pp, posted 3 Dec 2026). Detectability estimator on intraday S&P 500 prices, 2006–2026, placebo p ≤ 0.001; high memory triples the chance of a 3% loss over the following 15 days, surviving realized-vol/VIX/implied-correlation controls (OR 2.5; 4.4 OOS). **INFERENCE:** memory flags persistence once a decline is under way, not onset — put skew does NOT rise in the state; OOS max drawdown 16.7% → 13.8% cutting a risk-premia portfolio. UNVERIFIED flag lifted; full-paper read still pending (detectability-estimator definition, Nov 5/Nov 23 flag check).
- **#538 Muhle-Karbe et al — Benchmarking Deep Hedging: VERIFIED.** SSRN abstract read at source (SSRN 7737700, 62pp, posted 3 Dec 2026). Three-parameter no-trade-region family ≈ neural nets on Black-Scholes simulation; 8 rolling OOS years 2017–2024 on historical intraday SPX options; both beat practitioner delta hedging, but multiple-comparison-adjusted bootstrap supports improvement over delta in most settings and does **NOT** establish either fitted strategy beats the other. UNVERIFIED flag lifted; the honest OOS null stands as the desk-usable part.
- **#536 version correction:** arXiv API shows v2 (updated 25 Nov 2026); row had recorded v1 from the ml-quant mirror. Content change UNVERIFIED; stays WATCH.
- **Still UNVERIFIED:** #531 (Fang TSMOM) and #532 (Regime-EVT) SSRN abstracts — fetches timed out twice; direct-URL construction out of bounds this run.
- **Re-checks:** 25-item Dec cohort via arXiv API id_list — no version movement except #536 above.

### Ledger confirmation
All 27 new candidates appended as rows **#541–#567** in `~/workspace/hedge-desk-research/quant-lab-ledger.md`, with #537/#538 status cells updated to the verified abstracts and a 2026-12-05 jidoka entry appended. Verified on disk: **566 rows total — TEST 8 / WATCH 333 / INTEGRATE 12 / ARCHIVE 213**. Scorer outputs saved to `~/workspace/hedge-desk-research/quant-lab/scores-2026-12-05.json`. Nothing new re-proposes the Nov 27 builds; #543 (CASR) and #544 (Counting the Attempts) are additive Build 1 material, and #558 tempers Build 3 — all WATCH, none gated on a green-light. ~32 SSRN backlog items remain untriaged for later runs.

---

## 5. Weather / War / Logistics Futures Event desk

**As of Sat Dec 5, 2026, ~13:30 PT. All prints below are Dec 1–4 unless noted. No federal shutdown — CR funding runs through Dec 11; BLS/EIA/USDA all released on schedule (FACT).**

### Catalyst table — what printed

| Date (ET) | Catalyst | Print | vs expectation | Label |
|---|---|---|---|---|
| Tue Dec 1, 10:00 | JOLTS, Oct (BLS) | Openings 7.739m, rate 4.6%; hires 5.365m; quits 3.3m; layoffs 1.567m | Beat: consensus ~7.4–7.44m; +214k vs Sep 7.525m (+2.8%); highest since May 2024; 1.09 openings per unemployed worker | **FACT** |
| Tue Dec 1 | ISM Manufacturing PMI, Nov | 55.4 (Oct 55.5); employment 54.2 | ~in line | **FACT** |
| Tue Dec 1, ~12h closed-door | Huang House testimony (Foreign Affairs + China Select) | Admitted "serious mistakes"; denied giving sensitive info to Alice Huang / that Megaspeed diverted chips "to the best of my knowledge"; lawmakers of both parties unconvinced; Chair Mast cited "willful blindness"; transcript not yet published as of Dec 1 evening | — | **FACT** (testimony); lawmakers' characterisations are reported accounts, transcript pending |
| Wed Dec 2, 10:30 | EIA Weekly Petroleum Status, wk ended Nov 27 | Commercial crude **+3.29m bbl to 422.2m**; Cushing −0.59m to 25.0m; gasoline +1.14m to 218.8m; distillate +1.19m to 106.8m; SPR **−3.01m to 270.5m**; production **14.088m b/d, 6th straight weekly record** (+23k b/d); refinery utilisation 97.8% | Crude build ~9× the ~+0.36m poll expectation; gasoline/distillate builds below poll (+2.2m / +1.6m) | **FACT** |
| Wed Dec 2, 08:15 | ADP private payrolls, Nov | +76k (Oct revised 86k → 67k) | Slightly below ~80k consensus | **FACT** |
| Thu Dec 3, 08:30 | Initial jobless claims, wk ended Nov 28 | **181k** (−10k vs revised 191k); 4-wk avg 194k; continuing claims 1.730m (+44k) | Well below ~192–195k consensus; **lowest since week ended May 24, 1969 (180k)** | **FACT** — with Thanksgiving seasonal-adjustment caveat (Jefferies: "good, but difficult to trust") |
| Thu Dec 3, 10:00 | ISM Services PMI, Nov | **55.8** (Oct 54.5), 9-mo high; business activity 59.4; new orders fastest since late 2021; **employment 48.9 — back in contraction**; prices paid >60 for 24th straight month | Beat ~54.5 consensus | **FACT** |
| Thu Dec 3, 10:00+ | Huang Senate Banking hearing (public, 3h+) | First public admission: "Regretfully, I do believe that computers are being smuggled with our chips in it"; still maintains Megaspeed did not divert; bipartisan grilling; senators floated board investigation; committee voted to subpoena Commerce Sec. Lutnick if he fails to appear Dec 17 | — | **FACT** |
| Thu Dec 3 (late) | WSJ: OpenAI revenue stalled | Annualised revenue ~$50bn at end-Nov, flat vs two months earlier, **~20% below its own Q4 target**, vs ~$750bn of compute commitments (~15× revenue pace) | — | **FACT** (WSJ report) |
| Fri Dec 4, 08:30 | Employment Situation, Nov (BLS) | **Nonfarm −6k** (essentially unchanged); unemployment **4.0%** (Oct 4.1%); participation 61.8%; AHE +0.2% m/m, +3.0% y/y; private +6k; leisure/hospitality −31k; healthcare +17k, manufacturing +13k | Missed ~+85–90k consensus by ~91–96k; **two-month net revision −78k** (Oct 165k→144k; Sep 60k→3k) | **FACT** |
| Fri Dec 4, 10:00 | Michigan sentiment, Dec prelim (U-M) | **55.7** (Nov final 51.5), +8.2%, 10-mo high; expectations 58.8 (+11.2%); current conditions 50.8 (+2.8%); 1-yr inflation exp. 3.5% (was 3.7%); 5-yr 3.2% (was 3.3%) | Beat ~52.5–53.4 consensus | **FACT** |
| Fri Dec 4 (after close) | Nvidia Form 12b-25 — late 10-Q | Q3 FY27 10-Q (quarter ended Oct 25) **will miss Dec 4 deadline**; disclosed **material weaknesses in internal control over financial reporting** — "senior management failed to set an appropriate tone at the top"; prior management/PwC ICFR conclusions "should no longer be relied upon"; **no restatement** — prior financial statements not misstated; intends to file within 5-day extension, **deadline Wed Dec 9**; board probe (since Nov 8) also covers ex-EVP Ajay Puri / Super Micro link; re-evaluating certain Taiwan shipments of controlled products | — | **FACT** (SEC filing) |

**Correction to the prior brief's expectation:** JOLTS printed **Dec 1**, not Dec 2 as flagged in the Nov 27 package. The Dec 2 print that mattered was EIA + ADP.

### Futures / market read — what the curves appear to be pricing

- **Equities — Friday was an AI-led air pocket, not a broad rout.** S&P 500 closed **7,297.07, −1.47%** on the day (−108.91 pts) yet **flat on the week (−0.01%)**; Nasdaq −2.37% Fri, +0.24% wk; Dow −0.77% Fri, −0.03% wk. Dec E-mini S&P (ESZ6) settled **7,300.25, −1.55%** (−115.25 vs Thu 7,415.50; recomputed −1.55% ✓). Two-thirds of S&P members rose Friday — the selloff was concentrated in AI names. **INFERENCE:** futures are pricing an AI-governance/revenue scare layered on a hike, not a growth collapse — the week netted to zero.
- **NVDA — the week's dominant single-name catalyst.** **−7.81% Fri to $138.81** (−0.8% Thu on the Senate hearing). **INFERENCE:** the 12b-25 converts a governance story into a financial-reporting credibility story — the Dec 9 filing deadline is now a hard binary for the name and, given NVDA's index weight, for QQQ.
- **Rates — the Dec 9 hike survived the payrolls miss.** CME FedWatch Fri: **94.6% for +25bp Dec 9** (to 4.00–4.25%); 50bp tail cut to ~5.4% from 7.5%; Jan-hike odds ~67% (Barron's). 10Y ~5.02% Fri (−5.4bp on the day). **INFERENCE:** sticky inflation is outweighing the soft payrolls print in Fed pricing — the market is pricing the hike as done and debating January, not December.
- **Crude — supply beat geopolitics, two days running.** WTI Jan-27 settled **$84.36 Fri Dec 3, −$2.63 (−3.02% recomputed ✓)**; Brent Feb-27 **$92.94, −$2.39 (−2.51% ✓)**. The Dec 2 Hormuz rally (+~$4 Tue, +~1.4% Wed) fully reversed on the EIA build + record output. Full crude term-structure shape (contango/backwardation beyond front month) **UNVERIFIED** — not pulled this run; do not infer curve shape from front-month settles alone.
- **Hormuz — verified strike vs unverified mine claims.** UKMTO Warning 229-26 **verified** a projectile strike on LNG tanker **GLASGOW** outbound through Hormuz Dec 2 (crew safe); India's shipping minister also named crude tanker MT Leader hit by a drone Dec 1. IRGC claims of 3+3 tankers striking mines Dec 1/Dec 4 (Fri) name **no ships, flags, or owners**; a U.S. official told ABC the Tuesday claims were false; Reuters/AP could not verify. JMIC counts 17 tankers struck Nov 1–29, 203 incidents since Mar 1; Gulf exports still >80% of pre-war levels in Nov (Reuters). **FACT** on UKMTO/JMIC; **UNVERIFIED** on the IRGC mine claims. **INFERENCE:** the market is discounting Hormuz headlines while flows continue — a verified closure or named-vessel loss would reprice fast; that is the tail to watch, not the daily claim count.

### Standing items — refresh / no change

- **Section 301 (Nov 25):** no new action this week. Proposed tariffs stand: EU/Japan/Korea/Switzerland/Taiwan up to 15%; SE Asia up to 18%; Singapore/China up to 20%; India up to 25%; Vietnam up to 35%; fallback rates up to 40% (China) if consultations fail. **Written comments due Jan 5, 2027; hearings from Jan 25, 2027.** Brazil-modification hearing requests due **Mon Dec 7**; comments Dec 30. These are *proposed*, not payable duties. **FACT** (USTR via Morgan Lewis / Foley, Nov 25–30).
- **NVDA BIS / SE-Asia halt:** no fresh confirmation this week that the Dell/Supermicro halt to Malaysia, Singapore, Thailand, Indonesia is temporary or permanent — remains **UNVERIFIED**. The 90-day licensing window runs to ~Feb 17. Note the Dec 4 filing adds a *separate* Taiwan-shipment re-evaluation — do not conflate the two.
- **S&P NVDA CreditWatch Negative:** placed Nov 25 (AA, decision within 90 days, likely at most one notch to AA-). No resolution this week; the Dec 1–4 testimony and Dec 4 filing are new inputs to that review. **FACT** on the placement; **SPECULATION** on the outcome.

### Pending — dated watchlist

| When | Event | Why it matters |
|---|---|---|
| Mon Dec 7 | Brazil Section 301 hearing requests due | First live tariff-calendar deadline |
| Tue Dec 8 | Oct trade deficit; Q3 productivity (revised); Lululemon earnings | — |
| **Wed Dec 9** | **FOMC decision + projections; NVDA 10-Q extended deadline; Broadcom + Adobe after close; EIA weekly 10:30 ET; classified House Intel hearing on Nvidia (reported)** | The week's pile-up — hike is ~95% priced, so the statement/projections and the NVDA filing are the live wires |
| Thu Dec 10, 08:30 | **November CPI** (BLS) | Tests the "sticky inflation justifies hikes" leg |
| Thu Dec 10, 12:00 | **WASDE + Crop Production** (USDA) | Nov WASDE cut corn yield to 179.6 bu/acre (from 181.2); Dec print is the last of 2026 |
| Fri Dec 18 | Michigan Dec final | Revision risk to the 55.7 prelim |
| Wed Dec 17 | Commerce Sec. Lutnick before Senate Banking (subpoena vote taken Dec 3) | Export-control oversight escalation |
| ~Feb 17, 2027 | BIS 90-day licensing window ends | NVDA SE-Asia shipment question resolves |

### Desk verdict

**Thesis:** The week delivered a clean macro-vs-micro split — hard labour data screamed tight (JOLTS 2.5-yr high, claims at a 57-yr low) while the establishment survey said hiring stalled (−6k payrolls, −78k revisions), and the market chose to believe the inflation/hike leg over the jobs leg.
**Evidence:** Fed hike pricing barely moved (94.6%); equities ended the week flat despite a −1.5% Friday; crude fell 3% into a Hormuz headline storm because U.S. supply (record 14.088m b/d) dominated.
**What would change it:** a Dec 9 FOMC that pauses or signals no January hike; a hot Nov CPI Dec 10; NVDA missing its Dec 9 filing deadline (escalates from controls failure to delisting-risk territory — **SPECULATION** on consequences, filing deadline itself is **FACT**); or a verified Hormuz closure/named-vessel loss that actually cuts flows below the >80% level.
**Watchlist relevance:** NVDA is the only watchlist name with a direct catalyst (governance + filing + export controls, all live); SPY/QQQ carry the AI-beta; AAPL/MSFT/TSLA have no fresh futures-relevant catalyst this week — one line each, nothing material.

Sources (as-of Sat Dec 5, 13:30 PT): BLS JOLTS USDL-26-1744 (bls.gov); BLS Employment Situation Nov 2026 (econoday/kitco/reuters); DOL weekly claims USDL 26-1749-NAT; EIA Weekly Petroleum Status Report wk ended Nov 27 (hydrocarbonprocessing.com, getarcresearch.com); U-M Surveys of Consumers Dec prelim (advisorperspectives.com); ISM Services / ADP (ftportfolios.com); Huang House Dec 1 (lemonde.fr) and Senate Dec 3 (barchart.com, usatoday.com); Nvidia 12b-25 Dec 4 (wsj.com, fool.com); Friday close / Fed pricing (bbntimes.com, ndhorizon.com); Hormuz (oilprice.com, kitco.com); Section 301 (morganlewis.com, foley.com); WASDE schedule (usda.gov); S&P NVDA CreditWatch (tikr.com).

---

## 6. Box / Parity Observer

**As of Sat Dec 5, 2026, ~13:30 PT.**

### Index methodology / reconstitution — material this week

- **S&P 500 quarterly rebalance announced Dec 4, 2026 (FACT):** S&P Dow Jones Indices will add **Cheniere Energy (LNG)** and **Roivant Sciences (ROIV)** to the S&P 500 and remove **Alexandria Real Estate Equities (ARE)** and **Mosaic (MOS)**, effective prior to the open **Mon Dec 21, 2026**, to coincide with the quarterly rebalance. Source: S&P DJI via PR Newswire, Dec 4, 2026.
- **Anthropic (ANT) to join the Nasdaq-100 (FACT):** Nasdaq announced Dec 3, 2026 that Anthropic, PBC will become a Nasdaq-100 component as part of the annual December reconstitution, effective prior to the open **Mon Dec 21, 2026**, under the index methodology's Fast Entry provisions for newly listed companies. Full reconstitution results (all other adds/removes) announced after the close **Fri Dec 11, 2026**. Source: Nasdaq press release, Dec 3, 2026 (GlobeNewswire).
- **S&P U.S. Style Indices methodology overhaul takes effect Dec 21 (FACT):** S&P DJI confirmed Oct 23, 2026 that 12-month price momentum is removed entirely from the Growth Score and value factors are broadened to capture intangible-heavy companies, implemented with the December 2026 annual reconstitution (effective Dec 21). S&P's consultation backtest: a stock's momentum rank loses over half its correlation with its actual rank over six months (93% → 47%). No watchlist name is directly reclassified — the effect is on style-index baskets (>$200B ETF assets track them), not on SPY/QQQ membership. Source: S&P DJI consultation results via NextFin.
- **Watchlist impact (INFERENCE):** No watchlist name is added to or removed from the S&P 500 or Nasdaq-100 in these announcements. QQQ composition changes via Anthropic's NDX entry; the Dec 18 quarterly expiry / rebalance reference close and Dec 21 effective date are the flow dates to watch. J.P. Morgan estimates ~$83B notional trading from this year's NDX reconstitution, with ≥5 adds/deletes — the Anthropic flow is the largest single magnet (FACT per Reuters, Dec 1). Any other NDX adds/removes before Dec 11 are **SPECULATION** until Nasdaq publishes them.
- **Russell reconstitution (FACT):** FTSE Russell December reconstitution effective after the close Fri Dec 11, 2026 (second semi-annual event; first December reconstitution in 30+ years). Source: FTSE Russell via CME Elite Group.

### Parity / box-spread analysis — one published measurement, no live violation

- **SPX box-spread financing measured Nov 12, 2026 (FACT, data as of Nov 12 — ~3 weeks old, not this week):** A full-chain scan of 31,016 SPX contracts from CBOE's free delayed feed, using a put-call-parity regression across liquid strikes (R² ≥ 0.995 gate) to defeat delayed-quote noise, found box-spread implied financing of **3.86% at the short end** and **5.16% at 435 days**, vs ~5.39% for the first tier of Interactive Brokers' margin schedule. Naive per-box math on the delayed feed printed impossible rates (−95.66% to +186% APR) — a data-quality artifact, not a parity violation. Source: Solvinc blog.
- **No new published put-call parity violation in SPY/QQQ or watchlist names this week (FACT — absence after search):** No fresh parity-violation analysis for the watchlist surfaced in the last ~7 days. The Shin (2026) arXiv papers on the SPX/RUT "carry gap" (median ~37bp annualized wedge between option-implied and OIS discount factors) are from May 2026, not new — parity residuals vs traded futures remain tightly compressed; the wedge is an implementation/funding cost, not a tradable price-space violation. Crypto PCP scans (OptionsLab) are not watchlist-relevant.
- **Parity check (INFERENCE):** The box market prices SPX financing a hair below broker margin at the long end and well below it at the short end — consistent with parity holding and boxes functioning as synthetic zero-coupon financing, not with an exploitable violation. Deterministic parity outranks any model read; nothing here contradicts it.

**Bottom line:** Material items: (1) S&P 500 adds LNG/ROIV, drops ARE/MOS, effective Dec 21; (2) Anthropic joins the Nasdaq-100 Dec 21 via Fast Entry, full NDX list Dec 11 — QQQ composition and Dec 18/21 rebalance flows are the watch items; (3) S&P style methodology drops momentum from growth scoring Dec 21. No parity violation in watchlist names; SPX box financing (Nov 12 data) 3.86% short / 5.16% long vs ~5.39% broker margin — parity intact.

Sources: prnewswire.com (S&P DJI release 20261204NY13024); globenewswire.com (Nasdaq Anthropic release); nextfin.ai (S&P style consultation); reuters.com (J.P. Morgan NDX estimate, Dec 1); cmelitegroup.com (Russell reconstitution); blog.solvinc.io (SPX box-spread financing).

---

## 7. Bonds & Rates desk (Desk 7)

**Run:** Sat Dec 5, 2026, 13:30 PT. Research and input only — no git, no PRs, no code changes. Paper-only. Question in one sentence: does anything since yesterday's payrolls/Michigan prints move the Dec 9 25bp hike call?

**Short answer: no.** Saturday — no new data releases, no new indicator prints. Tally unchanged at **4 HIKE / 1 CUT / 5 NEUTRAL**. The Dec 9 25bp hike call HOLDS. The one thing that moved overnight: January odds eased (Kalshi Jan 25bp 57%, down from 62% on Dec 3) — payrolls moved January, not December.

### 7.1 Rates table (FACT — repo module + independent FRED re-pull, this session)

Module run: `cd ~/workspace/github/hedge-desk && python3 -c "from hedge_desk import rates_desk; ..."` — mode **REAL_FRED_RATES**, `as_of` 2026-12-05, schema `hedge-desk-rates-desk-1.0.0`. **Sentry status:** W48 F1–F9 remain **OPEN** per the W49 audit (Nov 23–29) — still unaddressed since Nov 18, and honored: the module's `fed_funds_change_over_window` and `curve_slope` fields are **not** cited as standalone facts. Instead the two FRED levels are reported and the spread is computed from them; DFF vs EFFR are cross-checked in-session (F7). Independent direct FRED re-pull via `rates_desk.fred_series_rows` returned **identical** DFF/DGS2/DGS10/SOFR/EFFR/OBFR/HY-OAS values. FRED daily-series observations end **Dec 3** — Friday Dec 4 observations are not yet posted for DFF/DGS2/DGS10/SOFR/EFFR/OBFR (T5YIE/T10YIE are the exception: Dec 4 values are in).

| Read | Value | As-of | Change |
|---|---|---|---|
| EFFR (DFF) | **3.89%** | Dec 3, 2026 (FRED) | Flat vs Dec 1–2 (3.89%); target range unchanged 3.75–4.00% |
| 2Y (DGS2) | **4.86%** | Dec 3, 2026 (FRED) | Flat vs Dec 2 (4.86%) |
| 10Y (DGS10) | **5.08%** | Dec 3, 2026 (FRED) | +1bp vs Dec 2 (5.07%); above 5.00% a third straight close |
| 2s10s slope | **+22bp** (5.08 − 4.86, computed from the two FRED levels) | Dec 3, 2026 | Widened 1bp from +21bp (Dec 2); upward-sloping |
| SOFR | **3.93%** | Dec 3, 2026 (FRED) | −6bp vs Dec 2 (3.99%) |
| EFFR (funding leg) | 3.89% | Dec 3, 2026 (FRED) | Flat; DFF = EFFR at 3.89% — the two measures of the same rate agree (F7 cross-check) |
| OBFR | 3.88% | Dec 3, 2026 (FRED) | — |
| SOFR − EFFR funding spread | **+4bp** | Dec 3, 2026 | Narrowed 6bp from +10bp (Dec 2); no funding stress |
| Policy move over window | NO_CHANGE | Oct 5 → Dec 3 | DFF/EFFR cross-check AGREE (0.00pp difference) |

**Module fields NOT cited:** `fed_funds_change_over_window` ("0.01", unsigned, no baseline date/level — F1) and `curve_slope` ("0.0275", unit-ambiguous per-year slope — F3; it equals 22bp ÷ 8yr, not the spread). The +22bp spread above is arithmetic on the two FRED levels, not a module field. `spread_10y_2y_points` ("22.00") is basis points mislabeled "points" (F3) — not cited by name.

**Record correction:** the Dec 4 file recorded the module schema as `hedge-desk-rates-desk-1.1.0`; the source hardcodes `1.0.0` (rates_desk.py:378) and today's run reports 1.0.0. The Dec 4 "1.1.0" was a misrecord. Values are unaffected — the independent re-pull is identical.

**Yahoo cross-check (v8 chart, pulled this session):** ^TNX closes Nov 30 4.923% → Dec 1 5.054% → Dec 2 5.076% → Dec 3 5.076% → **Dec 4 close 5.022%**. ^FVX (5Y — never labeled 2Y) Dec 3 4.923%, **Dec 4 close 4.859%**. Friday's bond rally after the payrolls print: the 10Y fell 5.4bp on the day. FRED DGS10 Dec 4 is not yet posted, so the 5.022% is a Yahoo read, labeled as such — not a FRED level.

### 7.2 Core-indicator table (FACT — Dec 4 prints carried; only breakevens and HY OAS have Dec 4/Dec 3 updates)

No new indicator releases on a Saturday. Every line below is the Dec 4 read unless a newer FRED observation is noted. Tally unchanged: **4 HIKE / 1 CUT / 5 NEUTRAL** (was 5/0/5 on Dec 3).

| Indicator | Trigger rule | Today's read | Verdict | Change vs Dec 4 |
|---|---|---|---|---|
| Core PCE (PCEPILFE, BEA via FRED) | HIKE if y/y > 2.5% or m/m > +0.25%; CUT if y/y < 2.2% | **y/y +3.26%, m/m +0.29%** (131.312, Oct 2026; BEA rel. Nov 25) | **HIKE** | None — next PCE print is after the decision |
| Breakevens (T5YIE / T10YIE, FRED) | HIKE if > 2.75%; CUT if < 1.75%; NEUTRAL 2.0–2.5% | **2.12% / 2.11%** (Dec 4 — new FRED obs this session, down from 2.15/2.13 Dec 3) | **NEUTRAL** | Eased 2–3bp; verdict unchanged |
| Michigan expectations (MICH, U-M) | HIKE if yr-ahead > 3.5%; CUT if < 2.5% | **3.5% yr-ahead, Dec prelim** (Nov final 3.7%, Oct 4.7%; rel. Dec 4) | **NEUTRAL** | None — at tripwire, not above it; Dec 18 final is the re-check |
| Payrolls, 3-mo avg (PAYEMS, BLS via FRED) | HIKE if > +150k; CUT if < +50k | **+47k** (Nov −6k, Oct +144k rev., Sep +3k rev.; −78k combined revisions; BLS USDL-26-1747, rel. Dec 4) | **CUT** | None — first CUT in the tally; unemployment 4.0% in the same report |
| Initial claims, 4-wk avg (ICSA, DOL via FRED) | CUT if > 300k; NEUTRAL < 250k | **194,000** (w/e Nov 28: 181k; DOL rel. Dec 3) | **NEUTRAL** | None — weekly 181k is a 57-year low |
| Job openings (JTSJOL, BLS via FRED) | HIKE if 3-mo change positive; CUT if −500k over 3 mo | **7,739k, Oct 2026** (Jul 7,335k → Oct +404k; BLS USDL-26-1744, rel. Dec 1) | **HIKE** | None — highest since May 2024; openings/unemployed 1.09 |
| Real GDP (GDPC1, BEA via FRED) | HIKE if > 2.5% ann.; CUT if < 1.0% | **Q3 +4.3% annualized, 2nd estimate** (BEA, rel. Nov 25; revised up from 3.4% advance) | **HIKE** | None |
| Housing starts (HOUST, Census via FRED) | CUT if −5% over 3 mo; HIKE if rising through high rates | **1,309k, Oct** (Jul 1,369k → Oct −4.4%; Sep 1,191k) | **NEUTRAL** | None — inside the −5% tripwire by 0.6pp |
| HY OAS (BAMLH0A0HYM2, ICE BofA via FRED) | CUT if > 5.00%; NEUTRAL < 4.00% | **3.48%** (Dec 3) | **NEUTRAL** | None — tightened from 3.77% (Nov 12); no credit stress |
| FOMC vote & guidance (federalreserve.gov) | HIKE if dissents favor tightening / hawkish language; CUT if reverse | Oct 28: held 3.75–4.00%, **10–2, Cook + Hammack dissenting for +25bp**; statement: "Inflation remains elevated." Nov 18 minutes released, market read hawkish | **HIKE** | None — blackout in effect since Nov 28; no new speakers before the decision |

### Broker POV per line (INFERENCE from the FACTs above — what each read does to the discount-rate input and the margin of safety)
- **Core PCE (HIKE):** Unchanged and still fires both tripwires. Anchor the discount rate to the higher regime; the Oct print is the last PCE before the decision and gives the Committee no cover to hold on inflation grounds.
- **Breakevens (NEUTRAL):** 2.12%/2.11% and easing — the bond market is not pricing a credibility crisis, and Friday's rally pushed them a touch lower. Room for 25bp, not a forced 50bp. Tripwire is a break above 2.75%.
- **Michigan (NEUTRAL, boundary):** The household-expectations leg no longer fires. The credibility gap vs breakevens (3.5% vs 2.11%) persists but narrowed. Do not average the two series; do not call 3.5% a HIKE read — the rule requires strictly above. Dec 18 final is the re-check.
- **Payrolls (CUT):** Apply the rule as written: +47k is below the +50k tripwire, and the revisions (−78k) did as much damage as November itself. This is the evidence a hold argument would cite, and why the call stays 25bp, not 50bp. Counterweight, stated plainly: unemployment 4.0% and claims at a 57-year low — hiring stalled, layoffs absent. The CUT is about the flow, not the stock.
- **Claims (NEUTRAL):** 181k weekly / 194k 4-wk average, 106k below the CUT tripwire. The fastest labor signal says no deterioration and directly tempers the payrolls CUT.
- **JOLTS (HIKE):** 7,739k openings, +404k over 3 months — demand has not rolled over. Rules out the "labor is cracking" case for a hold on the demand side. Hires flat while openings rise is the tension to watch.
- **Real GDP (HIKE):** +4.3% removes the "restraint is biting" objection. Growth is the backdrop, not the trigger.
- **Housing starts (NEUTRAL):** −4.4% Jul→Oct sits inside the −5% tripwire by 0.6pp. The rate-sensitive sector is soft but no longer firing CUT.
- **HY OAS (NEUTRAL):** 3.48% and tightening — the market is neither doing the Fed's tightening work nor forcing an easing response. Watch is a break above 5.00%.
- **FOMC vote & guidance (HIKE):** Weight the vote above any single print: two dissents for an immediate hike plus "Inflation remains elevated" is the Committee stating its lean, and the Nov 18 minutes confirmed it. The Dec 4 labor prints arrive inside the blackout — no speaker can walk them back before Dec 9.

### 7.3 Market pricing vs the indicator read (FACT — Kalshi snapshots + FedWatch secondhand, this session)

- **Kalshi, December** (event `KXFEDDECISION-26DEC`; trade API unreachable again this session — empty response, same as Dec 4 — so snapshot/page reads only): **25bp hike 96.5%** (predictionmarketspicks mid-book, Dec 5 13:00 PT; Kalshi 96.5%, Polymarket 96.5%, fed-funds futures 98.6%), **hold ~2–3%, hike >25bp ~1.5–2%**, total hike ~98–99%. Corroborating Dec 5 snapshots: kalshiview 96% (08:02 PT), predictionsmarket 96¢ bid/ask 96/97 (08:45 PT), predictsites 97% live. Vs the Dec 4 direct page read (25bp 95%, total hike 97%): **firmed ~1.5pp** after the payrolls print settled in. The payrolls print shaved the 50bp tail (5% → ~2%), not the base case.
- **CME FedWatch** (secondhand — no public text API; sources conflict on the tail): CME's own Dec 4 video: **25bp 94.6% / 50bp 5.4%** (15:00 UTC Dec 4, post-payrolls). Dec 5 reads: Fool **95.6% / 4.4%**; TradingKey 96.6% / 3.4%; Barchart 91.5% / 8.5% (appears to be a pre-payrolls vintage). Lead: **~95.6%** (Fool, Dec 5), range 91.5–96.6% across secondhand sources. Hold ~0% everywhere. Direction and size agree with Kalshi; the tail is the disagreement, and every source agrees the tail is small.
- **Kalshi, January** (re-pulled this session — closes the Dec 4 UNVERIFIED): **25bp 57¢** (predictionsmarket, Dec 5 17:00 UTC / 09:00 PT; bid/ask 56/57), **hold 41¢, hike >25bp 3¢**, total hike ~60%. Vs Dec 3 (25bp $0.62, total hike $0.65): **25bp −5pp, total hike −5pp**. Corroborating: defirate 57% (Dec 5 12:49 PT), prediction.com Kalshi 56.5¢ / Polymarket 53.5%. **The payrolls print moved January, not December** — the market read the weak hiring flow as a reason to doubt a second hike, not the first.
- **Agreement/disagreement:** Markets and indicators agree on direction (25bp hike) and size (50bp tail ~2–5%). The disagreement is inside the indicator set: the labor flow (payrolls CUT) dissents from the price anchor (core PCE HIKE) and the demand read (JOLTS HIKE), while the fastest labor signal (claims NEUTRAL, 57-year low) sides against the payrolls CUT. The tally weakened 5/0/5 → 4/1/5 on Dec 4 and held there today; market pricing firmed slightly (Kalshi 95% → 96.5%). The market is pricing the vote and the PCE anchor, not the payrolls flow — except in January, where it is pricing the payrolls flow.

### 7.4 Verdict

- **Thesis:** The Dec 9 **25bp hike call HOLDS**, unchanged from Dec 4. No new data today (Saturday); the two Dec 4 flips (payrolls → CUT, Michigan → NEUTRAL) are fully digested and the market firmed, not wavered: Kalshi 25bp 96.5%, FedWatch ~95.6%. The pillars are untouched: core PCE still fires both tripwires (+3.26% y/y, +0.29% m/m) and the Committee has stated its lean (10–2 vote, two hike dissents, hawkish minutes). January is the live question now — 25bp at 57%, a coin flip with a downward drift after payrolls.
- **Evidence:** tally 4 HIKE / 1 CUT / 5 NEUTRAL (unchanged today); payrolls 3-mo avg +47k < +50k tripwire with −78k combined revisions; Michigan Dec prelim 3.5% exactly at the >3.5% tripwire; JOLTS 7,739k (+404k/3mo) and claims 181k/194k say the labor market is stalled, not cracking; 10Y 5.08% (FRED Dec 3) / 5.022% (Yahoo Dec 4 close), 2s10s +22bp, SOFR–EFFR +4bp — no funding stress; Kalshi 25bp 96.5%, FedWatch 25bp ~95.6%; January 25bp 57%, down 5pp from Dec 3.
- **What would change it:** (1) The Dec 9 decision itself — decided Wednesday 2:00 PM ET, with a new dot plot and press conference. (2) A Dec 18 Michigan final at 3.6%+ would restore the HIKE read retroactively — moot for December, live for January. (3) Nov CPI Dec 10 (after the decision) and Nov PCE later in Dec move January odds, not December's. (4) Any claims 4-wk average above 300k would flip the fast labor signal to CUT and put the January path in doubt — currently 106k away. (5) A January 25bp read falling below ~50% would mark the market abandoning the second hike — currently 57% and drifting down.

### 7.5 Graham lens (arithmetic, not opinion)

- 10Y 5.08% (FRED Dec 3; Yahoo ^TNX Dec 4 close 5.022%). At assumed perpetual growth g = 3.00%, the Gordon multiple 1 ÷ (r − g): **48.08x at 5.08%** vs 50.51x at the 4.98% Nov-10 anchor in the desk7 doc — **−4.8%** on the multiple. On Friday's Yahoo close (5.022%) the multiple is **49.46x** — the −5.4bp payrolls-day rally restored ~1.4x. Earnings power did not change on any data in this session's pulls.
- Duration ≈ 8 puts Friday's −5.4bp move at about **+0.43%** on a 10-year position (approximation; ignores convexity).
- The margin of safety is thinner at the same prices: any intrinsic-value estimate carried at the old 4.98% anchor overstates value by ~5% on this sensitivity. Re-anchor to 5.08% (FRED) / 5.02% (Friday close).
- Earnings-yield vs bond-yield spread: UNVERIFIED (bond side verified; earnings side unverified from any primary source this session). No live spread is asserted.
- The defensive read: the bond side pays ~5% on a contractual claim, so equity risk must be compensated from price — a wider required discount, not a chase for yield.

### 7.6 Items NOT verified this run (stated plainly)

- FRED Dec 4 observations for DFF/DGS2/DGS10/SOFR/EFFR/OBFR/HY OAS — not yet posted at run time; Dec 3 is the latest. Yahoo ^TNX Dec 4 close (5.022%) is the Friday market read, labeled as Yahoo, not FRED.
- Kalshi trade API unreachable again (empty response this session, same as Dec 4) — December and January Kalshi reads are snapshot/page reads, not direct API.
- FedWatch 50bp tail: 4.4% (Fool, Dec 5) vs 3.4% (TradingKey) vs 8.5% (Barchart, pre-payrolls vintage) — secondhand conflict, lead figure stated.
- Michigan Dec prelim unrounded value (published 3.5% to one decimal; the HIKE/NEUTRAL call turns on the second decimal — final due Dec 18).
- FRED MICH series lags U-M by ~2 months (latest FRED obs Oct 4.7%) — all Michigan reads above are U-M release values, not FRED.
- November CPI (Dec 10) and November PCE — not yet released; no figures asserted.
- Sentry W48 F1–F9: still OPEN (W49 audit). Module `fed_funds_change_over_window` and `curve_slope` not cited; spread computed from FRED levels; DFF/EFFR cross-checked in-session.

Sources (pulled/checked this session, Sat Dec 5, 2026, ~13:30–14:00 PT): repo module `hedge_desk.rates_desk.rates_environment()` (REAL_FRED_RATES, as_of 2026-12-05, schema 1.0.0); direct FRED re-pull `hedge_desk.rates_desk.fred_series_rows` (identical to module on all series); Yahoo v8 chart ^TNX, ^FVX (Dec 4 closes 5.022% / 4.859%); `~/workspace/hedge-desk-research/sentry/2026-W48.md` (F1–F9, CONDITIONAL KEEP) and `2026-W49.md` (F1–F9 OPEN); `~/workspace/hedge-desk-research/desk7-core-indicators.md` (updated Dec 4: tally 4/1/5); full Dec 4 section at `~/workspace/goals/hedge-desk-daily-research/hidden_files/desk7-rates-2026-12-04.md`; Kalshi Dec (predictionmarketspicks, kalshiview, predictionsmarket, predictsites); Kalshi Jan (predictionsmarket, defirate, prediction.com); CME FedWatch (CME video Dec 4, Fool, TradingKey, Barchart). Desk 7 full section also saved to `~/workspace/goals/hedge-desk-daily-research/hidden_files/desk7-rates-2026-12-05.md`.

**Desk 7 status: RAN CLEAN.** No desk failure. Module ran REAL_FRED_RATES; all 10 indicators scored (Dec 4 prints carried, breakevens/HY OAS refreshed); tally unchanged 4/1/5; Dec 9 25bp call holds. New this session: January 25bp re-pulled at 57% (down 5pp from Dec 3) — payrolls moved January, not December.

---

## Cross-desk reconciliation notes

- **NVDA −7.81% Friday** is corroborated across desks (Futures, Premium closes, Dividend closes): $138.81 close, −38.7% from Oct 6 high $243.37. The 12b-25 (Futures) is the new fact behind the move; the Premium desk's NVDA IV (Dec 11 ATM 77.3%) and the WINDOW-CONTINGENT RV (127.3%, Nov 23 = 63.7% of variance) mean no clean cheap/rich verdict on the name.
- **Payrolls vs claims split** appears in both Futures and Desk 7 with identical figures (−6k, −78k revisions, 181k claims, 4-wk avg 194k). Both desks agree: hiring stalled, layoffs absent; the CUT is about the flow, not the stock.
- **Michigan:** Futures reports sentiment 55.7 (Dec prelim); Desk 7 reports yr-ahead inflation expectations 3.5% (same release, Dec 4). Different series from one release — no conflict; 3.5% sits exactly at the HIKE tripwire, so NEUTRAL.
- **Fed pricing:** Futures cites FedWatch 94.6% (CME's own Dec 4 video, post-payrolls); Desk 7 cites the same video plus Dec 5 secondhand reads (Fool 95.6% lead). Kalshi Dec 25bp 96.5% (Desk 7 snapshot reads) vs FedWatch ~95% — agreement on direction and size; tail is the disagreement.
- **JOLTS date correction:** JOLTS printed Dec 1, not Dec 2 as the Nov 27 package flagged. Carried forward.
- **No desk failed.** All seven desks produced output. IV-inputs file was STALE-yesterday's-post-close but within the 26h guard; live Yahoo pull supplied today's IV levels. Quant Lab ledger verified on disk (566 rows).

## Run status: COMPLETE

Package: `~/workspace/hedge-desk-research/2026-12-05.md`. All seven desk sections present. No desk FAILED. IV inputs STALE (within 26h guard, labeled). Next decisive dates: Mon Dec 7 (Brazil Section 301 hearing requests due), Wed Dec 9 (FOMC decision 2:00 PM ET + NVDA 10-Q extended deadline + Broadcom/Adobe after close + EIA), Thu Dec 10 (Nov CPI 08:30 ET + WASDE 12:00 ET), Fri Dec 11 (full Nasdaq-100 reconstitution list + Russell reconstitution effective).
