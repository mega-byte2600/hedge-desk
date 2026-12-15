# Hedge-desk daily research input — 2026-12-15

Run: Tue 2026-12-15 13:30 America/Los_Angeles. Watchlist: SPY, QQQ, AAPL, MSFT, NVDA, TSLA. Research and input only, paper-only context. Lens: value investor — mispricings, intrinsic-value gaps, margin of safety. Every material claim labeled FACT / INFERENCE / SPECULATION / UNVERIFIED; every verdict states what would change it. All seven desks reported; none failed.

## Synthesis — decision-relevant items

1. **Rates bind unchanged; January hike is the base case (Desk 7).** Tally 4 HIKE / 1 CUT / 5 NEUTRAL, no new core print since Dec 14. Kalshi ~80% and FedWatch ~83% (secondhand) for +25bp on Jan 27, 2027, after the Dec 9 hike to 4.00–4.25%. Discount anchor 10Y 4.86% (Dec 14), cash hurdle EFFR 4.14%, SOFR−EFFR 0bp. Disconfirming leg to watch: HY OAS 3.85%, +37bp since Dec 3, 15bp from the 4.00% boundary — credit tightening while the long end rallies. INFERENCE: margin of safety must come from price, not a falling discount rate. Next tripwires: Michigan final + claims Dec 18, Nov PCE.
2. **No earnings binary Dec 15–29; the binary is late January (Desks 1+3, resolved jointly).** Nasdaq calendar empty for all watchlist names through Dec 29 (FACT). Next cluster MSFT/TSLA est. Jan 27, AAPL est. Jan 28 (Yahoo) vs Feb 4 (Nasdaq/Zacks) — exact AAPL date UNVERIFIED, not averaged. Term structure already prices it: Jan 15→Jan 29 IV rises MSFT 37.7%→43.7%, TSLA 47.8%→51.6%, AAPL 26.2%→28.7%. That Jan 29 elevation is earnings premium, not richness — the avoid flag. TSLA consensus gap ($0.50 Yahoo vs $0.24 Nasdaq/Zacks) UNVERIFIED basis; use neither.
3. **Premium: MSFT is the only clean rich read; everything else is WINDOW-CONTINGENT (Desk 3).** Jan 15 IV vs realized: MSFT 37.7% vs RV20 34.0%/LOO 32.7%, window clean (16.6% max-day share). AAPL rich but contingent; SPY in line vs LOO 21.3%; QQQ/TSLA/NVDA IV below LOO realized — complacency vs one-off jump inseparable. IV-inputs file `2026-12-14-iv-inputs.json` as_of 2026-12-14 13:54 PST passed the 26h guard (23.6h) but atm_iv null 6/6 (dead-contract fail-closed); IV levels are a labeled live Dec 15 post-close Yahoo pull. IV rank UNVERIFIED all six.
4. **Front-expiry marks are not usable levels; no parity violation (Desks 3+6, contradiction resolved).** Dec 16/18 Yahoo IV fields sit 4–11pts below straddle-implied IV — non-synchronous post-close marks, levels UNVERIFIED. Desk 6's deterministic SPY check shows the apparent ~$0.75 parity gap is a stale-spot artifact: implied forward 689.48 vs after-hours spot+carry 689.51, box PV inside the executable band. Math wins; Dec 21+ expiries only for premium ranking. Calendar mechanics this week: SPY ex-div Dec 18 and QQQ ex-div Dec 21 (amounts UNVERIFIED, undeclared), Nasdaq-100 reconstitution effective Dec 21, Dec 18 monthly OPEX.
5. **Futures price surplus, not disruption (Desk 5); quant lab adds two TEST items (Desk 4).** WTI $75.93 / Brent $83.12, four-month lows despite fresh tanker attacks — flows resumed, front backwardation flattening. EIA petroleum Wed Dec 16 10:30 ET and natgas storage Thu Dec 17 are the week's arbiters. Quant: earnings-day IV-surface shift (arXiv 2612.21344, scorer 68 TEST) and LLM textual-surprise PEAD (2612.17923, 70 TEST) appended to ledger as #641–#644 with two WATCH items; author-reported effects UNVERIFIED on desk data.

Nothing material beyond the above from Dividend (no declarations/cuts/specials; MSFT 24 consecutive increases, next ex Feb 18, 2027) or Parity (no methodology change affecting the watchlist).

---

## 1. Earnings Event desk

**Question:** Does any watchlist name report earnings in the next two weeks, through Tuesday 2026-12-29, creating a binary event inside the window? **As of:** 2026-12-15 13:28 PST (Yahoo pull 21:28 UTC).

- **FACT:** No watchlist company is scheduled to report 2026-12-15–2026-12-29. The Nasdaq earnings calendar returned no SPY, QQQ, AAPL, MSFT, NVDA, or TSLA entries on any date in the window (daily totals: Dec 15: 19, 16: 19, 17: 33, 18: 17, 19–20: 0, 21: 15, 22: 9, 23–27: 0, 28: 4, 29: 0). Calendar counts shifted slightly versus the Dec 14 package (e.g., Dec 21: 6 → 15), but no watchlist name entered the window — **no change to the Dec 14 conclusion.**
- **FACT:** SPY and QQQ are ETFs and have no corporate earnings.
- **FACT:** No watchlist name reported earnings since the Dec 14 package (none on Dec 14 or Dec 15 calendars).
- **INFERENCE:** There is no earnings binary for the Premium desk to avoid inside this window; that alone does not make premium attractive. The next earnings premium sits in the late-January tenor (see below), so premium sold into expiries bracketing late January in MSFT/TSLA/AAPL is premium into a binary event.
- **What would change it:** An issuer announcement, SEC filing, or updated calendar moving any watchlist name into Dec 15–29; or issuer confirmation fixing the exact January/February dates (especially AAPL, where sources disagree).

