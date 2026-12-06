# Hedge-desk daily research — Sun 2026-12-06 (13:30 PT)

**Run:** daily research, 7 desks fanned out in parallel. **Markets closed; latest close Fri Dec 4, 2026.** Research + input only — no git ops, no PRs, no code changes. Watchlist: SPY, QQQ, AAPL, MSFT, NVDA, TSLA. Lens: value investor — mispricings, intrinsic-value gaps, margin of safety. Labels: FACT = primary source + as-of; INFERENCE = stated logic from FACTs; UNVERIFIED = looked, could not confirm.

## The 5 most decision-relevant items

1. **FOMC Dec 9: the 25bp hike call holds — and December is now priced as done.** Desk 7 tally unchanged at 4 HIKE / 1 CUT / 5 NEUTRAL; no new prints since Dec 4. Kalshi Dec 25bp 96% (was 95%), FedWatch 25bp 95.6% (was 94.6%), 50bp tails cut on both. **January is the mover:** Kalshi Jan 25bp fell 62% → 56% after the payrolls CUT read, and futures-implied Jan (66.5%) runs 10pp above Kalshi (56.5%) — a real cross-venue disagreement on January, unlike December where venues agree within ~2pp. Decision Wed Dec 9, 2:00 PM ET. [FACT — Desk 7]
2. **No clean premium edge on the board; the binary event in the window is FOMC, not earnings.** Nov 5 has dropped out of the 20-day window, but Mon Nov 23 (NVDA reinstatement: NVDA +27.37%, QQQ +6.76%, SPY +4.60% that day) now drives 33–61% of 20-day realized variance on SPY/QQQ/NVDA/TSLA — all four WINDOW-CONTINGENT, no clean IV-vs-realized verdict until ~Dec 22. Only AAPL (IV ≈ RV, 1.01×) and MSFT (IV rich, 1.12× file / 1.37× live) have clean windows. Term structure humps at Dec 9 on every name — the market is pricing the FOMC decision; same avoid logic as earnings: do not sell premium into Dec 9 expecting a quiet print. [FACT — Premium desk]
3. **Hormuz: real hazard, unverified scale.** IRGC claims 8 tankers mined Dec 1–4 — none named, none independently verified; a U.S. official called the Dec 1 claims false. Separately, UKMTO confirmed a projectile strike on LNG tanker *Glasgow* Dec 3, and CENTCOM reported thwarting a mine-laying attempt. WTI spiked +4.87% Dec 1, then faded to $83.15 by Dec 4 on a +3.288M bbl EIA build (4th straight) and OPEC+ holding quotas. Curve stays backwardated; gold +4.29% on the week. Next hard catalysts: EIA Wed Dec 9, EIA natgas + WASDE Thu Dec 10. [FACT — Futures desk; Dec 4 crude closes conflict across sources, see §5]
4. **Dec 21 is a concentrated index-flow day for QQQ.** Nasdaq announced Dec 3 (verified at the primary source: Nasdaq press release / GlobeNewswire) that Anthropic, PBC (Nasdaq: ANT, IPO Nov 19 at $83) joins the Nasdaq-100 before the open Mon Dec 21 under Fast Entry; full reconstitution list lands after the close Fri Dec 11. JPMorgan estimates ~$12.7B of index-fund buying (secondhand). The same morning, S&P DJI's style-rule rewrite takes effect (announced Oct 23; momentum dropped from growth, value rebuilt on intangible-adjusted book + forward earnings + free cash flow; ≥$375B passive affected; pro forma files released Fri Dec 4). Mechanical reallocation, not mispricing — but a known flow/volatility date, and Dec 18 is quarterly expiry. [FACT — Parity desk; Anthropic verified primary, S&P corroborated across six secondaries]
5. **No watchlist earnings until the Jan 27–28 cluster; the only dividend events are the December ETF distributions.** Nasdaq calendar: zero watchlist rows Dec 7–20. Next reports: MSFT/TSLA Jan 27, AAPL Jan 28 (Zacks says Feb 4 — conflict, unresolved), NVDA Feb 24 (Finviz says Feb 17 — conflict). SPY ex-div Fri Dec 18 and QQQ ex-div Mon Dec 21, amounts still undeclared; SPY's ex-date coincides with Dec monthly expiry, so short Dec 18 SPY calls face early-assignment risk Thu Dec 17. Cash pay dates inside the window: MSFT $0.98 Dec 10, NVDA $0.25 Dec 23. No raises, cuts, or specials. [FACT — Earnings + Dividend desks]

---

## 1. Earnings Event desk

**Verdict: no watchlist earnings in the next 2 weeks (Dec 7–20, 2026) — FACT, verified on two bases.** Next single-name reports are all late January / February 2027; SPY/QQQ as ETFs have no earnings date at all. No earnings binary to price, no implied move to compute, no release to read this run.

| Symbol | Report date in window | Timing | Implied move | Historical avg move |
|---|---|---|---|---|
| SPY | None — ETF, no earnings report | n/a | n/a | n/a |
| QQQ | None — ETF, no earnings report | n/a | n/a | n/a |
| AAPL | None | n/a | n/a | UNVERIFIED (no event in window) |
| MSFT | None | n/a | n/a | UNVERIFIED (no event in window) |
| NVDA | None | n/a | n/a | UNVERIFIED (no event in window) |
| TSLA | None | n/a | n/a | UNVERIFIED (no event in window) |

**Verification basis — FACT:** Nasdaq earnings-calendar API (`api.nasdaq.com/api/calendar/earnings?date=YYYY-MM-DD`, pulled via curl Dec 6) returned rows for every trading day Dec 7–18 (11/45/39/38/6/7/6/11/22/11 rows) plus Dec 21 (9 rows, boundary check) — **zero** rows for any watchlist name. Corroborated by Dec 6 calendar snapshots listing the week's reporters (TOL, AZO, SNPS, AVGO, ADBE, COST, ORCL, MU, NKE) with no watchlist name among them.

**Next earnings after the window (context only; dates ESTIMATED / UNCONFIRMED — no company confirmation):**

| Symbol | Next report (est.) | Timing | Consensus EPS (est.) | Status |
|---|---|---|---|---|
| MSFT | Jan 27, 2027 | After close | $4.86 | WallStreetZen, MarketBeat, Zacks, Kalshi all Jan 27; outliers Jan 26 (TradingView) / Jan 28 (Finviz). Last report Oct 28: EPS $4.89 vs $4.72 est. |
| TSLA | Jan 27, 2027 | After close | $0.47–$0.51 (sources differ) | WallStreetZen, Zacks, YCharts, MarketBeat all Jan 27. Last report Oct 21. The $0.51 (Zacks) vs $0.47 range is UNVERIFIED as a single consensus. |
| AAPL | Jan 28, 2027 | After close | $2.91 | WallStreetZen, Wall Street Horizon (explicitly UNCONFIRMED), Nexqual, StockDecider all Jan 28. **Conflict:** Zacks lists Feb 4, 2027 ($2.94). Apple has not confirmed a date. Last report Nov 2. |
| NVDA | Feb 24, 2027 | After close | $2.79–$2.88 (sources differ) | TipRanks, Zacks both Feb 24, TBA/not confirmed. **Conflict:** Finviz lists Feb 17, 2027. Last report Nov 17: EPS $2.68 vs $2.47 est., revenue $115.84B. |

**Implied expected move:** N/A — no event in the window, so no event straddle to price. Implied moves off January/February expiries were NOT computed; that would misstate a 7–11-week move as an earnings move. Method for the Jan 27–28 cluster: (nearest-expiry ATM straddle mid) / underlying close, shown with the live chain pull at that time.

**Historical average earnings-day move:** UNVERIFIED — not computed this run; no verified historical-move series pulled from a primary source. **What would change it:** a verified series of prior earnings-day closes (Yahoo v8 chart, closes named) for the Jan 27–28 names, recomputed in the run that covers them.

**Watchlist-adjacent note (INFERENCE):** the week's material reports are all non-watchlist index heavyweights: AVGO + ADBE Dec 9 after close (AVGO implied move ±14.6% per FlashAlpha, Dec 6), COST Dec 10 after close, ORCL Dec 14 (±19.1% implied, FlashAlpha), MU + NKE Dec 17 after close. These can move SPY/QQQ through index weight — flag to the Premium desk as non-earnings event risk in SPY/QQQ options, not as earnings premium in any single watchlist name.

**Sources (as-of Dec 6, 2026):** Nasdaq earnings-calendar API, pulled Dec 6 ~13:30–13:50 PT, 217 rows across 11 dates, 0 watchlist rows. AAPL: wallstreetzen.com, wallstreethorizon.com, nexqual.com, zacks.com. MSFT: wallstreetzen.com, zacks.com, marketbeat.com. NVDA: tipranks.com, zacks.com, finviz.com. TSLA: wallstreetzen.com, zacks.com, ycharts.com. SPY/QQQ (no earnings): volradar.com, marketbeat.com. Week's calendar: tapeboard.com, calendarial.com, flashalpha.com.