| Symbol | Earnings Dec 15–29? | Timing | Options-implied move | Next date beyond window (all estimates, none issuer-confirmed) |
|---|---|---|---|---|
| SPY / QQQ | No — ETF (FACT) | N/A | N/A | N/A |
| AAPL | No (FACT) | UNVERIFIED — Yahoo timestamp is 16:00 ET, consistent with after-close, but the date is an estimate | N/A in window; for the January print UNVERIFIED — no bracketing-expiry straddle pulled this run, and a ~45-day straddle would not isolate the earnings move | **UNVERIFIED exact date — sources disagree, not averaged:** Yahoo Thu 2027-01-28 (`isEarningsDateEstimate=true`); Nasdaq/Zacks Thu 2027-02-04 (algorithmic estimate) |
| MSFT | No (FACT) | UNVERIFIED — Yahoo timestamp 16:00 ET, estimate only | N/A in window; January print UNVERIFIED (same reason as AAPL) | Wed 2027-01-27 est. — Yahoo and Nasdaq/Zacks agree; still an estimate (FACT that both publish it) |
| NVDA | No (FACT) | UNVERIFIED — Yahoo timestamp 16:00 ET, estimate only | N/A in window; February print UNVERIFIED (same reason) | Wed 2027-02-24 est. per Yahoo (`isEarningsDateEstimate=true`); Nasdaq/Zacks publishes no date (FACT) |
| TSLA | No (FACT) | UNVERIFIED — Yahoo timestamp 16:00 ET, estimate only | N/A in window; January print UNVERIFIED (same reason) | Wed 2027-01-27 est. — Yahoo and Nasdaq/Zacks agree; still an estimate (FACT that both publish it) |

**Consensus check (FACT, with one named disagreement):** Yahoo vs Nasdaq/Zacks EPS consensus for the next print — AAPL $2.92 vs $2.94, MSFT $4.85 vs $4.86 (agreement within rounding), but **TSLA $0.50 (Yahoo) vs $0.24 (Nasdaq/Zacks)** — a material gap, possibly a GAAP vs non-GAAP basis difference, but that explanation is **UNVERIFIED**; do not use either TSLA figure until the basis is confirmed. NVDA Yahoo consensus $2.87, no Nasdaq/Zacks figure to cross-check. Per the statement-analysis standard, when these prints arrive the read order is guidance vs consensus first, then GAAP income statement vs the adjusted headline, then cash flow vs net income — none of that is actionable today because nothing reports in the window.

**Historical context only (FACT arithmetic, INFERENCE as a baseline):** Average absolute next-session close-to-close move after the last four reported prints, recomputed this session from Yahoo reported dates and v8 daily closes — AAPL 3.24%, MSFT 7.40%, NVDA 4.72%, TSLA 6.15%. These match the Dec 14 package exactly. MSFT and TSLA averages are dominated by single outsized moves (+15.51% Jul 2026 and −14.52% Jul 2026 respectively), so neither is a clean baseline for pricing the January binary; timing (before/after market) was not separately verified for the historical prints.

**Verdict:** Thesis — no earnings event risk in the Dec 15–29 window; the watchlist's next binary cluster is Jan 27–28, 2027 (MSFT/TSLA/AAPL, AAPL exact date UNVERIFIED), with NVDA a month later. Evidence — empty Nasdaq calendar across all 15 dates, Yahoo estimates all flagged `isEarningsDateEstimate=true`, no issuer-confirmed dates. What would change it — any name moving into the window, issuer confirmation of the January dates, or resolution of the TSLA consensus-basis gap.

Sources: Nasdaq earnings calendar API `https://api.nasdaq.com/api/calendar/earnings?date=YYYY-MM-DD` (every date Dec 15–29, pulled 2026-12-15 ~13:27 PST); Nasdaq/Zacks `https://api.nasdaq.com/api/analyst/{AAPL,MSFT,NVDA,TSLA}/earnings-date`; Yahoo Finance quoteSummary `calendarEvents,earnings` via cookie+crumb (pulled 2026-12-15 21:28 UTC); Yahoo v8 chart daily closes for historical moves.

---

## 2. Dividend Opportunity desk

Window Dec 15, 2026–Jan 12, 2027. Prices: Yahoo v8 chart closes Dec 15, 2026 (21:00 UTC pull); dividend rows: Nasdaq dividends API + Yahoo div events, pulled Dec 15 ~21:27 UTC; SPY/QQQ schedules cross-checked against issuer distribution schedules.

| Symbol | Ex-date in window | Amount | Pay date | Yield (Dec 15 close) | Status |
|---|---|---:|---|---|---|
| SPY | Fri Dec 18, 2026 — FACT (State Street 2026 schedule) | UNVERIFIED — not declared | Jan 29, 2027 — FACT (schedule) | 1.10% TTM ($7.583 last 4 distributions / $688.57) — FACT, computed | Quarterly. **Potential excise distribution ex Dec 31, 2026, pay Jan 29, 2027 — FACT it is on the schedule; amount/existence UNVERIFIED.** Last: $1.889 ex Sep 18, 2026. Nasdaq returns no SPY dividend history (non-Nasdaq symbol). |
| QQQ | Mon Dec 21, 2026 — FACT (Invesco 2026 schedule) | UNVERIFIED — not declared; no declared row on Nasdaq or Yahoo at pull | Jan 11, 2027 — FACT (issuer schedule) | 0.49% TTM ($3.091 / $626.53) computed; Nasdaq header 0.48% / $3.00572 ann. — FACT | Quarterly. Last: $0.75143 ex Sep 21, 2026, paid Oct 8. Third-party trackers showing a "declared $0.7941" are recycling the Dec 22, 2025 amount ($0.79408) — INFERENCE, rejected; amount stays UNVERIFIED until Invesco declares (~Dec 18 by cadence — INFERENCE). |
| AAPL | None in window — FACT | — | — | 0.33% ($1.08 ann. / $327.68) — FACT | Last: $0.27 ex Nov 12, 2026, paid Nov 16 (declared Nov 2). +3.85% raise announced Apr 30, 2026 ($0.26→$0.27) — FACT. No cut/special. Next ex ~Feb 2027 by cadence — INFERENCE, outside window. |
| MSFT | None in window — FACT | — | — | 0.93% ($3.92 ann. / $422.28) — FACT (Nasdaq header 0.92%) | Last: $0.98 ex Nov 19, 2026, paid Dec 10. **Next already declared: $0.98 ex Feb 18, 2027, pay Mar 11, 2027 (declared Dec 2, 2026) — FACT**, outside window. **24 consecutive annual increases** (incl. the Sep 15, 2026 raise $0.91→$0.98, +7.69%), per `dividend-count-standard.md` — FACT. No cut/special. |
| NVDA | None in window (ex-date passed) — FACT | $0.25 (paid amount) | Dec 23, 2026 — FACT | 0.84% ($1.00 ann. / $119.22) — FACT (Nasdaq header 0.81%) | Ex Dec 2, 2026 (declared Nov 17); $0.01→$0.25 step-up Jun 2026 held for three quarters — FACT. No further increase/cut/special announced. |
| TSLA | None — FACT | — | — | N/A | FACT: no dividend history and no initiation; Nasdaq: "never provided a dividend," Yahoo div events empty. |

**Changes vs Dec 14 package:** (1) QQQ upgraded from INFERENCE (cadence) to FACT issuer-scheduled — ex Dec 21 confirmed, pay date resolved to Jan 11, 2027 (was UNVERIFIED); amount still UNVERIFIED. (2) SPY potential excise distribution confirmed on State Street's schedule (ex Dec 31 / pay Jan 29) — was UNVERIFIED; whether it pays, and how much, remains UNVERIFIED. (3) Yields ticked up mechanically on Dec 15 price falls (MSFT 0.89%→0.93%, NVDA 0.78%→0.84%, SPY 1.08%→1.10% TTM) — INFERENCE: denominator effect, no numerator change. No new declarations, increases, cuts, or specials for any watchlist name since Dec 14 — FACT per Nasdaq/Yahoo rows at pull.

**Verdict:** Thesis — nothing in this window changes the dividend-quality ranking: MSFT remains the only name combining a long increase streak (24 years) with a near-1% yield; SPY/QQQ December distributions are calendar/mechanics events (relevant to early-assignment and ex-date price adjustment), not income at 1.10%/0.49% TTM. Evidence — declared rows and issuer schedules above; both ETF amounts undeclared three and six days before their ex-dates. What would change it: declared SPY/QQQ amounts materially off trailing run-rates, a sizable SPY excise distribution on Dec 31, or any increase/cut/special/initiation announcement before Jan 12, 2027.

Sources: Nasdaq dividends API `https://api.nasdaq.com/api/quote/{symbol}/dividends?assetclass=stocks` (QQQ/SPY: `assetclass=etf`); Yahoo v8 chart div events + closes `https://query1.finance.yahoo.com/v8/finance/chart/{symbol}`; State Street SPDR distribution schedule https://www.ssga.com/library-content/products/fund-data/etfs/us/distribution/SPDR_Dividend_Distribution_Schedule.pdf ; Invesco 2026 schedule via https://www.dividendvision.com/dividends/qqq-dividend-calendar and https://www.structurex-indicator.com/guides/qqq-dividend-dates/ ; `~/workspace/hedge-desk-research/dividend-count-standard.md`.

---

## 3. Overnight Premium desk (IV)

**Freshness guard: PASS, with labels.** FACT: `~/workspace/hedge-desk-research/nightly/2026-12-14-iv-inputs.json` exists, `as_of` **2026-12-14T14:54:29.612085-07:00** (= 13:54 PST Dec 14), age **23.6h** at the Dec 15 13:30 PT run start — inside the 26h guard. FACT: the file's `atm_iv` is **null for all six symbols** — its pull hit the Dec 14 expiry after the 16:00 ET options close and failed closed on dead-contract solver residuals (recorded in the file's `failures`). The file therefore supplies only the realized-vol / stale-jump screen, on a window ending Dec 11. All IV levels below are from a **labeled live Yahoo pull this session** (Dec 15, 21:27 UTC, post-close marks; v7 options cookie+crumb + v8 chart + v10 calendarEvents). Nothing from yesterday is presented as today's IV. IV rank/percentile: **UNVERIFIED for all six** — no free IV history; not guessed.

**Stale-jump screen (file, window 2026-11-13 to 2026-12-11) + recomputed update:**

| Symbol | File RV20 | File max 1-day var share | File contingent | Recomputed RV20 thru Dec 15 | Recomputed share (max day) | LOO RV20 |
|---|---|---|---|---|---|---|
| SPY | 28.4% | 35.3% | **YES** | 28.0% | 36.4% (Nov 23, +4.60%) | 21.3% |
| QQQ | 42.8% | 34.4% | **YES** | 42.1% | 35.9% (Nov 23, +6.76%) | 33.2% |
| AAPL | 19.8% | 33.4% | **YES** | 20.8% | 29.0% (Dec 10, −3.13%) | 18.5% |
| MSFT | 33.7% | 17.1% | No | 34.0% | 16.6% (Dec 9, −4.06%) | 32.7% |
| NVDA | 129.4% | 61.1% | **YES** | 129.4% | 60.8% (Nov 23, +27.37%) | 69.1% |
| TSLA | 73.5% | 30.5% | **YES** | 74.7% | 29.9% (Dec 7, −10.93%) | 64.1% |

Method (FACT, recomputed): RV20 = annualized std of 19 log returns over the last 20 closes (Nov 17–Dec 15) × √252, Yahoo v8 adjclose; share = max(r²)/Σr²; LOO = RV20 excluding the max day. INFERENCE: AAPL and TSLA have rolled just under the 30% threshold (29.0% / 29.9%) — borderline, not clean; per the standing rule their verdicts stay **WINDOW-CONTINGENT** on the file read. SPY/QQQ/NVDA remain firmly contingent (Nov 23 still dominates); MSFT is the only clean window.

**Live term structure (Yahoo, Dec 15 post-close; ATM mean of call/put IV):**

Dec 15 closes (FACT, v8): SPY 688.57 (−1.27%), QQQ 626.53 (−0.83%), AAPL 327.68 (−1.50%), MSFT 422.28 (−1.38%), NVDA 119.22 (−3.56%), TSLA 366.18 (+1.00%).