**What would change this verdict:** a company-confirmed earnings date landing inside Dec 7–20 (none exists today), or a Nasdaq calendar revision adding a watchlist name. The AAPL Jan 28 vs Feb 4 and NVDA Feb 24 vs Feb 17 date conflicts need resolution against company confirmation before that run.

---

## 2. Dividend Opportunity desk

**Verdict — thesis:** the only dividend events that matter in the next four weeks are the two December ETF distributions — SPY ex Dec 18 and QQQ ex Dec 21, both with amounts still undeclared — plus two cash pay dates (MSFT $0.98 on Dec 10, NVDA $0.25 on Dec 23). **Evidence:** issuer schedules confirm both ex-dates; Nasdaq's calendar is silent on them (undeclared amounts); no single-name ex-date, raise, cut, or special falls in the window. **What would change it:** State Street or Invesco declaring the December amounts (watch Dec 17–18 for SPY, Dec 18 for QQQ), or an SPY Dec 31 excise distribution being confirmed. No dividend event here changes any watchlist name's margin of safety: yields run 0.31%–1.04%.

**Scope:** ex-dividend dates Dec 6, 2026 – Jan 3, 2027 (4-week window). Latest close Fri Dec 4, 2026.

### Upcoming ex-dividend dates in the window

| Symbol | Ex-date | Amount | Pay date | Status |
|---|---|---|---|---|
| SPY | Fri Dec 18, 2026 | **UNVERIFIED — not yet declared** | Fri Jan 29, 2027 | FACT (issuer schedule); amount declared closer to ex-date |
| SPY | Thu Dec 31, 2026 | **UNVERIFIED** | Fri Jan 29, 2027 | Potential excise distribution per State Street schedule — not confirmed, amount unknown |
| QQQ | Mon Dec 21, 2026 | **UNVERIFIED — not yet declared** | Mon Jan 11, 2027 | FACT (Invesco schedule); amount declared closer to ex-date |

No single-name ex-dates fall inside the window. Nasdaq's dividends calendar API returned **no watchlist rows on any weekday Dec 7, 2026 – Jan 2, 2027** (queried each business day; HTTP 200, empty rows) — a source limitation, not evidence of no dividends: both ETF distributions above are on the issuers' published schedules but carry undeclared amounts, which is evidently why Nasdaq's calendar does not yet list them. [FACT — Nasdaq API, pulled Dec 6 ~13:27 PT]

### Cash payments landing inside the window (ex-date already passed)

| Symbol | Ex-date (passed) | Amount | Pay date |
|---|---|---|---|
| MSFT | Thu Nov 19, 2026 | $0.98 | Thu Dec 10, 2026 |
| NVDA | Wed Dec 2, 2026 | $0.25 | Wed Dec 23, 2026 |

[FACT — Yahoo Finance v8 chart dividend events]

### Increases / cuts / specials

- **NVDA — increase, already in effect (flagged, not new this week):** board raised the quarterly dividend $0.01 → $0.25 on May 20, 2026, a +2,400% increase ((0.25−0.01)/0.01), first paid Jun 26, 2026; ex-dates Jun 4, Sep 10, Dec 2, 2026 all at $0.25. [FACT — Yahoo chart events; Motley Fool, May 21, 2026; Morningstar] Yield is still only ~0.72% at the Dec 4 close — the raise is a capital-return signal, not an income story. No further raise announced.
- **MSFT — no raise:** Dec 2, 2026 declaration holds the dividend flat at $0.98/qtr; next ex-date Feb 18, 2027, pay Mar 11, 2027 (outside window). [FACT — Finbold, Dec 4, 2026; MarketBeat] The Sep 15, 2026 raise ($0.91 → $0.98, +7.7%) is the operative increase.
- **AAPL — no raise:** last raise Apr 30, 2026, $0.26 → $0.27 (+3.8%), first ex May 11, 2026. Next ex-date not announced; cadence points to ~Feb 2027 (INFERENCE from the Feb/May/Aug/Nov pattern, not a declared date).
- **No cuts, no specials** announced on any watchlist name. TSLA pays no dividend. [FACT — no dividend events in Yahoo history]

### Consecutive-increase counts (per `dividend-count-standard.md`: initiation year = year 1, +1 per calendar year with an announced increase)

| Symbol | Count | Basis |
|---|---|---|
| MSFT | **24** | Desk-standard anchor: initiated 2003, Sep 15, 2026 raise to $0.98 is the 24th year. Note: MarketBeat shows "23 Years" under its own convention — reported as a conflicting third-party count, not adopted. |
| AAPL | **15** | Initiation 2012 + announced increases in each of 2013–2026 (incl. May 2026 raise to $0.27). Screeners cite 12–14 under different conventions — the 15 follows the desk standard's initiation-inclusive arithmetic, same as the MSFT anchor. |
| NVDA | **1** | 2026 raise only; payout was flat $0.01 for years before May 2026. Corroborated by MarketBeat ("increased its dividend for 1 year"). |
| TSLA | 0 | Never paid a dividend. |
| SPY / QQQ | N/A | Variable quarterly ETF distributions; not a streak. |

### Current run-rate yields (Dec 4, 2026 closes, Yahoo v8 chart)

| Symbol | Close (Dec 4) | Annualized | Yield |
|---|---|---|---|
| AAPL | $345.87 | $1.08 | 0.31% |
| MSFT | $450.00 | $3.92 | 0.87% |
| NVDA | $138.81 | $1.00 | 0.72% |
| SPY | $728.08 | $7.58 TTM (Mar 1.797 + Jun 1.904 + Sep 1.889 + Dec-25 1.993) | 1.04% |
| QQQ | $654.41 | $3.09 TTM (0.733 + 0.813 + 0.751 + 0.794) | 0.47% |
| TSLA | $410.65 | $0 | — |

All yields recomputed from the closes and amounts named above. [FACT]

### Cross-desk note (Premium desk)
SPY's Dec 18 ex-date coincides with December monthly options expiry (third Friday). Holders short Dec 18 SPY calls face early-assignment risk on Thu Dec 17, the day before entitlement is established — the distribution, though only ~$1.90/share (~0.26% of price), exceeds the remaining time value on many near-the-money calls. [FACT on dates — State Street schedule, revised Nov 17, 2026; assignment risk is INFERENCE from American-style exercise mechanics]

### Conflicts / UNVERIFIED items
- **QQQ pay date and amount:** Invesco-schedule sources say pay Jan 11, 2027, amount not yet declared. Aggregators conflict — dripcalc lists $0.7941 "declared" with pay Dec 28, 2026; DividendMax also says pay Dec 28; DivTrkr says pay Jan 7, 2027. The issuer-schedule version (Jan 11, undeclared) is reported as FACT; the $0.7941 / Dec 28 claims are UNVERIFIED (no issuer confirmation found).
- **SPY ex-date:** one AI-generated secondary (TipRanks) says ex Dec 17 / record Dec 18; State Street's schedule (via multiple sources) says ex and record both Dec 18. Reporting Dec 18; the Dec 17 variant is noted, not adopted.
- **SPY Dec 31 excise distribution:** listed as "potential" on State Street's schedule; whether it occurs and its amount are UNVERIFIED.

**Sources (as-of Sun Dec 6, 2026 ~13:30 PT unless noted):** Yahoo Finance v8 chart (`query2.finance.yahoo.com/v8/finance/chart/{AAPL,MSFT,NVDA,TSLA,SPY,QQQ}?events=div`) — dividend events + Dec 4 closes; pulled Dec 6 ~13:27 PT. Nasdaq dividends calendar API (`api.nasdaq.com/api/calendar/dividends?date=YYYY-MM-DD`) — every weekday Dec 7, 2026–Jan 2, 2027; all HTTP 200, no watchlist rows. Nasdaq per-symbol dividend history endpoint returned HTTP 400 for AAPL/MSFT/NVDA (both assetclass=stock and etf) — fallback to Yahoo + web, noted. MSFT: finbold.com, zacks.com. NVDA: fool.com, morningstar.com. AAPL: smarterdividends.com, dividendcanary.com. SPY: worldmoneyroadmap.com (State Street 2026 schedule), traderalpha.markets. QQQ: financialregulationcourses.com, structurex-indicator.com (both citing Invesco's 2026 ETF dividend calendar). Count standard: `~/workspace/hedge-desk-research/dividend-count-standard.md`.

---

## 3. Overnight Premium desk (IV)

**Question:** Where is implied vol vs realized vol on the watchlist, is any IV-vs-realized verdict clean, and is premium priced into a binary event?

### Base file (STALE — labeled, within guard)
- Source: `~/workspace/hedge-desk-research/nightly/2026-12-05-iv-inputs.json`, **as_of 2026-12-05T14:54:29-07:00** (~22.5h old at run start, inside the 26h freshness guard). [FACT]
- **Expiry-day guard did NOT trip:** ATM IVs printed 6/6 on the Dec 7 expiry (DTE 2 at pull). The Nov 20/23/25/27 nulls were Friday-expiry pulls; this pull used the next Monday expiry. [FACT]
- Failure noted in file: repo `options_failover` unavailable (clone on a branch without it); legacy Yahoo-only pull used. [FACT]
- Realized window: 2026-11-06 to 2026-12-04. **Nov 5 crash day HAS dropped out of the window** — the rotation predicted on Dec 3 happened. [FACT]
- **New driver: Mon Nov 23, 2026** (NVDA reinstatement day), verified by recomputation from Yahoo v8 daily closes: SPY +4.60%, QQQ +6.76%, NVDA +27.37%, TSLA +10.85% that day. Second driver: Fri Nov 20 (SPY −3.71%, NVDA −15.09%). Nov 20+23 together = ~60% of SPY's 20d variance. Nov 23 stays in the 20d window until ~Dec 22. [FACT — recomputed; shares match file within 0.5pp on the file's 19-return convention vs the 20-return check]