| Symbol | Dec 16 (DTE 1) | Dec 18 (DTE 3) | Dec 21 (DTE 6) | Jan 15 (DTE 31) | Jan 29 (DTE 45) | Jan 15 straddle | Jan 15 straddle-implied IV |
|---|---|---|---|---|---|---|---|
| SPY | 19.6% ⚠ | 25.2% ⚠ | 21.7% | 21.4% | 21.3% | 5.04% | 21.7% |
| QQQ | 25.6% ⚠ | 32.5% ⚠ | 29.1% | 28.7% | 28.3% | 6.75% | 29.0% |
| AAPL | 23.5% ⚠ | 30.3% ⚠ | 27.1% | 26.2% | 28.7% | 6.16% | 26.5% |
| MSFT | 33.5% ⚠ | 42.4% ⚠ | 38.8% | 37.7% | 43.7% | 8.73% | 37.5% |
| NVDA | 50.0% ⚠ | 67.3% ⚠ | 60.6% | 61.2% | 60.1% | 14.49% | 62.3% |
| TSLA | 41.5% ⚠ | 51.2% ⚠ | 46.9% | 47.8% | 51.6% | 11.14% | 47.9% |

Sanity checks (CFA standard): Jan 15 straddle-implied IV (straddle% / (0.7979·√(31/365))) matches mean ATM IV within ~1.1pts on all six — Jan 15 is a trustworthy anchor. ⚠ Front expiries fail the same check materially: Dec 16/18 Yahoo IV fields sit 4–11pts **below** straddle-implied IV (e.g., NVDA Dec 18: 67.3% field vs 77.7% straddle; SPY Dec 16 C−P mid −0.52 vs S−K −1.43, a parity gap consistent with non-synchronous post-close marks). Per the deterministic-math-outranks-model rule, Dec 16/18 IV **levels are UNVERIFIED as clean IV** — do not rank premium on them; Dec 21+ only. FACT both measures agree on shape, though: a Dec 18 hump over Dec 21 on every name (monthly OPEX week; cause INFERENCE, not verified).

**Earnings inside the window (FACT, Yahoo calendarEvents, all estimates):** MSFT Jan 27, TSLA Jan 27, AAPL Jan 28, NVDA Feb 24. The Jan 29 expiry therefore contains three earnings prints, and the term structure shows it: Jan 15 → Jan 29 IV rises MSFT 37.7% → 43.7%, TSLA 47.8% → 51.6%, AAPL 26.2% → 28.7%, while SPY/QQQ/NVDA are flat-to-down. INFERENCE: that Jan 29 elevation is earnings premium, not richness — premium into the Jan 29 binary on MSFT/TSLA/AAPL is the avoid flag. No earnings fall inside the Dec 21 or Jan 15 windows.

**Verdict (thesis / evidence / what would change it):**
- **MSFT — IV rich, the only clean read.** Jan 15 IV 37.7% vs RV20 34.0% / LOO 32.7%, window not contingent (16.6% share). ~4–5pts of premium over realized with no event inside Jan 15. (Jan 29 richness is earnings, excluded.)
- **AAPL — rich but WINDOW-CONTINGENT.** 26.2% vs 20.8% / 18.5% LOO; file share 33.4%, recomputed 29.0% — the gap is real in both bases but the verdict cannot be clean until the Dec 10 day ages out without replacement.
- **SPY — in line, WINDOW-CONTINGENT, no edge.** 21.4% vs LOO 21.3%; the headline RV20 gap is entirely the Nov 23 jump.
- **QQQ / TSLA / NVDA — IV below realized, WINDOW-CONTINGENT.** QQQ 28.7% vs LOO 33.2%; TSLA 47.8% vs LOO 64.1%; NVDA 61.2% vs LOO 69.1%. One-off jump vs genuine complacency is inseparable on these windows; short gamma into that ambiguity is the steamroller setup, not margin of safety.
- **What would change it:** Nov 23 (SPY/QQQ/NVDA) and Dec 7/10 (TSLA/AAPL) aging out of the 20-day window without a replacement jump, converting contingent reads to clean ones; or 2–3 weeks of realized vol printing near LOO with IV unmoved (proves complacency on QQQ/TSLA/NVDA) versus realized collapsing toward IV (proves one-off). A synchronized intraday front-expiry pull would also be needed before any Dec 16/18 level is usable.

Sources: `2026-12-14-iv-inputs.json` (as_of above); Yahoo Finance `query1.finance.yahoo.com/v7/finance/options/{symbol}` (cookie+crumb), `/v8/finance/chart/{symbol}?interval=1d&range=3mo`, `/v10/finance/quoteSummary/{symbol}?modules=calendarEvents` — all pulled 2026-12-15 21:27 UTC. Research only; no trade authorization proposed.

---

## 4. Open Quant/AI Model Lab