### Per-symbol table (file = Fri Dec 5 post-close, STALE; live = Sun Dec 6 ~13:30 PT Yahoo v7 cookie+crumb pull, Dec 7 expiry, DTE 1)

| Symbol | ATM IV (file) | ATM IV (live Sun) | 20d RV | Max 1-day var share / driver | Window-contingent | Verdict |
|---|---|---|---|---|---|---|
| SPY | 13.80% | 16.90% | 28.38% | 36.8% / Nov 23 | **YES** | WINDOW-CONTINGENT — no clean verdict |
| QQQ | 22.41% | 27.45% | 43.68% | 33.6% / Nov 23 | **YES** | WINDOW-CONTINGENT — no clean verdict |
| AAPL | 19.37% | 23.73% | 19.12% | 22.0% / — | No | IV ≈ RV (1.01×) — at parity, no edge |
| MSFT | 30.10% | 36.87% | 26.95% | 21.1% / — | No | IV > RV (1.12× file, 1.37× live) — modestly rich; elevated for MSFT |
| NVDA | 65.93% | 80.74% | 129.05% | 60.6% / Nov 23 | **YES** | WINDOW-CONTINGENT — flips with the jump removed (see below) |
| TSLA | 34.32% | 42.04% | 63.25% | 39.8% / Nov 23 | **YES** | WINDOW-CONTINGENT — no clean verdict |

- **IV rank: UNVERIFIED for all six** — no IV history available from free sources; no rank computed, none guessed. [FACT — absence]
- **Live-vs-file gap: live Sunday ATM IVs run 3–15pp above Friday's file on all six names** (SPY +3.1pp, QQQ +5.0pp, AAPL +4.4pp, MSFT +6.8pp, NVDA +14.8pp, TSLA +7.7pp). [FACT] Cause is INFERENCE: Sunday quotes are Friday's stale marks with wide spreads and DTE compressed 2→1; treat live levels as indicative only, not executable. Do not trade off the live prints.
- **Straddle cross-check (CFA rule):** ATM straddle-mid implied vol exceeds Yahoo's per-option IV by +6.8pp (SPY) to +33.5pp (NVDA) on all six — a material disagreement. Per the technique standard, **both IV sets are marked UNVERIFIED for a clean level verdict**; the gap is consistent with wide/stale Sunday bid-ask plus DTE≈1 compression amplifying small price differences. The file's Friday post-close IVs remain the best-dated levels; the live pull is the supplement, not a replacement.

### What the jump does to the verdicts (recomputed from Yahoo v8 closes)
- Ex–Nov 23 RV: SPY 22.1%, QQQ 35.7%, NVDA 69.0%, TSLA 51.9% (vs headline 27.8/42.8/126.6/62.8% on the 20-return recomputation). Ex–Nov 20+23 RV: SPY 18.3%, QQQ 29.4%, NVDA 51.9%, TSLA 42.1%. [FACT]
- Even ex-jump, IV sits below RV on SPY/QQQ/TSLA — but with two of 20 days still driving 45–60% of variance, no "IV cheap" call is issuable. [INFERENCE]
- **NVDA is the tell:** headline RV 129% says IV (66%) looks cheap; ex–Nov 20+23 RV 51.9% says IV (66%) looks rich. The verdict flips entirely on which days you include — the definition of window-contingent. No clean NVDA verdict until ~Dec 22. [FACT + INFERENCE]