Sweep 2026-12-15: arXiv Dec 11–14 queries (options/IV, earnings drift, dividend forecasting, purged walk-forward), deduped against ledger tail (#601–#640; 2612.09638=#589 and purged-cv=#585 already ledgered). FACT: no new dividend-forecasting candidate found. GitHub leg skipped per run ban — code links UNVERIFIED, `reproducible=False` for all. Scorer: repo `hedge_desk.research_intelligence.assess_source`, run this session.

| Candidate | Date | Source | Scorer | Reason / label |
|---|---|---|---|---|
| Yeo et al. — "Implied Volatility Surface Forecasting Under Earnings-Driven Distribution Shift" (#641) | 14 Dec 2026 | https://arxiv.org/abs/2612.21344v1 | **68 TEST** (5/4/3/4/4; TEST_BEFORE_ADOPTION, REPRODUCIBILITY_NOT_ESTABLISHED, LICENSE_REVIEW_REQUIRED) | FACT (abstract): 1,395 earnings transitions/63 names; ordinary-day models degrade 6.0–7.9× on earnings vs matched non-event days; Event-LoRA 22% under past-earnings linear regression, 155,206 held-out contracts repriced closer in spread units; ICAIF 2026 microstructure workshop. INFERENCE: direct Desk 1/3 read — quantifies why premium-into-earnings models trained on ordinary days misprice the crush. |
| Chen/Kelly/Xiu — "Expected Returns and Large Language Models" (#642) | 11 Dec 2026 | https://arxiv.org/abs/2612.17923 | **70 TEST** (5/3/3/4/5; same reason codes) | FACT (abstract): RIE textual surprise in earnings releases predicts drift beyond numerical surprise and announcement return; predictability persists after reported model knowledge cutoffs. INFERENCE: strongest PEAD candidate in window; cutoff-persistence is the anti-memorization control cf. #510/#619. Data/code access UNVERIFIED. |
| Gniewkowski et al. — "Illusion of Progress: How a Single Bit of Feedback Can Overfit a Fixed Benchmark" (#643) | 11 Dec 2026 | https://arxiv.org/abs/2612.18423 | **57 WATCH** (3/2/4/5/3; MONITOR_FOR_EVIDENCE) | FACT (abstract): one bit/round lifts random-label benchmark 48.93%→57.13% in 8 rounds, independent test at chance; public+validation score exposure widens gap 2.60–8.51pp. INFERENCE: same mechanism threatens repeated desk gate/benchmark reuse; non-finance tasks cap it at WATCH. |
| Suwanphibun/Prakash/Soo — "What Can Machine Learning Learn About Bitcoin's Next-Day Direction?" (#644) | 11 Dec 2026 | https://arxiv.org/abs/2612.18797 | **60 WATCH** (3/4/4/4/3; MONITOR_FOR_EVIDENCE) | FACT (abstract): 20 learners, equal tuning budget, purged quarterly walk-forward 2019–2022, frozen protocol run once 2023–2026; AUC 0.49–0.54, none beats constant in log loss, best dev model 0.539→0.503 OOS. Value is the negative result + frozen-protocol template, not the off-watchlist signal. |

**Ledger:** appended 4 candidates (#641–#644) plus 2026-12-15 run note to `~/workspace/hedge-desk-research/quant-lab-ledger.md`; verified by grep/tail after writing (4 rows present).

**Verdict:** Thesis — the two TEST items attack the desk's two live blind spots (earnings-day IV surface shift, text-driven PEAD) with explicit anti-leakage controls. Evidence — abstract-level FACTs above; no full-paper read or replication yet, so all effect sizes are author-reported, UNVERIFIED on desk data. What would change it: full-paper read showing watchlist names absent from the 63-name corpus or drift vanishing net of costs → downgrade to WATCH; code/data release enabling a purged desk replication → TEST proceeds.

---

## 5. Futures Event desk (catalysts)

**As of:** Tue Dec 15, 2026, ~13:30 PT / 16:30 ET. Prices: Yahoo Finance v8 chart, pulled 21:16–21:17 UTC (13:16–13:17 PT), delayed/after-hours marks — not settlement prints unless labeled. **What's new since Dec 14 package:** oil fell to a four-month low *despite* fresh tanker attacks (Basra drone strike, Hormuz LNG hit) as tankers resumed Fujairah/Sohar runs; natgas slipped on warmer models + near-record output ahead of a surplus-widening storage print; NOPA crush missed with bean-oil stocks jumping; wheat bounced off contract lows while soybeans slid. Thesis unchanged and strengthened: **curves price surplus + tight money, not disruption.**

### Futures snapshot (FACT, Yahoo v8)

| Contract | Price | vs Dec 14 | Read |
|---|---:|---:|---|
| WTI Jan-27 (CLF27) | $75.93 | −$1.59 / −2.1% (Mon settle $77.52) | Four-month low; Rigzone settle $76.08, −1.9% |
| Brent Feb-27 (BZG27) | $83.12 | −$1.66 / −2.0% (Mon settle $84.78) | Rigzone settle $83.17, −1.9% |
| Natgas Jan-27 (NGF27) | $3.861 | −$0.04 / −1.1% vs Mon ~$3.90 | Reuters intraday $3.911, −1.0% |
| Gold / Copper / Silver | $3,727.90 / $5.316 / $43.00 | +1.0% / +1.4% / +3.1% vs Mon marks | Rebound after Mon −1.5% |
| ES / NQ | 6,964.00 / 26,044.50 | −0.4% / +0.2% vs Mon | Risk-off drift, not a futures-led break |
| DXY / VIX | 105.74 / 25.35 | −0.2% / +0.83pts vs Mon | Dollar still firm; vol bid |
| Corn Mar-27 | 444.25¢ | −1.50¢ | New contract-low territory intraday |
| Wheat Mar-27 (CBOT SRW) | 562.75¢ | +5.75¢ | Key-reversal bounce off contract lows |
| Soybeans Jan-27 | 1,242.50¢ | −11.50¢ | Post-NOPA slide |

**Curve shape (FACT, same pull):** WTI Jan/Feb backwardation **+$0.37** (flattening from +$0.66 Mon), Jan/Dec-27 +$6.69; Brent Feb/Mar **+$1.42** (from ~$1.50 Mon); natgas Jan/Feb +$0.518, Jan/Mar **+$1.391** winter cliff intact; soy Jan/Mar +5.0¢ inverse. INFERENCE: front-end oil tightness premium is bleeding out, not building — the curve is pricing 2027 surplus (IEA Dec 11: 2.5 mb/d) over headline risk. Natgas cliff = weather optionality, not current scarcity.

### Catalysts — fresh since Dec 14

**Energy / geopolitics**
- FACT (Reuters via Rigzone/secondary summaries): Tue Dec 15 a drone struck a tanker loading fuel near Basra, Iraq; an outbound LNG tanker was hit by an unidentified projectile in the Strait of Hormuz (UKMTO); a bulk carrier off Nishtun, Yemen was boarded/approached — versions differ, UNVERIFIED which. Oil fell anyway: Brent/WTI lowest closes since early August, oversold a third day.
- FACT: several tankers that had avoided Fujairah/Sohar resumed journeys (Bloomberg ship-tracking via secondary); Gulf of Oman–China tanker rates slid to a three-month low. INFERENCE: physical flows are resilient; the shuttle workaround is normalizing, so attack headlines carry a shrinking price.
- UNVERIFIED: Iranian claims of tankers hitting mines (five to eight, counts conflict across reports) — still no independent confirmation, CENTCOM denial from Dec 14 stands unrebutted by evidence. Claims ≠ confirmed supply loss.
- FACT: Saudi production cuts + Hormuz threats were explicitly outweighed by 2027 surplus expectations in Tuesday trade (Reuters). Brent–WTI spread ~$7.2 on Feb/Jan marks — INFERENCE: waterborne barrels still carry a war premium WTI doesn't; that spread, not flat price, is the disruption gauge to watch.

**Natural gas / weather**
- FACT (Reuters/LSEG): Lower-48 output averaging 115.55 Bcf/d in December, on track to top August's 114.91 Bcf/d monthly record; LNG feedgas ~19.9 Bcf/d, also near record. Storage 3,811 Bcf, +4.6% vs 5-yr avg (EIA Dec 10); analysts expect Thu Dec 17 print ~40–43 Bcf draw vs 105 Bcf 5-yr norm, widening surplus to ~6.5% / ~231 Bcf.
- FACT, with named disagreement: LSEG two-week HDD outlook cut 379→360, milder-than-normal through Dec 26–30 (Reuters). Arc Research model pull Dec 15 13:03 ET shows cold start Dec 15–20 in both GFS/ECMWF, then a wide split — 15-day HDD GFS 329.8 (12Z, −19.3 vs 06Z) vs ECMWF 392.4, gap concentrated Dec 25–29. INFERENCE: near-term demand is not the bid; late-December cold is a model fight, not a fact. Do not price the ECMWF tail as base case.
- INFERENCE: at $3.86 with a widening surplus and record supply, Jan natgas embeds a cold-weather premium the next two storage prints are unlikely to validate; EIA Dec STEO winter Henry Hub ~$2.87–2.91 (2027 avg) sits well below the front month.

**Agriculture / logistics**
- FACT (NOPA via ADM, Dec 15): Nov crush 226.3 mbu, 3rd-highest ever but below expectations and Oct's 234.2 mbu record; bean-oil stocks 1.374 bln lbs, +17% m/m, above the 1.15–1.29 bln estimate range; crush margin $1.09½/bu, 2½-yr low. Soybeans −8 to −15¢ across the complex.
- FACT (Conab, Dec 15): Brazil corn cut 0.4 mmt to 147.6 mmt (still well above USDA 141 mmt); soy held 181.6 mmt vs USDA 186 mmt. INFERENCE: USDA/Conab gap means South American supply risk is two-sided in the WASDE, not a one-way tightening story.
- FACT: wheat +5–8¢ Tue after Chicago/KC/MIAX made contract/multi-month lows overnight; US still missing global demand, winter acres seen +2–4 mln vs year ago; Jordan bought 60k mt milling wheat at ~$316/mt CFR. Corn Mar-27 made a new contract low intraday; export pace still below USDA target after Dec WASDE cut exports 100 mbu (ending stocks 1,858 mbu, soy 300, wheat 748 — Dec 10, unchanged).
- One line: no new USDA report since Dec WASDE; next WASDE Jan 12, 2027.

**Government funding (primary-status check)**
- FACT (corroborated secondary citing Congress.gov bill text + White House signing statement; direct primary text not fetched this run — that leg UNVERIFIED): H.R. 1520 signed Sat Dec 12, 2026, funds most agencies through **Mar 19, 2027** (Division A §101 amending P.L. 119-103 §106(3)); Legislative Branch and MilCon-VA funded full-year. No shutdown, no blackout framing; EIA/USDA releases on schedule.

### Upcoming scheduled releases (next 7 days, ET)

| When | Release | Why it matters |
|---|---|---|
| Tue Dec 15, ~16:30 | API weekly petroleum stocks | First read vs EIA; consensus crude build ~+0.5 to +2.1 mb (sources disagree — range, not a point) |
| **Wed Dec 16, 10:30** | **EIA Weekly Petroleum Status** (w/e Dec 11) | Last print: crude +2.36 mb to 424.6 mb, gasoline/distillate builds. Another build confirms surplus pricing |
| Thu Dec 17, 08:30 | USDA weekly export sales | Corn/wheat pace vs cut USDA targets |
| **Thu Dec 17, 10:30** | **EIA natgas storage** (w/e Dec 11) | Expected ~40–43 Bcf draw vs 105 norm; >60 Bcf = cold biting, ~43 = surplus widens as priced |
| Thu Dec 17 | NOAA CPC long-lead outlook | Arbitrates GFS-warm vs ECMWF-cold late-Dec split |
| Fri Dec 18, 13:00 / 15:30 | Baker Hughes rig count / CFTC COT | Positioning: funds net short corn >127k, wheat ~125k, long soy ~120k (w/e Dec 8) — short-covering fuel in wheat/corn |

### Verdict

**Thesis (INFERENCE):** Futures are pricing surplus and tight money, and Tuesday proved the point — confirmed tanker hits could not lift crude off four-month lows while flows resumed and freight eased. For the watchlist, cheaper energy/food inputs are a margin tailwind (AAPL/MSFT/NVDA cost lines, TSLA logistics), but the demand signal inside the same prices is the offset; neither changes the discount-rate bind from Desk 7. Value lens: headline-driven energy spikes remain fade candidates absent physical loss; natgas front-month premium over EIA's winter path is weather rent, not scarcity rent.

**What would change it:** (1) confirmed pipeline/export-terminal damage or a mined/sunk tanker inside the lanes, or Brent Feb/Mar re-steepening above $2.00; (2) EIA petroleum draws well beyond the +0.5–2.1 mb build consensus, especially Cushing/product draws; (3) Thu storage draw >60 Bcf or CPC validating ECMWF's Dec 25–29 cold; (4) Brent–WTI blowing out beyond ~$9 (waterborne scarcity, not noise); (5) USDA export sales pace inflecting above target in corn/wheat.

**Sources:** Yahoo v8 chart futures pull Dec 15 21:16 UTC (CLF27/CLG27/CLH27/CLZ27, BZG27/BZH27, NGF27/NGG27/NGH27, ZCH27, ZWH27, ZSF27/ZSH27, GC=F, HG=F, SI=F, ES=F, NQ=F, DX-Y.NYB, ^VIX); Rigzone/Reuters Dec 15 https://www.rigzone.com/news/wire/oil_slides_as_glut_fears_eclipse_tanker_attacks-15-dec-2026-185322-article/ ; TTNews Dec 15 https://www.ttnews.com/articles/oil-prices-flows-resilient ; Reuters natgas via PGJ https://pgjonline.com/news/2026/december/391mmbtu-us-natural-gas-futures-ease-on-near-record-output-mild-weather-outlook ; Arc HDD pull Dec 15 https://www.getarcresearch.com/commodities/natural-gas/weather ; ADM Ag Market View Dec 15 https://www.admis.com/ag-market-view-for-dec-15-2026/ ; CHS Morning Highlights Dec 15 https://chshedging.com/insights/morning-highlights/morning-highlights/2026/12/15/morning-highlights-12-15-26 ; EIA release schedule https://www.eia.gov/reports/upcoming.php ; funding status https://gov.house/government-shutdown/ (citing Congress.gov H.R. 1520 + White House).

---

## 6. Box/Parity Observer

**Methodology/composition (since ~Dec 8):**
- FACT (secondary report of S&P DJI notice, Dec 10): S&P 500 Daily Covered Call Index and sub-indices add shorter-tenor IV measures and a target-delta component to the daily call-strike rule, effective before the open Dec 28 — affects covered-call index construction (ISPY-linked), not SPY/QQQ methodology or any watchlist name. https://etf.net/news/ispy-index-changes-call-strike-rule-2026-12-11
- FACT (Nasdaq GlobeNewswire via TradingView, Dec 11): Nasdaq-100 annual reconstitution effective before the open Mon Dec 21 — Anthropic, GM, Hilton, Kimberly-Clark, Medline in; Alnylam, CoreWeave, DexCom, Microchip, Old Dominion out. Composition, not methodology; no watchlist name added or removed. https://www.tradingview.com/news/globenewswire:efb3f1469094b:0-nasdaq-announces-annual-reconstitution-of-the-nasdaq-100-index/
- UNVERIFIED (secondary only, carried from Dec 14 package): S&P U.S. Style Growth/Value framework revision (momentum removed from Growth score) effective Dec 21 annual reconstitution; primary S&P DJI methodology doc not retrieved this run. https://www.nextfin.ai/en/news/growth-value-stocks-reshuffle-sp-new-rules-cef5ee6160
- INFERENCE: no new Cboe methodology doc and no new published parity-violation/box-spread analysis found in this run's search; nothing material for the watchlist beyond the Dec 18 quarterly expiry / Dec 21 rebalance flow already known.

**Deterministic parity check — SPY Dec 17, 2026 expiry** (chosen over Dec 18 to avoid the expected Dec 18 ex-dividend inside the window; American exercise, so parity is a band, not an equality):
- FACT, Yahoo cookie+crumb chain pulled Dec 15 21:27 UTC (curl-seeded jar; Python handshake 406'd, curl route succeeded): SPY close 688.57 (21:00 UTC), after-hours 689.35 (21:27 UTC); ^IRX 4.272% (13W, labeled 13W) → r = 4.27%, T = 2/365. Option last trades ~21:08–21:12 UTC, so quotes are post-close (~16:12 ET) and not simultaneous with either spot print — mid/bid-ask caveat applies throughout.
- ATM K=690: C 5.40/5.44, P 5.91/5.97, C−P mid −0.52, executable band [−0.57, −0.47]. Theory S−Ke^(−rT) = −1.27 on the stale close (fake ~$0.75 "violation") vs −0.49 on after-hours spot — inside the band. Implied forward F = K+(C−P)e^(rT) = 689.48; cross-strike F at K=685/690/691/692/693 = 689.54/689.48/689.53/689.54/689.54, consistent within 6¢, and ≈ AH spot + carry (689.35 + 0.16 = 689.51).
- Box 685/690: mid 5.06 vs PV(width) 5.00, executable band [4.88, 5.23] — PV inside the band; 6¢ mid deviation is bid-ask noise, not alpha.

**Verdict — INFERENCE:** no parity violation; the apparent gap vs the 688.57 close is a stale-spot artifact, same failure class as Dec 14. Math wins, input was wrong. What would change it: a simultaneous regular-hours pull with implied F outside the executable band by more than dividend/early-exercise uncertainty, or a box executable band excluding PV(width).

---

## 7. Bonds & Rates desk

**Question:** after the Dec 9 hike, another 25bp on Jan 26–27, 2027? **INFERENCE: yes, base case, tally unchanged 4 HIKE / 1 CUT / 5 NEUTRAL** — no new core-indicator print since Dec 14; the day's moves are market-side only (10Y −2bp, HY OAS +5bp, Kalshi Jan −2pp). Dec 9 call is closed: it happened.

**FOMC FACT (primary):** Dec 9, 2026, 12–0, +25bp to 4.00–4.25%; SEP median 4.6% end-2027, core PCE 3.3% 2026 / 2.7% 2027 (carried from Dec 14 package). Next meeting Jan 26–27, 2027, statement Jan 27, no SEP — FACT, corroborated this session against the Fed's revised Nov 12, 2026 schedule. Sources: https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm · https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20261209.htm

**Rates module FACT, run this session:** `rates_desk.rates_environment()`, mode `REAL_FRED_RATES`, as_of 2026-12-15, latest obs Dec 14. Module output lacks the 10 core indicators; supplemented below from keyed FRED (`fred_observations.py --limit=14`) pulled this session.

| Series (FRED) | Dec 14 | Prior | Read |
|---|---|---|---|
| EFFR / DFF | 4.14% | 4.14% Dec 11 | +25bp hike pass-through clean, stable |
| SOFR / OBFR | 4.14% / 4.13% | 4.13% / 4.13% Dec 11 | **SOFR−EFFR 0bp** (was −1bp) — no funding stress |
| 13W bill DTB3 (labeled 13W, not 2Y) | 4.28% | 4.26% Dec 11 | Front end 14bp above EFFR — pricing January |
| 2Y DGS2 | 4.72% | 4.74% Dec 11; 4.86% Dec 3 | −14bp since Dec 3 |
| 10Y DGS10 | 4.86% | 4.88% Dec 11; 5.08% Dec 3 | −22bp since Dec 3 |
| 2s10s | **+14bp, UPWARD_SLOPING** | +14bp Dec 11; +18bp Dec 8 | Flattening since Dec 8, long end leading down; unchanged on the day |

**INFERENCE:** bull-flattening into a hiking Fed — the long end is pricing growth damage the dots don't. Gordon multiple at 4.86% (g = 3.00% assumed): 1 ÷ (0.0486 − 0.0300) = **53.76x**, vs 48.08x at the Dec 3 5.08% anchor — FACT arithmetic. Re-anchor the discount rate to **4.86%**; cash hurdle ~4.14%. Earnings-yield vs bond-yield spread: **UNVERIFIED** (no primary earnings-yield source this session).

| # | Indicator (trigger) | Read — FACT, source + as-of | Verdict | Broker POV |
|---|---|---|---|---|
| 1 | Core PCE — HIKE if y/y >2.5% or m/m >+0.25% | Oct y/y **+3.26%**, m/m **+0.29%** (131.312; PCEPILFE, FRED, recomputed this session) | **HIKE** | The decision variable; both tripwires fire. Anchor discount rate to the higher regime; a soft CPI does not move this. |
| 2 | Breakevens — HIKE >2.75%, CUT <1.75% | T5YIE **2.07%**, T10YIE **2.08%**, Dec 14 (FRED; −2bp/−1bp vs Dec 11) | NEUTRAL | Anchored, ~67bp below tripwire: room for 25bp steps, no forced 50bp. Falling breakevens + rising HY = growth scare, not credibility loss. |
| 3 | Michigan yr-ahead — HIKE >3.5% | **3.5%** Dec prelim (U-M, rel. Dec 4; Nov final 3.7%); FRED MICH Oct 4.7% is lagging cross-check only | NEUTRAL | Exactly at tripwire, not above. Dec 18 final ≥3.6% restores HIKE. 3.5% vs 2.08% breakeven is still a household/market credibility gap — don't average them. |
| 4 | Payrolls 3-mo avg — CUT <+50k | **+47k** (Nov −6k, Oct +144k, Sep +3k; PAYEMS, FRED, recomputed) | **CUT** | Lone CUT; the entire hold case. Caps the pace at 25bp steps. Flow, not stock — claims contradict it. |
| 5 | Initial claims 4-wk avg — CUT >300k | **191,750** w/e Dec 5 (ICSA, FRED, recomputed; unchanged — next release Dec 18) | NEUTRAL | No layoff wave; 108k below tripwire. Fastest signal sides against the payrolls CUT. |
| 6 | JOLTS openings — HIKE if 3-mo change >0 | **7,739k** Oct, +404k Jul→Oct (JTSJOL, FRED) | **HIKE** | Labor demand not rolled over; kills the "cracking" hold argument on the demand side. |
| 7 | Real GDP — HIKE >2.5% ann. | Q3 **+4.3%** ann. (GDPC1, FRED, recomputed 4.29%) | **HIKE** | Above-trend growth absorbs tighter policy; backdrop, not trigger. |
| 8 | Housing starts — CUT if −5%/3mo | **1,309k** Oct, −4.4% Jul→Oct (HOUST, FRED, recomputed) | NEUTRAL | Rate-sensitive sector soft, 0.6pp inside the CUT tripwire. Report it; it is the hold case's second leg, not yet firing. |
| 9 | HY OAS — CUT >5.00%, NEUTRAL <4.00% | **3.85%** Dec 14 (BAMLH0A0HYM2, FRED; +5bp on day, +37bp since Dec 3's 3.48%) | NEUTRAL | **Direction is the story:** 15bp from the 4.00% boundary, 115bp from CUT. Credit is doing tightening work the curve already priced. Widest since late Nov. |
| 10 | FOMC vote & guidance | 12–0 hike Dec 9; SEP 4.6% end-2027 (federalreserve.gov) | **HIKE** | Committee speaking for itself outranks any single print; dots imply ≥+50bp more in 2027. |

**Market pricing vs indicator read.** Kalshi direct API this session (`KXFEDDECISION-27JAN`, `_dollars` fields): 25bp hike bid/ask **$0.78/$0.79**, last $0.79; hold $0.18/$0.19; >25bp $0.01/$0.02 — mid total-hike ≈ **80%**, −2pp vs Dec 14 ($0.80/$0.81). March 25bp $0.56/$0.57, last $0.57 (−1pp). CME FedWatch **secondhand** (no public text API): 82.0–84.0% Jan 25bp across Dec 15 reads, lead 82.7% (gate.com citing FedWatch, Dec 15). **Disagreements named:** (1) Kalshi ~80% vs FedWatch ~83% — ~3pp venue gap, both easing slightly; (2) payrolls CUT vs PCE/JOLTS/GDP/FOMC HIKE inside the indicator set; (3) hawkish dots vs the 10Y rally (−22bp since Dec 3) and HY widening (+37bp) — bonds and credit price damage, the Committee prices inflation. Source: https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker=KXFEDDECISION

**Verdict — thesis (INFERENCE):** Jan 27 +25bp to 4.25–4.50%, ~80–83%; anchor 10Y 4.86%, cash 4.14%; margin of safety must be bought from price, not from a falling discount rate. **Evidence:** PCE fires both tripwires, 12–0 vote with 4.6% dots, JOLTS/GDP HIKE, claims quiescent, both venues ≥80%. **Disconfirming:** payrolls CUT, HY OAS marching toward 4%, breakevens slipping, long end rallying. **What would change it:** Michigan Dec 18 final ≥3.6% + Nov PCE m/m ≥+0.25% → January near-locked, argument shifts to March; any two of {claims 4-wk >300k, HY OAS >4.50%, Nov PCE m/m ≤+0.15%, Dec payrolls 3-mo avg <0} → hold becomes base case and the discount anchor drops with the long end.