### Term structure (live Sun pull, ATM IV by expiry)
- SPY: Dec 7 16.9% → Dec 8 18.4% → Dec 9 20.0% → Dec 10 21.1%. QQQ: 27.5% → 30.2% → 32.5% → 33.2%. [FACT]
- AAPL/MSFT/NVDA/TSLA hump at Dec 9 or Dec 11, then decline (e.g. NVDA Dec 9 87.7% → Dec 14 73.9%; MSFT Dec 11 43.2% → Dec 14 37.9%). [FACT]
- **INFERENCE:** the near-term upward slope / Dec 9 hump prices the **Dec 9 FOMC decision** (Desk 7's Dec 9 25bp hike call), not earnings. Premium into a known binary event — same avoid logic as earnings: do not sell premium into Dec 9 expiry expecting a quiet print.

### Earnings in window — none
- File `next_earnings`: null for all six. [FACT] NVDA reported Nov 17; AAPL/MSFT/TSLA reported late Oct; next prints are late Jan / Feb. No earnings-avoid flag this week. The binary event in the window is FOMC Dec 9. [FACT + INFERENCE]

### Elevated-IV flags
- **MSFT — flagged:** 30.1% file / 36.9% live ATM IV vs 27.0% realized, on a CLEAN window — the only clean-window name where IV is rich. [FACT]
- **NVDA — flagged but WINDOW-CONTINGENT:** 65.9%/80.7% ATM IV is the highest on the board in absolute terms, but the verdict is unissuable until the Nov 23 jump ages out (~Dec 22). [FACT]
- SPY/QQQ/TSLA: no elevated-IV flag issuable — IV-vs-RV reads are window-contingent and live levels are UNVERIFIED weekend marks.

### Verdict (thesis / evidence / what would change it)
- **Thesis:** No clean premium edge on the board this week. The two clean windows (AAPL at parity, MSFT modestly rich) are the only issuable reads; the other four names are hostage to the Nov 23 reinstatement spike.
- **Evidence:** File as_of Dec 5 14:54 PT (STALE, in-guard); Nov 23 drives 33–61% of 20d variance on SPY/QQQ/NVDA/TSLA; NVDA's verdict flips sign when the jump is removed; straddle-vs-per-option IVs disagree materially on Sunday marks.
- **What would change it:** (1) Dec 9 FOMC passing without a vol event would let Dec 9/11 term-structure premium decay; (2) Nov 23 aging out of the 20d window ~Dec 22 restores clean IV-vs-RV verdicts on SPY/QQQ/NVDA/TSLA; (3) a weekday (live-market) IV pull resolving the straddle/per-option disagreement.

**Sources:** `~/workspace/hedge-desk-research/nightly/2026-12-05-iv-inputs.json` (as_of 2026-12-05T14:54:29-07:00). Yahoo Finance v7 options, cookie+crumb, Sun 2026-12-06 ~13:30 PT — query2.finance.yahoo.com/v7/finance/options/{SPY,QQQ,AAPL,MSFT,NVDA,TSLA}. Yahoo Finance v8 chart daily closes (return/variance recomputation) — query2.finance.yahoo.com/v8/finance/chart/{SPY,QQQ,NVDA,TSLA}?range=1mo&interval=1d. Technique: `~/workspace/custom-skills/local-cfa-financial-analysis/SKILL.md` (references/derivatives_options.md: straddle-IV cross-check, term-structure read, parity outranks model).

---

## 4. Open Quant/AI Model Lab

**Sweep coverage [FACT, run this session]:** arXiv API queried for all nine q-fin categories (PR, MF, ST, RM, GN, CP, TR, PM, EC) for submissions Dec 5–6, 2026 — **0 new submissions** (weekend; arXiv announces Mon–Fri). Control query confirmed the date filter works (Dec 3–4 returned the known papers). cs.AI / cs.LG / stat.ML finance-keyword sweep Dec 4–6 — 0 hits. SSRN leg via ml-quant Dec-4 issue (No. 142, "December 2026, Week 1") and web search. TSMOM gate read Dec 2 reviewed — nothing here duplicates it. The Nov 27 three-build sequence (purged harness → LOO vol → TSMOM gate) is **not** re-proposed. All quantitative claims below are source-reported from abstracts read at source via the arXiv API and are **UNVERIFIED** beyond the abstract (no full-paper read, no code verification).

**Bottom line:** a thin weekend sweep — 2 WATCH and 2 ARCHIVE. Top item is AutoAlphaBench: it supplies the evaluation protocol the desk needs for any LLM-agent signal work, and pairs directly with the #471/#472 lookahead evidence already on WATCH.

### New candidates (appended to `quant-lab-ledger.md` as #568–571 this run)

| # | Candidate | Score | Disp. | Why |
|---|---|---|---|---|
| 568 | Deng et al. — "AutoAlphaBench: Can an Agent Find Alpha that Survives the Future?" (arXiv:2611.37610v2, 27 Nov 2026, cs.AI) | 57 | WATCH | Benchmark for whether LLM agents can *choose* durable signals, not just backtest human-given hypotheses. Model rankings flip under independent hypothesis selection (Opus 5.5 first in Provided-Hypothesis, last in Free); cascaded selection gives greater factor diversity, lower mean factor quality, smaller max drawdowns with lower excess returns — source-reported, UNVERIFIED beyond abstract. Directly tests the failure mode behind #471/#472 (lookahead / memorized edge) in agent form. Scorer: signal 4 / data 3 / impl 3 / risk 4 / cred 3, reproducible False. Re-check: full-paper read; apply its Provided/Guided/Free/Cascaded protocol as a Build 1 harness acceptance test for any future agent-discovered signal. |
| 569 | Dhan/Natarajan — "VolSDEFactor: Learning Symbolic Factors for Stochastic Volatility Forecasting" (arXiv:2612.03947v1, 2 Dec 2026, q-fin.CP) | 54 | WATCH | Vol forecasting for the Premium desk — symbolic factors parameterizing an Ornstein-Uhlenbeck vol process; interpretable factors, a plus over black-box vol models. Highest mean IC/ICIR and lowest QLIKE vs ten baselines across four Chinese equity universes, 97% fewer formula-discovery attempts — source-reported, UNVERIFIED beyond abstract. Transfer to SPY/QQQ single-name vol UNVERIFIED (Chinese equities only). Scorer: signal 4 / data 3 / impl 3 / risk 3 / cred 3, reproducible False. Re-check: full-paper read; desk test — refit the symbolic-factor + OU pipeline on SPY/QQQ realized vol vs the desk's HAR baseline. |
| 570 | Peri et al. — "Augmenting LSTM performance on financial time series forecasting via architecture search" (arXiv:2612.01811v2, 1 Dec 2026, q-fin.TR) | 39 | ARCHIVE | NAS-matched LSTM equals ad-hoc architectures (e.g. DeepLOB) on LOB/time-series data — source-reported, UNVERIFIED beyond abstract. No desk transfer: LOB data, not the desk's daily vol/earnings work. Below the 45 band floor. Scorer: signal 2 / data 2 / impl 2 / risk 2 / cred 3, reproducible False. |
| 571 | ter Horst et al. — "Reconstructing firm-level production networks through cross-country transfer learning" (arXiv:2612.01820v1, 1 Dec 2026, econ.GN) | 42 | ARCHIVE | Cross-country firm-level production-network reconstruction (Ecuador VAT → Japan FPN, 3.4M/4.8M links) — source-reported, UNVERIFIED beyond abstract. Supply-chain shock propagation is a Desk 5 theme in principle, but this is network-reconstruction methodology with no market pricing and no tradable signal. Below band floor. Scorer: signal 2 / data 3 / impl 2 / risk 2 / cred 3, reproducible False. |

### Prior ledger items — status changes
**No change.** Re-checked this run: #470 Zhang superhedging (arXiv:2612.01659, still v1, updated 2026-12-01); #472 Wang rta-bench (arXiv:2611.22177, still v1, updated 2026-11-17; also re-checked Dec 5); #469 Bates American puts (arXiv:2611.39031, still v1). #471 Chen/Pu (SSRN 7728739) — no new version found. #564 Isik et al. "AI Trading Agents and Price Discovery" is the same paper as the ml-quant Dec-4 "Information Acquisition and Price Discovery in Agentic Trading Markets" listing — already logged, not a new candidate.

### Considered and skipped (not scored)
Dec-4 ml-quant SSRN items with no desk transfer and off-watchlist: crypto perpetual-futures market making, crypto funding/factor returns, "Smart Money in Cryptocurrencies," direct-lending index from SEC data. All other Dec-4 issue items (Pellathy 0-DTE #507, CASR, Long Memory and Crash Risk, Benchmarking Deep Hedging, HARP-Net, Financial Chaos Index, Correlated Errors, Auditing Backtests with Execution Contracts, Language Models Predict Earnings Call Language, Contract Rolls, etc.) were already in the ledger — not re-surfaced.

**Sources:** arXiv API (arxiv.org/abs/2611.37610, /2612.03947, /2612.01811, /2612.01820); ml-quant Dec-4 issue No. 142; ledger `~/workspace/hedge-desk-research/quant-lab-ledger.md` (#568–571 appended this run; 571 rows).

---

## 5. Weather / War / Logistics Futures Event desk

**As-of: Sun Dec 6, 2026 (markets closed; latest close Fri Dec 4). All futures levels from a Yahoo v8 chart pull run this session unless stated otherwise.**

### Catalyst triage

| # | What | When | Source | Market relevance |
|---|---|---|---|---|
| 1 | **Hormuz mine claims escalate — IRGC claims 3 more tankers struck mines overnight Dec 3–4**, 2 more turned back; total 8 tankers claimed mined in 4 days (3 on Dec 1, 2 late Dec 1, 3 on Dec 4). No ship named, no flag/owner/crew/casualty data in any statement. | Dec 1–4, 2026 | IRGC Navy via Iranian state media, carried by Reuters Dec 1–2; oilprice.com Dec 4; safety4sea Dec 4 | Direct threat to the world's largest crude chokepoint (~1/5 of globally traded oil). Market is pricing the claims as real despite non-verification: WTI +4.87% / Brent +4.81% on Dec 1, largest one-day gains since September. |
| 2 | **Claims UNVERIFIED by independent sources.** Reuters/AP unable to independently verify either round; a U.S. official told ABC News the Tuesday claims were false; UKMTO issued no corresponding alerts for the mine claims. | Dec 1–4 | Reuters via lapost.com Dec 2; oilprice.com Dec 4 | FACT: the claims are unverified. Do not treat "8 tankers mined" as confirmed physical damage. |
| 3 | **Separate, corroborated incident: LNG tanker *Glasgow* struck by a projectile while leaving Hormuz** (UKMTO report, Dec 3). CENTCOM reported thwarting an Iranian mine-laying attempt in the strait. | Dec 3 | UKMTO via oilprice.com; safety4sea Dec 4 | FACT (UKMTO/CENTCOM-sourced): the hazard is real even if the IRGC's tanker tally is not confirmed. |
| 4 | **Strait remains closed; Tehran sets high bar for reopening.** Iran closed Hormuz after Israel/U.S. attacks in late Feb 2026; SNSC head Mohsen Rezaei: strait stays closed until all seven of Iran's conditions are met, incl. lifting the U.S. naval blockade of Iranian ports and ending the war. | Stated Dec 4 | Reuters via lapost.com; rigandrefinery.com Dec 4 | No near-term reopening path. Physical flows continue via the U.S.-protected southern route near Oman, which Tehran calls unauthorized. |
| 5 | **Gulf export strain is measurable.** UAE crude + condensate exports fell to 3.15M b/d in Nov vs 3.86M in Oct (−18.4%, recomputed). Gulf exports overall stayed above 80% of pre-war levels in Nov, edging down from Oct. | Nov 2026 | tradingnews.com Dec 2 (tanker-tracking data) | FACT (as reported): physical supply is impaired but not shut off — consistent with a $5–10/bbl risk premium, not the $30+ spikes seen in April. |
| 6 | **Houthis still attacking Saudi energy infrastructure** — Saudi-led coalition intercepted 2 cruise missiles + 6 drones on Tue Dec 1. | Dec 1 | tradingnews.com Dec 2 | Second front on the world's largest crude exporter, at a moment Gulf replacement capacity matters most. |
| 7 | **EIA Weekly Petroleum Status Report — bearish build.** Commercial crude +3.288M bbl to 422.194M (vs +1.0M expected; 4th straight weekly build); Cushing −0.59M to 25.023M; SPR −3.007M to 270.458M — lowest since 1982; gasoline +1.138M to 218.820M (vs +2.2M exp); distillate +1.193M to 106.809M (vs +1.6M exp); refinery utilization 97.8%; production 14.088M b/d (+23k); net imports −0.999M b/d to 1.982M b/d. | Released Wed Dec 2, 10:30 ET, week ending Nov 27 | EIA via oilpriceapi.com / tradexnews / XTB Dec 2 | Ample U.S. supply offsets Hormuz premium — the main reason crude faded after the Dec 1 spike. Next EIA: Wed Dec 9. |
| 8 | **EIA natural gas storage: −24 Bcf** to 3,834 Bcf (vs −22 Bcf expected; 5-yr-avg draw 40 Bcf). Storage +96 Bcf (+2.6%) vs 5-yr avg, −91 Bcf (−2.3%) vs year ago. LNG feedgas near record: 19.9 bcfd early Dec, daily record 20.7 bcfd Nov 27 (Rystad). | Released Thu Dec 3, 10:30 ET, week ending Nov 27 | EIA via finobird / greenernumbers / Reuters Dec 3–4 | Smaller-than-normal draw + record LNG pull = balanced-to-loose winter setup; mild-weather forecasts capped the rally. Next storage report Thu Dec 10. |
| 9 | **OPEC+ Nov 29 ministerial: no 2027 deal.** Current targets held unchanged through Q1 2027; capacity assessment postponed (Iraq objected to its ~4.9M b/d estimate; Kazakhstan joined); 2M b/d voluntary cuts (since 2022) extended to end-Q1 2027; final 2027 quotas deferred to June 6, 2027 meeting (or earlier). Dec quotas for the 7 core members unchanged at ~31.01M b/d combined. | Nov 29 + Dec 2–3 reporting | petronews24 Dec 2–3; Reuters via dailyadvent; weex.sh | No incremental official supply relief while Gulf shipping is disrupted; the 2027 framework fight is the live catalyst, next checkpoint June 2027. |
| 10 | **Next USDA WASDE: Thu Dec 10, 12:00 ET.** Nov 10 WASDE cut U.S. corn yield to 179.6 bu/acre (from 181.2) and the crop to 15,893M bu (from 16,034M); world wheat stocks 280.82 Mt, corn 281.94 Mt. December WASDE usually moves export/world lines, not the U.S. crop. | Scheduled Dec 10 | USDA WASDE calendar (usda.gov); agronews Nov 11 | Grains' next scheduled catalyst; corn weekly options expire Wed Dec 9 (before the release), Thu Dec 10 weekly expiry straddles it. |
| 11 | **NYT reported U.S.–Iran fighting more intense than the Pentagon acknowledged** (per Phil Flynn Energy Report summary, Dec 4). | Dec 4 | Secondhand via alpha-maven Dec 4 | SPECULATION-grade: I have not read the NYT piece; treat as an unverified press claim, not a fact. |

### Futures curve reads — Yahoo v8 chart pull, closes Dec 1–4, 2026

| Contract (front month) | Dec 1 | Dec 2 | Dec 3 | Dec 4 | Dec 3→4 | Dec 1→4 |
|---|---|---|---|---|---|---|
| WTI crude CL=F (Jan 27) $/bbl | 86.41 | 86.99 | 84.36 | **83.15** | −1.43% | −3.77% |
| Brent BZ=F (Feb 27) $/bbl | 94.79 | 95.33 | 92.94 | **91.63** | −1.41% | −3.33% |
| Natgas NG=F (Jan 27) $/MMBtu | 3.48 | 3.55 | 3.66 | **3.58** | −2.19% | +2.87% |
| Gold GC=F $/oz | 3,627.70 | 3,679.50 | 3,770.90 | **3,783.30** | +0.33% | +4.29% |
| Corn ZC=F ¢/bu | 446.00 | 449.00 | 450.00 | **460.25** | +2.28% | +3.19% |
| Soybeans ZS=F ¢/bu | 1,271.00 | 1,273.25 | 1,262.00 | **1,258.00** | −0.32% | −1.02% |
| Wheat ZW=F ¢/bu | 564.50 | 564.50 | 561.50 | **584.50** | +4.10% | +3.54% |

All % changes recomputed from the closes above (simple returns). Source: Yahoo Finance v8 chart, pull run Sun Dec 6, 21:27 UTC; closes are the Dec 1–4, 2026 settlements.

**Curve shape [FACT, same pull]:** WTI is **backwardated** — Jan 27 $83.15 > Feb 27 $82.05 > Mar 27 $80.92 (Jan–Feb spread +$1.10, Feb–Mar +$1.13). Natgas is also prompt-premium: Jan 27 $3.58 vs Feb 27 $3.13 (+$0.45). Brent Feb 27 $91.63 vs WTI Jan 27 $83.15 → Brent–WTI spread $8.48.

**Data-quality flag [FACT]:** the Dec 4 crude closes conflict across sources. Yahoo's pull gives WTI $83.15 / Brent $91.63; a second source (Phil Flynn Energy Report, Dec 4) printed WTI $83.72 / Brent $92.15; a third (oilprice.com, Dec 4) printed WTI $82.39 / Brent $90.73. All three agree on direction (down) and on the Dec 3 closes ($84.36 / $92.94, cross-checked). The exact Dec 4 settle level is therefore **UNVERIFIED across sources** — use the Yahoo series for consistency, do not cite a single Dec 4 level as settled fact without the conflict note. The Dec 1–3 closes are corroborated on two bases each.

### Facts vs. inference

**FACT:** (1) IRGC claims 8 tankers mined Dec 1–4, none identified, none independently verified; U.S. official called the Dec 1 claims false. (2) UKMTO confirmed a projectile strike on LNG tanker *Glasgow* Dec 3. (3) Hormuz closed since late Feb; reopening conditioned on 7 Iranian demands. (4) EIA crude build +3.288M bbl (4th straight), SPR at 270.458M — lowest since 1982. (5) EIA natgas −24 Bcf, storage 2.6% above 5-yr avg. (6) OPEC+ held Dec quotas, deferred 2027 framework to June 2027, extended 2M b/d cuts to end-Q1 2027. (7) WASDE next Thu Dec 10, 12:00 ET. (8) WTI curve backwardated; gold +4.29% on the week; wheat +4.10% on Friday alone.

**INFERENCE:** The market is trading the Hormuz claims as a $5–10/bbl war premium (tradingnews.com's framing, consistent with the Dec 1 spike then fade as the EIA build and surplus narrative reasserted), not a physical shutoff — Gulf exports above 80% of pre-war levels support that read. The backwardated WTI curve prices near-term tightness/risk over later supply, consistent with the war premium coexisting with the IEA surplus assessment. Gold's +4.29% week reads as a safe-haven bid on the same escalation. Wheat's +4.10% Friday jump is unexplained by any catalyst found — cause UNVERIFIED (WASDE positioning ahead of Dec 10 is a plausible but unconfirmed driver).

**SPECULATION:** Whether the IRGC escalates to a wider mine campaign (which would reprice crude sharply higher) or the claims prove to be information operations (which would unwind the premium). No evidence in hand discriminates; watch UKMTO alerts and named-vessel reporting, not IRGC tallies.

### Verdict
**Thesis:** The tape's dominant futures catalyst is the Hormuz mine campaign — real hazard (UKMTO-confirmed projectile strike), unverified scale (8 claimed tankers, zero named). **Evidence:** Dec 1 spike (+4.9% WTI) then a two-day fade on a 3.3M-bbl EIA build and OPEC+ holding quotas; backwardated crude curve and +4.3% gold say the market still pays for near-term war risk while U.S. supply stays ample. **What would change it:** a named, independently verified tanker casualty or a UKMTO closure advisory (escalation), or a verified debunking plus a Hormuz reopening signal (premium unwind). Next hard catalysts: EIA petroleum Wed Dec 9, EIA natgas + WASDE Thu Dec 10, FOMC Dec 8–9.

---

## 6. Box / Parity Observer

**Two material methodology items; no parity violation found.**

### 1. S&P DJI rewrites U.S. growth/value style rules — effective Dec 21, 2026 [FACT]
- **What:** S&P Dow Jones Indices announced consultation results **Oct 23, 2026**: growth score drops 12-month price momentum entirely (growth now = 3-yr EPS change/price + 3-yr sales-per-share growth); value score rebuilt — intangible-adjusted book-to-price replaces traditional book-to-price, earnings-to-price becomes the average of trailing and 1-yr forward earnings, sales-to-price retained, and free-cash-flow-to-price added as a fourth factor (FCF factor excluded for real estate, banks, insurers, mortgage REITs and certain financials). Applies to all S&P U.S. Style Indices incl. Pure Style.
- **Timing:** Takes effect at the annual reconstitution **before market open Mon Dec 21, 2026**; pro forma files released **Fri Dec 4, 2026** (within the last 2 weeks).
- **Scale:** ≥$375B in passive funds track the affected indices (Bloomberg Intelligence, James Seyffart). IVW ~$77B, SPYG ~$57B, IVE ~$50B.
- **Why it matters here:** Watchlist growth names (AAPL, MSFT, NVDA) sit in the style baskets being re-ranked; the Dec 21 reconstitution forces mechanical reallocation between growth/value ETFs — a known, dated flow event, not a mispricing. **Relevance to parity: none — this is index construction, not an arbitrage break.**
- **Sources:** S&P DJI consultation results Oct 23, 2026, via TradingView/Benzinga (tradingview.com/news/benzinga:b353d12e7094b:0) and NextFin (nextfin.ai/en/news/growth-value-stocks-reshuffle-sp-new-rules-cef5ee6160); corroborated in synthesis across six independent secondaries (etf.net, webull.com, goodman-macro.com, whatsonwallstreet.com) agreeing on all details; pro forma date Dec 4 per Benzinga piece.
- **Related [FACT]:** FTSE Russell is running a parallel consultation on its 50/50 growth-value split (tech-dominance driven); comment period closes **Dec 11, 2026**. No decision yet — WATCH, not actionable.

### 2. Nasdaq-100: Anthropic joins Dec 21, 2026 under Fast Entry [FACT — verified at primary source in synthesis]
- **What:** Nasdaq announced **Dec 3, 2026** that Anthropic, PBC joins the Nasdaq-100 before the open **Mon Dec 21, 2026**, via the Fast Entry provisions (effective May 1, 2026) — first trade Nov 19, 2026; seasoning waived for a new listing ranking top-40 by full market cap with ≥$5M average daily value traded. Ticker ANT; IPO priced $83/share.
- **Timing:** Full annual reconstitution results (all other additions/removals) announced **after the close Fri Dec 11, 2026**; changes effective Dec 21 — same date as the S&P style reconstitution and the Dec 18 quarterly expiry, so Dec 21 is a concentrated index-flow day for QQQ.
- **Verification note (parent):** the desk agent sourced this via aiincontext.com; the parent verified it against the primary source before carrying it as FACT — Nasdaq's own press release, Dec 3, 2026 (nasdaq.com/press-release/anthropic-pbc-join-nasdaq-100-indexr-inclusion-coincide-annual-december; GlobeNewswire, source: Nasdaq, Inc.). One secondary (cryptobriefing) states the reconstitution takes effect Dec 18 — that conflicts with Nasdaq's own release and is NOT adopted. JPMorgan's estimate of ~$12.7B of index-fund buying is secondhand (stockanalysis.com citing JPM; dealroom.co cites ~$12B) — carry as an estimate, not a settled figure. Prior record: an Anthropic IPO claim was carried as fact in nightly briefs before being withdrawn (Sentry W48) — this item is now verified at the primary source and stands on that basis, not on the earlier record.
- **Sources:** Nasdaq press release Dec 3, 2026 (nasdaq.com; globenewswire.com/news-release/2026/12/04/3415341/0/en/); WSJ, Barron's, Motley Fool, stockanalysis.com, dealroom.co corroborating.

### 3. S&P DJI MegaCap consultation — no change [FACT]
- S&P DJI concluded its consultation on MegaCap treatment with **no changes** to S&P 500 / MidCap 400 / SmallCap 600 eligibility (12-month seasoning, financial-viability screens, 0.10 minimum IWF all retained; no market-cap-based exceptions). Source: S&P DJI via PRNewswire/Earnings Whispers (beta.earningswhispers.com/article/SPGI/2606046716). One line: the door stays shut for fast-tracked mega-cap index entry via S&P — Nasdaq's Fast Entry is the only accelerated route.

### 4. Parity check — no violation [FACT, as of Nov 27 close]
- **Put-call parity (SPY):** EarningsNow (published Nov 28, 2026; Cboe delayed chain, Nov 27 close) — SPY Dec 4 expiry: K + C − P held at **$728.73–$728.76 across five strikes (726–730)**, a 3-cent band. The forward ($728.74) sat 42 cents above the $728.32 close — dividend/financing, not a violation. Where the check breaks down (e.g. Dec 18 720 call, $2.50-wide market), the midpoint is a guess, not a signal. Source: earningsnow.app/blog/the-strike-where-call-and-put-cost-the-same
- **Box spreads (SPX):** Independently measured Nov 12, 2026 from CBOE's delayed feed (33 clean expiries, R² = 1.0000 on gated rows): short end **3.86%** vs SOFR 3.89% and 13-wk T-bill 3.94%; long end (435 days) **5.16%**, i.e. SOFR + ~120bp of dealer rent. Haven's published 1-yr SPX box rate **5.03% as of Dec 4, 2026**. Boxes price as synthetic bonds on the risk-free curve — no exploitable violation; the spread over SOFR is funding/dealer cost, not arbitrage. Sources: blog.solvinc.io/posts/box-spread-financing-spx-rate-scanner/ ; haven.finance/learn/what-is-an-spx-box-spread
- **No new published parity-violation analysis** in the last ~2 weeks. The arXiv paper "The Cost of a Free Lunch" (Shin, May 26, 2026) documents a ~37bp median carry gap on S&P 500/Russell 2000 options, but it is dated May 2026 — not new; noted for the ledger only, no action.

### Desk verdict
- **No tradeable parity/box mispricing identified.** Parity holds where quotes are tradeable; box rates sit on the funding curve.
- **Watch item:** Dec 21, 2026 — S&P style reconstitution + Nasdaq-100 annual reconstitution (incl. Anthropic) take effect the same morning; full Nasdaq-100 list lands after the close Dec 11. Mechanical index flows, not parity breaks — flag to the Premium desk only as a known volatility/flow date.
- **What would change it:** A published parity residual outside transaction-cost bands on SPY/QQQ/SPX chains, or a new CBOE/S&P methodology document — none found in this sweep.
- **Checked:** S&P DJI style + MegaCap consultations, Nasdaq-100 reconstitution/Fast Entry, CBOE box-rate indices, SPY put-call parity (Nov 27 chain), SPX box-spread curve (Nov 12 measurement, Dec 4 Haven rate), arXiv parity literature.

---

## 7. Bonds & Rates desk (Desk 7 — consolidated deliverable)

**Question in one sentence:** Does the Dec 9 FOMC still hike 25bp after a quiet weekend with no new data prints? **Answer: yes — nothing changed since Dec 4; tally holds 4 HIKE / 1 CUT / 5 NEUTRAL; call holds.** Full section saved to `~/workspace/goals/hedge-desk-daily-research/hidden_files/desk7-rates-2026-12-06.md`; the consolidated doc `desk7-core-indicators.md` header is updated to record the Dec 6 confirmation (tally unchanged).

Labels: FACT = primary source + as-of; INFERENCE = stated logic from FACTs; UNVERIFIED = looked, could not confirm.

### 1. Rates table (FACT — repo module + independent FRED CSV re-pull, this session)

Module run: `cd ~/workspace/github/hedge-desk && python3 -c "from hedge_desk import rates_desk; ..."` — mode **REAL_FRED_RATES**, `as_of` 2026-12-06, schema `hedge-desk-rates-desk-1.0.0`. Direct FRED CSV re-pull (fred.stlouisfed.org/graph/fredgraph.csv, this session) returned identical DFF/DGS2/DGS10/SOFR/EFFR values. **FRED daily series latest observation is Dec 3, not Dec 4** — DGS/DFF/SOFR/EFFR Dec 4 observations are not yet published (expected Mon Dec 7). The module's Dec 3 latest is therefore current, not stale.

| Read | Value | As-of | Change |
|---|---|---|---|
| EFFR (DFF) | **3.89%** | Dec 3, 2026 (FRED) | Flat vs Dec 2 (3.89%); +0.01pp vs Oct 5 baseline 3.88% (module window); target range unchanged 3.75–4.00% |
| 2Y (DGS2) | **4.86%** | Dec 3, 2026 (FRED) | Flat vs Dec 2 (4.86%) |
| 10Y (DGS10) | **5.08%** | Dec 3, 2026 (FRED) | Flat vs Dec 2 (5.07% → 5.08% was Dec 3's +1bp; no Dec 4 FRED obs yet); above 5.00% a third straight close |
| 2s10s slope | **+22bp** (5.08 − 4.86) | Dec 3, 2026 | **Unchanged** vs Dec 3 (+22bp); upward-sloping |
| SOFR | **3.93%** | Dec 3, 2026 (FRED) | Unchanged vs Dec 3 (was −6bp vs Dec 2) |
| EFFR (funding leg) | 3.89% | Dec 3, 2026 (FRED) | Flat |
| OBFR | 3.88% | Dec 3, 2026 (FRED) | Flat |
| SOFR − EFFR funding spread | **+4bp** | Dec 3, 2026 | **Unchanged** vs Dec 3 (+4bp); inside normal range, no funding stress |
| Policy move over window | NO_CHANGE | Oct 5 → Dec 3 | DFF/EFFR cross-check AGREE (0.00pp difference) |

Yahoo cross-check (v8 chart, pulled this session): ^TNX closes Nov 30 4.923% → Dec 1 5.054% → Dec 2 5.076% → Dec 3 5.076% → **Dec 4 5.022%**. The Dec 4 close eased **−5.4bp** vs Dec 3 (5.076 − 5.022 = 0.054pp). INFERENCE: when FRED posts the Dec 4 DGS10 observation (expected Mon Dec 7), the anchor likely prints ~5.02%, not 5.08%. The 10Y sits ~5.0–5.1% into the decision; no funding stress (SOFR–EFFR +4bp).

### 2. Core-indicator table (FACT — direct FRED CSV pulls this session; monthly/quarterly series unchanged — no BLS/DOL/BEA releases Dec 5–6, weekend)

| Indicator | Trigger rule | Today's read | Verdict | Change vs Dec 4 |
|---|---|---|---|---|
| Core PCE (PCEPILFE, BEA via FRED) | HIKE if y/y > 2.5% or m/m > +0.25%; CUT if y/y < 2.2% | **y/y +3.26%, m/m +0.29%** (Oct 131.312 vs Sep 130.929, Oct-25 127.165; BEA rel. Nov 25). Recomputed: 131.312/130.929 − 1 = +0.29%; 131.312/127.165 − 1 = +3.26%. | **HIKE** | Unchanged |
| Breakevens (T5YIE / T10YIE, FRED) | HIKE if > 2.75%; CUT if < 1.75%; NEUTRAL 2.0–2.5% | **2.12% / 2.11%** (Dec 4, FRED — Dec 4 obs published for these series) | **NEUTRAL** | Eased 3bp/2bp from Dec 3 (2.15%/2.13%); still anchored |
| Michigan expectations (MICH, U-M) | HIKE if yr-ahead > 3.5%; CUT if < 2.5% | **3.5% yr-ahead, Dec prelim** (Nov final 3.7%; rel. Dec 4, 10:00 ET). FRED MICH lags ~2 months (latest Oct 4.7%) — U-M release values used. | **NEUTRAL** | Unchanged; exactly at tripwire, not above it; Dec 18 final is the re-check |
| Payrolls, 3-mo avg (PAYEMS, BLS via FRED) | HIKE if > +150k; CUT if < +50k | **+47k** (Nov −6k, Oct +144k rev., Sep +3k rev.; PAYEMS Nov 159,209k; recomputed (3+144−6)/3 = 47k) | **CUT** | Unchanged |
| Initial claims, 4-wk avg (ICSA, DOL via FRED) | CUT if > 300k; NEUTRAL < 250k | **194,000** (w/e Nov 28: 181k; prior weeks 202k/202k/191k; recomputed (202+202+191+181)/4 = 194k; DOL rel. Dec 3) | **NEUTRAL** | Unchanged; weekly 181k is a 57-year low |
| Job openings (JTSJOL, BLS via FRED) | HIKE if 3-mo change positive; CUT if −500k over 3 mo | **7,739k, Oct 2026** (Jul 7,335k → Oct +404k; BLS USDL-26-1744, rel. Dec 1) | **HIKE** | Unchanged |
| Real GDP (GDPC1, BEA via FRED) | HIKE if > 2.5% ann.; CUT if < 1.0% | **Q3 +4.3% annualized, 2nd estimate** (BEA, rel. Nov 25; Q2 24,408.011 → Q3 24,665.201; recomputed (24665.201/24408.011)^4 − 1 = +4.29%) | **HIKE** | Unchanged |
| Housing starts (HOUST, Census via FRED) | CUT if −5% over 3 mo; HIKE if rising through high rates | **1,309k, Oct** (Jul 1,369k → Oct −4.4%; recomputed (1309−1369)/1369 = −4.38%) | **NEUTRAL** | Unchanged; 0.6pp inside the −5% tripwire |
| HY OAS (BAMLH0A0HYM2, ICE BofA via FRED) | CUT if > 5.00%; NEUTRAL < 4.00% | **3.48%** (Dec 3, FRED; Dec 1 3.51% → Dec 2 3.48% → Dec 3 3.48%) | **NEUTRAL** | Unchanged |
| FOMC vote & guidance (federalreserve.gov) | HIKE if dissents favor tightening / hawkish language; CUT if reverse | Oct 28: held 3.75–4.00%, **10–2, Cook + Hammack dissenting for +25bp**; statement: "Inflation remains elevated." Nov 18 minutes released, market read hawkish. Blackout since Nov 28 — no new speakers before the decision. | **HIKE** | Unchanged |

**Tally: 4 HIKE / 1 CUT / 5 NEUTRAL — unchanged from Dec 4.** No flips. No new prints exist to flip anything: the next data are claims and Nov CPI, both Thu Dec 10 — after the decision.

### Broker POV per line (INFERENCE — what each read does to the discount-rate input and the margin of safety)
- **Core PCE (HIKE):** Unchanged and still fires both tripwires. Anchor the discount rate to the higher regime; the Oct print is the last PCE before the decision and gives the Committee no cover to hold on inflation grounds. Next PCE (Nov) lands after the decision.
- **Breakevens (NEUTRAL):** 2.12%/2.11% and easing — the bond market is not pricing a credibility crisis. Room for 25bp, not a forced 50bp. The tripwire is a break above 2.75%.
- **Michigan (NEUTRAL, boundary):** The household-expectations leg no longer fires. The credibility gap vs breakevens (3.5% vs 2.11%) narrowed but persists. Do not average the two series; do not call 3.5% a HIKE read — the rule requires strictly above. The Dec 18 final is the re-check, live for January.
- **Payrolls (CUT):** The first CUT in the tally, unchanged since Dec 4. Apply the rule as written: +47k is below the +50k tripwire, and it is not a one-print artifact — the revisions (−78k combined) did as much damage as November itself. This is the evidence a hold argument would cite, and it is why the call stays 25bp, not 50bp. Counterweight, stated plainly: the same report shows unemployment at 4.0% and claims at a 57-year low — hiring stalled, layoffs absent. A labor market that is not hiring and not firing is not the same as a cracking one; the CUT read is about the flow (job creation), not the stock (unemployment).
- **Claims (NEUTRAL):** 181k weekly / 194k 4-wk average, 106k below the CUT tripwire. The fastest labor signal says no deterioration. It directly tempers the payrolls CUT: if claims turn, the labor read flips fast; until then the CUT rests on hiring, not firing.
- **JOLTS (HIKE):** 7,739k openings, +404k over 3 months — demand has not rolled over. It rules out the "labor is cracking" case for a hold on the demand side. Hires flat while openings rise is the tension to watch: employers posting, not filling.
- **Real GDP (HIKE):** +4.3% (revised up 0.9pp) removes the "restraint is biting" objection. Growth is the backdrop, not the trigger — it supports absorbing a hike, it does not force one.
- **Housing starts (NEUTRAL):** −4.4% Jul→Oct sits inside the −5% tripwire by 0.6pp. The rate-sensitive sector is soft but no longer firing CUT. A hold argument loses its second leg here.
- **HY OAS (NEUTRAL):** 3.48% and flat — the market is neither doing the Fed's tightening work nor forcing an easing response. No defensive action on credit; watch is a break above 5.00%.
- **FOMC vote & guidance (HIKE):** Weight the vote above any single print: two dissents for an immediate hike plus "Inflation remains elevated" is the Committee stating its lean, and the Nov 18 minutes confirmed it. The Dec 4 labor prints arrive inside the blackout — no speaker can walk them back before Dec 9.

### 3. Market pricing vs the indicator read (FACT — secondhand reads, this session; direct Kalshi page text-fetch returns no prices — JS-rendered, as on Dec 4)

- **Kalshi** (Dec-2026 meeting, `KXFEDDECISION-26DEC`): **25bp hike 96%** (kalshiview snapshot Dec 6, 16:57 UTC; +1pt vs Dec 4's 95%), **hold 2.5%** (was 3%), **hike >25bp 1.5%** (was 2%). **Total hike 97.5%** (was 97%). Corroborated: predictionmarketspicks Dec 6, 2:30 PM ET — Kalshi 96.5%, Polymarket 97%, CME fed-funds-futures-implied 98.6%; defirate Dec 6, 2:55 PM ET — 97% hike, +3pts this week. One conflicting read: investin.news Dec 6, 18:38 UTC — 25bp 94.1%; carried as the low outlier, not the lead.
- **CME FedWatch** (secondhand — no public text API): **25bp 95.6%, 50bp 4.4%, 100% chance of a hike** (Motley Fool, Dec 5, citing CME FedWatch; was 94.6%/5.4% on Dec 4). Secondhand range across sources this weekend: 91.5% (tradingdashboard, 2 days old, likely pre-payrolls) to 95.6%; carry 95.6%/4.4% as lead (most recent, timestamped).
- **January (closes Dec 4's UNVERIFIED item — now verified):** Kalshi Jan 27 meeting: **25bp hike 56%** (predictionsmarket, prices as of Dec 6, 19:45 UTC), **hold 39–40%, total hike ~58–59%** (predictionmarketspicks Dec 6, 3:30 PM ET: 25bp 56.5% Kalshi / 53.5% Polymarket / 66.5% futures-implied; hold 40%). Vs Dec 3 (25bp $0.62, total hike $0.65): **January 25bp −6pp, total hike −7pp.** The payrolls print shaved January odds — the market took the CUT read seriously for the path even while holding December firm. Note the venue spread: futures-implied January 25bp (66.5%) runs 10pp above Kalshi (56.5%) — a real cross-venue disagreement on January, unlike December where all three venues agree within ~2pp.
- **Agreement/disagreement:** Markets and indicators agree on direction (25bp hike) and on size (the 50bp tail fell on both Kalshi and FedWatch after payrolls, and fell further this weekend: Kalshi >25bp 2% → 1.5%, FedWatch 50bp 5.4% → 4.4%). The disagreement is inside the indicator set itself: the labor flow (payrolls CUT) dissents from the price anchor (core PCE HIKE) and the demand read (JOLTS HIKE), while the fastest labor signal (claims NEUTRAL, 57-year low) sides against the payrolls CUT. The market is pricing the vote and the PCE anchor, not the payrolls flow — and it is now pricing a slower January path than it did on Dec 3.

### 4. Verdict

- **Thesis:** The Dec 9 **25bp hike call HOLDS**, unchanged and no narrower than on Dec 4. A quiet weekend produced no new data: the tally is identical (4/1/5), the FRED anchor is identical (10Y 5.08% Dec 3), and market pricing firmed slightly toward the call (Kalshi 25bp 95% → 96%, FedWatch 94.6% → 95.6%, 50bp tails cut on both). The only move of note is in January, where the payrolls CUT read has shaved ~6–7pp off hike odds — the market now prices December as a near-certainty and January as a coin flip.
- **Evidence:** tally 4 HIKE / 1 CUT / 5 NEUTRAL (unchanged); core PCE +3.26% y/y / +0.29% m/m still fires both tripwires; JOLTS 7,739k and claims 181k/194k say the labor market is stalled, not cracking; 10Y 5.08%, 2s10s +22bp (flat), SOFR–EFFR +4bp (flat) — no funding stress; breakevens eased to 2.12%/2.11%; Kalshi 25bp 96%, FedWatch 25bp 95.6%.
- **What would change it:** (1) The Dec 9 decision itself — decided Wed Dec 9, 2:00 PM ET, with SEP and press conference. (2) A Dec 18 Michigan final at 3.6%+ would restore the HIKE read retroactively — moot for December, live for January. (3) Nov CPI Dec 10 (after the decision) and Nov PCE later in Dec move January odds, not December's. (4) Any claims 4-wk average above 300k would flip the fast labor signal to CUT and put the January path in doubt — currently 106k away. (5) FRED's Dec 4 DGS10 print (expected Mon Dec 7): if it posts ~5.02% as Yahoo's Dec 4 close implies, the Graham anchor eases ~5bp — a valuation input change, not a call change.

### 5. Graham lens (arithmetic, not opinion)

- 10Y anchor **5.08%** (FRED DGS10, Dec 3 — latest FRED observation; Dec 4 not yet published). At assumed perpetual growth g = 3.00%, the Gordon multiple 1 ÷ (r − g): 1 ÷ (0.0508 − 0.0300) = 1 ÷ 0.0208 = **48.08x — unchanged from Dec 4**. Earnings power did not change on any data in this session's pulls.
- Friday's market close points lower: Yahoo ^TNX Dec 4 close **5.022%**. At that level the multiple is 1 ÷ (0.05022 − 0.0300) = 1 ÷ 0.02022 = **49.46x, +2.9% vs 48.08x** — arithmetic, not a re-anchor; the desk anchor stays FRED DGS10 until it posts Dec 4. Duration ≈ 8 puts Friday's −5.4bp move at about **+0.43%** on a 10-year position (approximation; ignores convexity).
- The margin of safety is thinner at the same prices: any intrinsic-value estimate carried at the old 4.98% anchor (50.51x) overstates value by ~5% on this sensitivity. Re-anchor to 5.08% (or 5.02% once FRED posts Dec 4).
- Earnings-yield vs bond-yield spread: UNVERIFIED. Bond side verified (5.08%); earnings side unverified from any primary source this session. No live spread is asserted.
- The defensive read: the bond side pays ~5% on a contractual claim, so equity risk must be compensated from price — a wider required discount, not a chase for yield.

### 6. Items NOT verified this run (stated plainly)

- FRED Dec 4 observations for DGS10/DGS2/DFF/SOFR/EFFR/OBFR/BAMLH0A0HYM2 — not yet published as of this pull (Sun Dec 6); module latest is Dec 3. Yahoo ^TNX Dec 4 close 5.022% is the corroborating read.
- Kalshi direct page: text-fetch returns no prices (JS-rendered); December and January reads are timestamped secondhand (kalshiview, predictionsmarket, predictionmarketspicks, defirate) — multiple sources agree within ~1pp on December, ~3pp on January.
- FedWatch: secondhand only (no public text API); lead 95.6%/4.4% (Fool, Dec 5) vs 91.5%/8.5% (tradingdashboard, 2 days old) — range stated.
- Michigan Dec prelim unrounded value (published 3.5% to one decimal; the HIKE/NEUTRAL call turns on the second decimal — final due Dec 18).
- November CPI (Dec 10) and November PCE — not yet released; no figures asserted.

**Desk 7 sources (pulled/checked this session, Sun Dec 6, 2026, ~13:30–14:15 PT):** Repo module: `hedge_desk.rates_desk.rates_environment()` (REAL_FRED_RATES, as_of 2026-12-06) — DFF/DGS2/DGS10/SOFR/EFFR/OBFR via fred-skill-cli-json-api. Direct FRED CSV re-pull: fred.stlouisfed.org/graph/fredgraph.csv — DGS10, DGS2, DFF, SOFR, EFFR, OBFR, T5YIE, T10YIE, BAMLH0A0HYM2, PCEPILFE, PAYEMS, ICSA, JTSJOL, HOUST, GDPC1, MICH (windows Dec 1–6 and Sep 1–Dec 6, 2026). Yahoo Finance v8 chart (UA-only): ^TNX 5-day closes (Dec 4 close 5.022%). Kalshi Dec: kalshiview.com snapshot Dec 6, 16:57 UTC (25bp 96%, hold 2.5%, >25bp 1.5%); predictionmarketspicks.com Dec 6, 2:30 PM ET (Kalshi 96.5%, Polymarket 97%, futures-implied 98.6%); defirate.com Dec 6, 2:55 PM ET (97%); investin.news Dec 6, 18:38 UTC (94.1%, low outlier). Kalshi Jan: predictionsmarket.com prices as of Dec 6, 19:45 UTC (25bp 56%, hold 39%); predictionmarketspicks.com Jan-2027 tracker Dec 6, 3:30 PM ET (25bp 56.5% Kalshi / 53.5% Polymarket / 66.5% futures). CME FedWatch: fool.com Dec 5 (25bp 95.6%, 50bp 4.4%); tradingdashboard.com (91.5%/8.5%, 2 days old). Prior state: `~/workspace/hedge-desk-research/desk7-core-indicators.md` (Dec 4 tally 4/1/5); `~/workspace/goals/hedge-desk-daily-research/hidden_files/desk7-rates-2026-12-04.md`. CFA discipline: `~/workspace/custom-skills/local-cfa-financial-analysis/SKILL.md` (evidence labels, sign/basis reconciliation — every % change above recomputed from the two closes/levels named).

**Desk 7 status: RAN CLEAN.** No desk failure. Module ran REAL_FRED_RATES with independent FRED cross-check identical on all series. No tally flips; Dec 9 25bp call holds. January Kalshi pricing re-verified (Dec 4's UNVERIFIED item closed): 25bp 56%, total hike ~58%, down ~6–7pp from Dec 3.

---

## Run notes

- **Desks run:** all seven. No desk FAILED. No desk produced no output. One retry was not needed for any desk.
- **IV inputs freshness:** `2026-12-05-iv-inputs.json`, as_of 2026-12-05T14:54:29-07:00, ~22.5h old at run start — within the 26h guard. Labeled STALE in §3; live Yahoo supplement pulled and labeled.
- **Parent verifications this run:** Anthropic/Nasdaq-100 verified at Nasdaq's primary press release (Dec 3) before carrying as FACT; S&P DJI style rules corroborated across six independent secondaries; Dec 4 crude-close conflict across three sources carried as UNVERIFIED with the Yahoo series used consistently.
- **Ledger:** quant-lab candidates #568–571 appended to `~/workspace/hedge-desk-research/quant-lab-ledger.md` (571 rows).
- **Desk 7 record:** full section saved to `~/workspace/goals/hedge-desk-daily-research/hidden_files/desk7-rates-2026-12-06.md`; `desk7-core-indicators.md` header updated to record the Dec 6 confirmation (tally unchanged 4/1/5).
- **Calendar ahead:** FOMC decision Wed Dec 9, 2:00 PM ET (+ SEP, press conference); EIA petroleum Wed Dec 9, 10:30 ET; EIA natgas + WASDE + claims + Nov CPI Thu Dec 10; Nasdaq-100 full reconstitution list Fri Dec 11 after close; Michigan final + Dec monthly expiry Fri Dec 18; SPY ex-div Dec 18; QQQ ex-div Dec 21; S&P style + Nasdaq-100 reconstitutions effective Mon Dec 21.
