# Hedge-desk daily research — Tue 2026-12-01

**Run:** 13:30 PT, Tue Dec 1, 2026. Research and input only — no git, no PRs, no code changes. Watchlist: SPY, QQQ, AAPL, MSFT, NVDA, TSLA. Lens: value investor — mispricings, intrinsic-value gaps, margin of safety. Every material claim carries FACT / INFERENCE / SPECULATION / UNVERIFIED. Unverifiable = UNVERIFIED, never guessed.

**IV inputs:** `nightly/2026-12-01-iv-inputs.json`, `as_of` 2026-12-01T06:54:47-08:00 — FRESH, within the 26h guard (~6.5h old at run start). Morning IV levels superseded by the Desk 3 live pull (13:35 PT); see Desk 3.

**Market snapshot (FACT, Yahoo v8, Dec 1 ~13:00–13:35 PT intraday):** SPY $738.95–739.05, QQQ $670.01, AAPL $351.19, MSFT $475.46, NVDA $156.67, TSLA $424.46. Nov 30 closes: SPY $732.92, QQQ $658.15, AAPL $354.00, MSFT $487.20, NVDA $152.55, TSLA $413.73. 10Y (FRED, Nov 30) 4.93%; 10Y intraday Dec 1 ~5.05% (Yahoo ^TNX).

## Synthesis — the 5 most decision-relevant items

1. **Hormuz mine strikes are today's real catalyst.** [FACT] Three oil tankers struck naval mines leaving the Strait of Hormuz Dec 1; WTI Jan-27 $86.21 (+$3.81, +4.6% vs Nov 30 settle $82.40), Brent Feb-27 ~$92.00. Prompt curve in steep backwardation (75th–85th pct of 5-yr) against deferred pricing of a large 2027 surplus — the market pays up for barrels today while betting on glut next year. EIA weekly lands Wed Dec 2, 10:30 ET (consensus +0.1m bbl). [Desk 5]
2. **Desk 7: JOLTS printed 7.739M today — highest since May 2024, above every estimate.** [FACT] Tally unchanged 5 HIKE / 0 CUT / 5 NEUTRAL; call unchanged: 25bp hike Dec 9. But the size question reopened a crack: Kalshi 25bp slipped $0.95 → $0.93 while the >25bp tail doubled $0.03 → $0.06. FedWatch ~92–96% for 25bp (secondhand); the Nov 30 "~99.6–99.9%" figure is NOT carried forward — it does not reconcile with today's range. [Desk 7]
3. **Premium: no clean IV-vs-realized verdict on any name today.** [FACT] Front-week straddle-implied IV sits below jump-inflated trailing 20d realized (SPY ~17% vs 33%, QQQ ~28% vs 49%, TSLA ~52% vs 78%), but Nov 5 is still in the window (shares 26–30%, just under the contingency threshold). AAPL/MSFT/NVDA are WINDOW-CONTINGENT (46.8% / 39.7% / 59.0%). First clean reads: Dec-3 pull for AAPL/MSFT, Dec-4 run for SPY/QQQ/TSLA; NVDA stays contingent on Nov 23 until ~Dec 22. Uniform Dec-4 IV hump across all six names = macro-event premium for Fri Dec 4 payrolls + Michigan prelim — desk read: avoid selling premium into Dec-4 expiry (retry read: caution; disagreement flagged in Desk 3). **Correction:** the first draft led with Yahoo's `impliedVolatility` field, which understates true IV at short DTE — it behaves as T=(DTE+1)/365 (verified: SPY field 11.4% = straddle 16.1% × √(1/2)). Levels here are BS-solved straddle-implied vols. [Desk 3]

**Correction appended Tue Dec 1 ~13:42 PT (main agent):** "First clean reads: Dec-4 run for SPY/QQQ/TSLA" is the Nov 5 attribution error — the fifth file running with it (Nov 29 daily, Nov 30 daily, Nov 30 nightly, Dec 1 premarket, now this package). The max shares in this package's own tables — SPY 27.2%, QQQ 26.4% — are **Nov 23's**, not Nov 5's (Nov 5: SPY 26.2%, QQQ 25.9%; verified Nov 29 by Yahoo v8 recomputation). Dec 4 is only a **partial** clean read for SPY/QQQ/TSLA: Nov 5 drops out on the Dec 3 pull, but Nov 23 (~26–27%) and Nov 20 (~18–20%) stay in-window until ~Dec 22. Only AAPL/MSFT go clean on the Dec 3 run. The brief-publish job must not carry "Dec 4 first clean read for SPY/QQQ/TSLA" into the published brief without the partial qualifier. The #427 turnover flag did NOT ride this run either (no LOO-RV, no dropped date, no turnover flag anywhere in the package) — the job-body decision (widget, Tue Dec 1 ~07:11 PT) is still unanswered; the Dec 4 read's four-field commitment (W48 §4) still stands.
4. **NVDA is the week's watchlist nexus.** [FACT] Ex-dividend Wed Dec 2, $0.25 flat (no capture edge). Huang gave closed-door, under-oath testimony today (9am ET); public Senate Banking hearing Thu Dec 3, 10am. Q4 guide midpoint ($130.0B) sits ~0.6% below current consensus (~$130.8B) — the print must clear a bar already above management's own midpoint. Data Center is 93% of revenue — a single-segment story. [Desks 1, 2, 5]
5. **Quant lab: 24 new candidates, none TEST/INTEGRATE.** [FACT] Run top: #447 QuantCortex (score 62, WATCH) — executable evaluation contracts for backtest auditing, directly relevant to the Build 1 purged-harness lane. #449 Mandal (60, WATCH) is an honest null: news sentiment adds nothing to return forecasts (NVDA/JPM). The Nov 28–29 coverage gap from the Nov 30 run is closed. Builds 1→2→3 still await one consolidated green-light. [Desk 4]

**Cross-desk notes (synthesis, not stapling):** Desk 3's "no watchlist earnings within 45 days" agrees with Desk 1 (none in the next 2 weeks; next cluster late Jan). Desk 6's SPY box check (mid-price noise, no signal) agrees with Desk 3's straddle cross-checks (coherent except NVDA Dec-2, flagged UNVERIFIED). Desk 5's Hormuz spike and Desk 7's JOLTS beat both point the same way for Dec 9 — a hike — but neither changes the 25bp size call; the >25bp tail doubling is the only new size information, and no market source attributes it to JOLTS (INFERENCE, timing only). Desk 2's corrections (MSFT $0.98 not $0.83; AAPL paid Nov 16 not Nov 13) supersede the brief's stale context.

---

## 1. Earnings Event desk

**Headline: no watchlist earnings in the next 2 weeks.** [FACT] Nasdaq earnings calendar API checked for every trading day Dec 1–15, 2026 — zero watchlist names (SPY, QQQ, AAPL, MSFT, NVDA, TSLA). API confirmed live (57 rows returned for Dec 3 alone, incl. RY, KR, ULTA). Yahoo calendarEvents returned empty earnings dates for all six names, consistent with nothing confirmed inside the window. Nearest reporters are all late Jan / late Feb 2027. No earnings-date changes or guidance updates for any watchlist name surfaced since Nov 30. [FACT — search of earnings calendars current as of Nov 30 / Dec 1; Broadcom Dec 9 is confirmed but out of scope — watchlist only.]

### Next report per name (all ESTIMATED, none company-confirmed)

| Name | Next report | Timing | Consensus EPS | Consensus revenue | Implied move | Hist. avg \|earnings-day move\| (last 4) |
|---|---|---|---|---|---|---|
| AAPL | Jan 27–28, 2027 (sources split — see note) | After close (pattern) | ~$2.91–2.96 | ~$156–159.5B | N/A — no event in window | 3.24% |
| MSFT | Jan 26–27, 2027 (sources split — see note) | After close (pattern) | ~$4.86–4.87 | ~$96.7B | N/A | 7.40% |
| NVDA | Feb 24, 2027 | After close | ~$2.87–2.88 | ~$130.8B | N/A | 4.72% |
| TSLA | Jan 27, 2027 | After close | ~$0.47–0.51 | ~$28.6B | N/A | 6.15% |
| SPY | — | — | — | — | N/A | N/A — ETF, no earnings |
| QQQ | — | — | — | — | N/A | N/A — ETF, no earnings |

- **Date disagreement — AAPL:** Jan 27 (Finnhub via Ticker-Terminal, Sync2Cal, Hyper Stocks) vs Jan 28 (TrendSpider, Kalshi, NewsStocks, Momoview, Portevo). Exact day UNVERIFIED; treat as Jan 27–28. [FACT — sources conflict]
- **Date disagreement — MSFT:** Jan 26 (TipRanks) vs Jan 27 (MarketBeat, Arincen). Exact day UNVERIFIED; treat as Jan 26–27. [FACT — sources conflict]
- **NVDA Feb 24** is consistent across TipRanks, Arincen, Quanteia. **TSLA Jan 27** consistent across Zacks, MarketBeat, Arincen. Both still ESTIMATED (not company-confirmed). [FACT]
- **Implied move: N/A, not UNVERIFIED.** There is no binary event inside the window to price; a far-dated Jan/Feb straddle is not the standard expected-move metric and is not substituted here. [INFERENCE — methodology call, stated plainly]

### Historical earnings-day moves — last 4 reports per name

Method [FACT]: report-day close → next trading day close, Yahoo Finance v8 chart daily closes (UA-only, pulled this session). Report dates verified against SEC EDGAR Item 2.02 (earnings) 8-K filings for every date below — not against vendor calendars.

| Name | Last 4 prints (next-day move) | Avg signed | Avg \|move\| |
|---|---|---|---|
| AAPL | Nov 2, 2026 −1.90% · Jul 30, 2026 −7.35% · Apr 30, 2026 +3.24% · Jan 29, 2026 +0.46% | −1.39% | 3.24% |
| MSFT | Oct 28, 2026 −0.16% · Jul 29, 2026 +15.51% · Apr 29, 2026 −3.93% · Jan 28, 2026 −9.99% | +0.36% | 7.40% |
| NVDA | Nov 17, 2026 −2.89% · Aug 26, 2026 +8.74% · May 20, 2026 −1.77% · Feb 25, 2026 −5.46% | −0.35% | 4.72% |
| TSLA | Oct 21, 2026 −3.08% · Jul 22, 2026 −14.52% · Apr 22, 2026 −3.56% · Jan 28, 2026 −3.45% | −6.15% | 6.15% |

Notes: **TSLA fell on all four of its last prints** (avg −6.15% signed = avg |move| — no up-print in the window). [FACT] **MSFT's 7.40% avg |move| is driven by two tail prints** (+15.51% Jul 29, −9.99% Jan 28); the other two were under 4%. [FACT, with INFERENCE that the average overstates the typical print] **AAPL is the calmest name** at 3.24% avg |move|, but its Jul 30 print (−7.35%) shows the tail exists. **Correction made in-session:** NVDA's Q1 FY2027 report was May 20, 2026 (Item 2.02 8-K 0001045810-26-000051), not May 27 — the May 27 move first computed (+0.78%) was discarded and replaced with May 20 (−1.77%). [FACT]

### NVDA Q3 FY2027 release — read from the release itself (EX-99.1 to 8-K filed Nov 17, 2026)

- Revenue **$115.8B, +103% YoY, +20% QoQ**; Data Center **$107.6B, +110% YoY** — ~93% of total revenue. [FACT, from the release]
- GAAP EPS **$2.70**, non-GAAP EPS **$2.68** — the $2.68 in circulation is the non-GAAP figure; the GAAP/non-GAAP gap is $0.02, negligible. Gross margin 74.8% GAAP / 74.9% non-GAAP. Net income $64.9B vs $31.0B a year ago. [FACT, from the release]
- **Q4 FY2027 outlook (14-week quarter, includes an extra week): revenue $130.0B ±3%, gross margin 71–72%, opex ~$11.0B GAAP / $10.7B non-GAAP; no China Data Center compute revenue assumed.** [FACT, from the release]
- **Guide vs bar:** current Q4 consensus is ~$130.8B revenue / $2.87–2.88 EPS (Quanteia/TipRanks, Dec 1). [FACT] The guide midpoint ($130.0B) sits ~0.6% *below* current consensus — so the Q4 bar is effectively "meet the guide," and the print must clear a consensus already above management's own midpoint. [INFERENCE]
- **Concentration flag (value lens):** Data Center at 93% of revenue means the investment case is a single-segment story; the margin of safety rests on Data Center demand durability, not diversification. [INFERENCE]
- Governance note, not earnings: Colette Kress is quoted in the release as interim CEO and CFO — consistent with the Nov 23 board reinstatement of Huang (separate governance item, not an earnings update). [FACT]

**Desk verdict:** Nothing to position around in the next two weeks — **no binary earnings event exists for any watchlist name before Dec 15**, so no earnings-driven premium is on the table and no avoidance call is triggered. The next decision points are the late-January cluster (AAPL, MSFT, TSLA all ~Jan 27) and NVDA Feb 24. **What would change it:** a company-confirmed earnings date inside the window (none exists today); a guidance update or pre-announcement from any of the four names; or resolution of the AAPL Jan 27-vs-28 / MSFT Jan 26-vs-27 date splits into a confirmed date. Watchlist for the Jan cluster: TSLA's 4-for-4 down streak and MSFT's fat-tailed reactions argue the historical averages understate tail risk on those two names; AAPL is the lowest-volatility reporter of the four.

**Sources (as-of Dec 1, 2026, ~13:30 PST):** Nasdaq earnings calendar API, api.nasdaq.com/api/calendar/earnings?date=YYYY-MM-DD, Dec 1–15 (all trading days); Yahoo Finance v8 chart (daily closes) + quoteSummary calendarEvents (cookie+crumb handshake; crumb obtained this session); SEC EDGAR: NVDA 8-K Nov 17, 2026 (acc. 0001045810-26-000088) + EX-99.1 press release; Item 2.02 8-K dates verified for AAPL (CIK 320193), MSFT (CIK 789019), NVDA (CIK 1045810), TSLA (CIK 1318605); next-date consensus: TipRanks, MarketBeat, Zacks, Kalshi, Quanteia, Arincen (search, Dec 1) — estimates only, dates not company-confirmed.

---

## 2. Dividend Opportunity desk

**Question:** which watchlist names go ex-dividend in the next 4 weeks (Tue Dec 1 – Tue Dec 29, 2026), and has anything been raised, cut, or special-declared? **Answer: unchanged from Nov 30 — one routine declared ex-date (NVDA, Dec 2, flat $0.25); two scheduled-but-undeclared ETF distributions (SPY Dec 18, QQQ Dec 21). No increases, cuts, or specials announced for any watchlist name in the window.** [FACT]

*As-of: Tue Dec 1, 2026, ~13:30 PT. Verification re-run fresh today, not carried forward.*

### Upcoming ex-dividend dates (4-week window)

| Symbol | Ex-date | Amount | Pay date | Forward yield* | Status |
|---|---|---|---|---|---|
| NVDA | **Wed Dec 2, 2026** | $0.25/qtr | Dec 23, 2026 | 0.66% | **FACT — declared Nov 17, 2026**, flat vs prior quarter |
| SPY | **Fri Dec 18, 2026** | UNVERIFIED | Jan 29, 2027 | 1.03% (TTM dist.) | Date **FACT — State Street schedule**; amount not yet declared (declaration ~Dec 17) |
| QQQ | **Mon Dec 21, 2026** | UNVERIFIED | UNVERIFIED | ~0.47% (TTM) | Date **FACT — Invesco schedule**; amount/pay date conflicted (see below) |
| AAPL | none in window | — | — | ~0.31% | Last ex Nov 12, 2026 ($0.27, paid **Nov 16**); next expected ~Feb 2027 [INFERENCE from quarterly cadence] |
| MSFT | none in window | — | Dec 10, 2026 (payment only) | ~0.80% | Ex passed Nov 19, 2026 ($0.98); first payment at new rate Dec 10 |
| TSLA | none — pays no dividend | — | — | — | [FACT — no declaration; Yahoo chart dividend events empty] |

\*Forward yields computed on stated bases: NVDA $1.00 ÷ $152.55 (Nov 30 close, FACT); MSFT $3.92 ÷ $492.85 (Nov 27 close, Wisevoter); AAPL $1.08 ÷ ~$351 (Dec 1 ~13:00 PT intraday, Yahoo v8); SPY 1.03% distribution yield per SSGA as of Nov 30 (FACT); QQQ ~0.47% TTM per aggregators. Yields are arithmetic from those bases, not a price call.

- **NVDA — the only declared in-window ex-date.** [FACT — Nasdaq `/api/quote/NVDA/dividends` re-queried today: ex 12/02/2026, $0.25 cash, declared 11/17/2026, record 12/02/2026, payable 12/23/2026; corroborated by WallStreetZen and TradeIntel.] The Nov 17 declaration is a **flat re-declaration, NOT a new increase** — do not report it as a raise. The actual increase was May 20, 2026 ($0.01 → $0.25). Capture requires owning shares before the Dec 2 open; $0.25 on a ~$152.55 stock is a ~0.66% forward yield — no capture edge [INFERENCE].
- **SPY — Dec 18 scheduled, amount undeclared.** [FACT — State Street 2026 distribution schedule, re-confirmed today via search (spdrs.com schedule; SSGA fund page as of Dec 1 lists quarterly frequency, 1.03% distribution yield as of Nov 30); dividendmax.com lists declaration Dec 17, 2026, pay Jan 29, 2027.] Amount is **UNVERIFIED** — do not carry the ~$1.889 estimate (last quarter's amount) as a fact. **Watch item:** the State Street schedule lists a **potential Dec 31, 2026 excise distribution** (payable Jan 29, 2027) — scheduled as a possibility, not declared; amount UNVERIFIED. Caveat: the schedule line I could re-confirm today sits under the S&P 500 Index Fund institutional shares (SPYMX), so whether it applies to the SPY ETF itself is UNVERIFIED. Last paid distribution: $1.88883, ex Sep 18, 2026, paid Oct 30, 2026 [FACT].
- **QQQ — date scheduled, amount and pay date conflicted (unchanged).** [FACT — Invesco schedule: ex Mon Dec 21, 2026, pay Mon Jan 11, 2027, amount not declared; corroborated on the date by dripcalc, divtrkr, dividend101.] **Conflict flagged, still open:** dripcalc.com and dividend-wealth.com claim the Dec 21 dividend is "declared" at $0.7941 payable Dec 28, 2026 — but $0.7941 is exactly the Dec 2025 amount ($0.79408), Nasdaq's own QQQ dividends endpoint (assetclass=etf, re-queried today) shows no Dec 2026 row, and divtrkr.com gives yet another pay date (Jan 7, 2027) while dividend101 estimates ~Jan 3. **Amount: UNVERIFIED. Pay date: UNVERIFIED** (Jan 11 per Invesco schedule vs Dec 28 / Jan 7 / ~Jan 3 per aggregators). Buy-by close is Fri Dec 18 for the Dec 21 ex-date [FACT — T+1 settlement arithmetic on a Monday ex-date]. Last paid: $0.75143, ex Sep 21, 2026, paid Oct 8, 2026 [FACT — Nasdaq ETF endpoint].
- **No increases, cuts, or specials announced for any watchlist name in the window.** [FACT — Nasdaq dividends calendar sweep weeks of Nov 30, Dec 7, Dec 14, Dec 21 returned rows for other companies, zero watchlist hits; Nasdaq per-symbol dividend histories; news sweep of the past week (Nov 24–Dec 1) surfaced only re-reporting of the Sep MSFT raise and the Nov 17 NVDA declaration — no new watchlist action.]
- **MSFT — increase already in effect, not new:** Sep 15, 2026 board raise $0.91 → $0.98 (+$0.07, +7.7%), payable Dec 10, 2026 to holders of record Nov 19, 2026. [FACT — Microsoft newsroom, Sep 15, 2026; Nasdaq history re-queried today confirms $0.98, ex 11/19/2026, pay 12/10/2026.]
- **AAPL — increase already in effect, not new:** $0.26 → $0.27 (+3.8%), declared Apr 30, 2026, first paid May 14, 2026. [FACT — Nasdaq AAPL dividend history re-queried today.]
- **Corrections to the desk brief's known context (verified this session):** AAPL's last dividend was **paid Nov 16, 2026**, not Nov 13 (Nasdaq: ex 11/12/2026, paymentDate 11/16/2026). MSFT's current quarterly rate is **$0.98**, not $0.83 (the $0.83 figure is stale — superseded by the Sep 15, 2026 raise; Nasdaq history confirms $0.98).
- **No watchlist name cut or suspended** in 2026; the 36 US cutters/stoppers year-to-date (StockDecider, to Nov 20) were concentrated in food/restaurants and include no watchlist name. [FACT — secondary study; watchlist absence cross-checked against Nasdaq histories.]

### Consecutive-increase counts (desk standard: announcement-date counting, `~/workspace/hedge-desk-research/dividend-count-standard.md`)

| Symbol | Count | Basis |
|---|---|---|
| MSFT | **24 consecutive annual increases** | [FACT — desk standard; streak incl. Sep 15, 2026 raise to $0.98; initiated 2003.] Two third-party write-ups this week say "25-year streak" and AlgoDip lists 20 — different counting methodologies, not new facts; the desk does not drift. Next raise expected Sep 2027. |
| AAPL | **14 consecutive years** | [INFERENCE — increases announced every year 2013–2026; latest $0.26 → $0.27, May 2026. Corroborated by financecharts.com and the Nasdaq payment history. Full 2013–2026 run NOT re-verified against Apple IR this run; screeners have disagreed before (12 vs 13 vs 14 vs 15).] Next raise expected May 2027. |
| NVDA | **2 increases in the last 5 years** | [FACT — Nasdaq dividend history: $0.01 → $0.25 in 2026 is the step that matters; no consecutive-years streak claim made.] |

**Value lens / decision relevance:** nothing in this window changes a margin-of-safety read: the only in-window cash event is NVDA's $0.25 flat re-declaration (0.66% forward yield), and the two ETF distributions are undeclared amounts on scheduled dates. No raise, cut, or special alters any watchlist name's payout thesis. The MSFT $0.98 payment on Dec 10 is the first cash at the raised rate — already priced into the ~0.80% forward yield, not a new signal. [INFERENCE]

**Method notes:** Nasdaq dividends calendar API, weeks of Nov 30 / Dec 7 / Dec 14 / Dec 21: 48 / 9 / 11 / 19 rows returned for other companies, zero watchlist hits — **caveat:** the calendar sweep did not surface NVDA Dec 2 even though the per-symbol endpoint confirms it declared, so the calendar API is not a reliable negative; per-symbol histories are the primary check (same flakiness observed Nov 30). Yahoo v8 chart `events=div` returned **no dividend events for any of the six names** today — including AAPL Nov 12, which definitely occurred — so that pull is unusable as corroboration and is not treated as evidence of absence. SPY returned zero rows on Nasdaq's ETF dividends endpoint (rCode 200, "Dividend History for Non-Nasdaq symbols is not available") — an endpoint limitation, not evidence of no distribution; SPY Dec 18 confirmed via the State Street schedule instead. Yahoo v8 chart closes pulled for price context (Dec 1 ~13:00 PT intraday): SPY $738.95, QQQ $670.01, AAPL $351.19, MSFT $475.46, NVDA $156.67, TSLA $424.46.

**Desk verdict:** nothing material. NVDA Dec 2 is routine and flat; SPY Dec 18 and QQQ Dec 21 are scheduled dates with undeclared amounts. **What would change it:** a declared SPY amount materially above/below ~$1.89 (declaration ~Dec 17), a QQQ amount/pay-date resolution from Invesco (not aggregators), or any new watchlist raise/cut/special announcement.

**Sources:** Nasdaq dividends calendar API, Dec 1; Nasdaq per-symbol dividend histories (NVDA/AAPL/MSFT) + ETF dividends API (QQQ/SPY), Dec 1; State Street 2026 SPDR distribution schedule (spdrs.com) and SSGA SPY fund page (as of Dec 1); Invesco QQQ schedule (via prior record; date corroborated by dripcalc/divtrkr/dividend101, Dec 1); Microsoft newsroom Sep 15, 2026; Yahoo Finance v8 chart, Dec 1; dividendmax.com (SPY forecast); StockDecider 2026 raises/cuts study (Nov 22, 2026).

---

## 3. Overnight Premium desk (IV)

**IV-inputs file:** `~/workspace/hedge-desk-research/nightly/2026-12-01-iv-inputs.json`, `as_of` **2026-12-01T06:54:47-08:00** — FRESH (within 26h guard; ~6.5h old at run start). Realized vols and window flags below are from that file (window 2026-11-02 → 2026-11-30). **IV levels are from live Yahoo v7 options pulls this session (post-close, cookie+crumb)** — two pulls, 13:27 PT and 13:35 PT, which agree on underlyings and direction; the levels below are the BS-solved straddle-implied vols (see Finding 2). **Reconciliation note:** this desk's first attempt completed but its report was not delivered, so a retry ran ~13:40 PT and its section went into the package first. The original report arrived late (after the package was written) and carries a material correction — Finding 2 — which supersedes the retry's Yahoo-field levels. Both reads are reconciled below; where they disagree, the disagreement is flagged, not hidden.

**Expiry-day guard:** still bites for 0DTE only. The Dec-1 expiry died 16:00 ET; live 0DTE quotes are decayed garbage (SPY call IV 1.6% / put 1.8%; QQQ call 0.7% / put 6.3%). Dec-2 and later chains print cleanly. Next weekly expiry is **Fri Dec 4** — the guard will bite again on any Dec-4 pull run after 16:00 ET; use Dec-7+ chains then.

**Dec 1 moves (FACT, v8 chart, verified from the two closes named):** SPY +0.82% (738.95 vs 732.92), QQQ +1.80% (670.01 vs 658.15), AAPL −0.80% (351.19 vs 354.00), MSFT −2.41% (475.46 vs 487.20), NVDA +2.70% (156.67 vs 152.55, Huang testimony day), TSLA +2.59% (424.46 vs 413.73). Underlyings cross-checked between the two live pulls and v8 chart closes — exact match on all six.

### Finding 1 — Morning file's SPY/QQQ ATM IVs are dead prints: DISCARDED
The 06:54 PT file priced SPY/QQQ on the **Dec 1 expiry (DTE 0)** — call IV 5.8% vs put IV 25.7% (SPY); 6.8% vs 40.5% (QQQ). That is the expiry-day guard biting: dead contracts, unsolved IVs. The live post-close pulls use Dec 2 (DTE 1) as nearest live expiry and supersede them. Morning-file IV levels are **superseded, not just stale**: every name printed lower live than in the 06:54 PT file on the Yahoo field, and the file's 0DTE/1DTE morning prints carried wide call/put splits. Do not cite morning levels as today's IV.

### Finding 2 — Yahoo's IV field understates true IV at short DTE (verified cause, not noise)
Straddle-implied vol (solved from quoted bid/ask mids, standard Black-Scholes, T = calendar DTE/365) runs materially above Yahoo's per-option `impliedVolatility` field at DTE 1–3, converging by DTE 6–8. Cause identified and quantified (FACT, reproducible arithmetic): Yahoo's field behaves as if T = (DTE+1)/365 — it prices the straddle with one extra day. Predicted field from the straddle price: SPY DTE1 11.37% vs reported 11.4%; QQQ DTE1 18.2% vs 18.3%; SPY DTE3 14.65% vs 14.7% (MSFT within ~5%, residual explained by K≠S — MSFT K=475 vs S=475.46, $0.46 put intrinsic). Hand-check confirms the straddle vols reproduce the quoted mids (SPY DTE1: σ=16.1% → call 2.56 / put 2.39 vs mids 2.57 / 2.39). Per the desk brief the disagreement is **resolved to a named convention bias, not marked UNVERIFIED**: the table below leads with straddle-implied IV (FACT, derived from live mids) and shows Yahoo's field alongside with its bias labeled. **The retry's NVDA Dec-2 UNVERIFIED flag is resolved the same way:** the retry's straddle approximation (~68%) vs Yahoo's 57% looked like a material disagreement, but the BS-solved straddle vol is 81.1% and Yahoo's 57.3% is exactly 81.1% × √(1/2) — the gap is the same one-day bias, not a quote problem. NVDA Dec-2 is usable at ~81% (with the crossed-quote caveat below); DTE3 82.5% is the primary NVDA read.

### Per-symbol snapshot (live pulls 13:27 / 13:35 PT Dec 1; realized 20d from morning file)

| Symbol | Close 12/1 | ATM IV straddle-implied DTE1 / DTE3 / DTE6 | Yahoo field mean DTE3* | RV20 | Max 1-day var share | Window-contingent? | IV-vs-RV verdict |
|---|---|---|---|---|---|---|---|
| SPY | 738.95 | 16.1% / **16.9%** / 13.6% | 14.7% | 32.9% | 27.2% (Nov 5) | No | IV << trailing RV, but RV jump-inflated — **no clean cheap-premium read** |
| QQQ | 670.01 | 25.7% / **27.7%** / 22.9% | 24.1% | 49.1% | 26.4% (Nov 5) | No | Same as SPY, gap larger — **no clean read** |
| AAPL | 351.19 | 24.4% / **25.4%** / 20.8% | 22.4% | 28.0% | 46.8% (Nov 4 up-day) | **YES** | Near par — **WINDOW-CONTINGENT, no verdict** |
| MSFT | 475.46 | 38.8% / **38.8%** / 32.1% | 35.1% | 38.3% | 39.7% (Nov 4 up-day) | **YES** | At par — **WINDOW-CONTINGENT, no verdict** |
| NVDA | 156.67 | 81.1% / **82.5%** / 64.9% | 71.1% | 131.1% | 59.0% (Nov 23 +32% day) | **YES** | IV far below RV, but RV is one day — **WINDOW-CONTINGENT, no verdict** |
| TSLA | 424.46 | 44.3% / **51.9%** / 42.2% | 44.8% | 78.3% | 29.7% | No | IV < RV, cleanest gap of the six — **but into a Dec 4 macro print (see below)** |

\* Yahoo field understates by √(DTE+1)/DTE at short DTE (Finding 2); shown for transparency only.

**IV rank: UNVERIFIED for all six** (FACT — no free IV-history source; never guessed). Absolute levels: NVDA (~82% front-week) and TSLA (~52%) are the elevated names; SPY/QQQ are low in absolute terms, which is normal index-vs-single-name cross-section, not a rank claim.

### Stale-jump screen (FACT, from file)
- **WINDOW-CONTINGENT (>30% of 20d variance from one day): AAPL 46.8%, MSFT 39.7%, NVDA 59.0%.** No clean IV-vs-realized verdict on these three.
- **Not contingent: SPY 27.2%, QQQ 26.4%, TSLA 29.7%.** (All three sit just under the threshold — treat verdicts as fragile.)
- Attribution correction: Nov 5 is the jump day only for SPY/QQQ/TSLA. **AAPL/MSFT ride a Nov-4 up-day; NVDA rides Nov 23 itself** (governance round-trip). Nov 5 stays in the window through the Dec-2 pull and drops out on the **Dec-3 pull** — first clean read is the Dec-4 run (AAPL/MSFT clean Dec-3 run; SPY/QQQ/TSLA Dec-4 run; NVDA stays contingent on Nov 23 until ~Dec 22).

### Term structure / events
- **FACT:** No watchlist earnings within 45 days (Nasdaq calendar scan in the 06:54 PT file, complete, no skipped dates; through ~Jan 15, 2027). No single-name binary event in the window — no earnings-avoid flag.
- **FACT, live quotes: term-structure hump into Dec 4 on all six names.** Straddle IV peaks at DTE 3 (Dec 4 expiry) and falls at DTE 6 (Dec 7) on every symbol — SPY 16.1→16.9→13.6, QQQ 25.7→27.7→22.9, NVDA 81.1→82.5→64.9, TSLA 44.3→51.9→42.2. Attribution is INFERENCE: no earnings inside the window, and Dec 4 carries payrolls + Michigan prelim per the Desk 7 calendar — the hump is macro-event premium, not earnings premium.
- **Quote-quality flags (FACT):** NVDA DTE1 quotes crossed post-close (call bid 2.11 > ask 2.00; put bid = ask 3.25) and TSLA DTE1 call crossed (bid 3.85 > ask 3.55) — DTE1 straddle IVs for those two are lower-quality; DTE3 is the desk's primary read partly for this reason. NVDA Dec 4 call bid = ask 4.15 (locked). TSLA Dec-4 call crossed in the retry pull (bid 7.85 / ask 7.60) — stale-quote flag, use with caution. AAPL/MSFT/SPY/QQQ DTE1–3 quotes are tight and two-sided.

**Desk verdict:**
- **SPY / QQQ / TSLA: IV below trailing 20d realized (SPY ~17% vs 33%, QQQ ~28% vs 49%, TSLA ~52% vs 78%) — premium looks cheap against trailing realized, but the trailing window is jump-inflated (Nov 5 still in it; shares 26–30%, just under the contingency threshold).** No clean "sell premium" or "buy premium" call until the Dec-3/Dec-4 clean reads. For a value lens: no margin-of-safety edge is demonstrable from this window.
- **AAPL / MSFT / NVDA: NO VERDICT — WINDOW-CONTINGENT.** NVDA's 131% trailing realized is a governance artifact, not a vol regime. NVDA front-week IV ~82% is the extreme print — governance overhang (testimony today, SEC probe open) priced in, not a selling opportunity.
- **Dec-4 expiry — avoid vs caution, disagreement flagged:** the original read applies the desk's binary-event rule by analogy to the macro print — selling premium into Dec 4 is selling into a known binary macro event, **avoid**. The retry read the same hump as caution, not avoidance (macro, not a binary single-name event). The package carries the **avoid** read (the rule's intent covers a known binary print; the hump is priced event premium, not edge) with the disagreement on record — the Dec-4 print itself settles it.
- **What would change it:** (1) Dec-3 pull — Nov 5 rolls out of the SPY/QQQ/TSLA windows, giving the first clean RV read (Dec-4 run); (2) post-Dec-4 IV crush resetting the term structure — if DTE6 IV holds while front-week collapses, the cheap-vs-RV read gets a clean test; (3) NVDA governance resolution (testimony outcome / SEC probe news) repricing NVDA's front-week IV off ~82%.

**Sources:** Yahoo Finance v7 options (cookie+crumb), live pulls 2026-12-01 13:27 PT and 13:35 PT; Yahoo v8 chart closes via `2026-12-01-iv-inputs.json` as_of 2026-12-01T06:54:47-08:00; Nasdaq earnings calendar API (no earnings within 45d). Technique per `derivatives_options.md`: parity outranks models; straddle cross-check applied as above — the retry's approximation-based cross-check (σ ≈ straddle / (0.798 · S · √T)) is superseded by the BS-solved straddle vols in the table.

---

## 4. Open Quant/AI Model Lab

**Sweep window:** Nov 28–30 submissions (announced Tue Dec 1). **Coverage note (FACT):** the arXiv listing page is a stale Mar 2026 crawl in the browser leg and was unusable as the coverage control today; coverage rests on the arXiv API — the submittedDate range query again missed items (returned only 1 of 14 Nov-30 items), while the no-filter top-40 control is contiguous from Nov 26 19:16Z through Nov 30 18:33Z and agrees on all 30 unledgered v1 items. **Gap closed (FACT):** the Nov 30 run's listing topped at Nov-27 items, so the 16 Nov 28–29 submissions were never ledgered — this run recovers them. **GitHub leg SKIPPED** per the run brief's ban — code links named in arXiv comments are NOT verified, so every candidate is scored reproducible=False. **Replacements leg NOT verified this run** (no live listing page) — re-check next run. SSRN leg: no new paper — Clark #338, Lu #426, Eksi/Roy #427 and Backhaus #351 all already ledgered; Boucher WP7 already ledgered. Re-checks via API id_list: #4 still v1, #9 still v2, #13 still v1, #14 still v3, #15 still v1, #20 still v2, #21 still v3 (ICAIF'26), #25 still v4 (2026-11-10), #418 still v1 — no version movement.

**Pending builds status:** Build 1 (purged harness, purgedcv 0.1.11 pinned) → Build 2 (LOO realized vol) → Build 3 (TSMOM gate) still awaiting one consolidated green-light; no change verified this run, no code proposed or written.

### New candidates (all scorer-run via `hedge_desk.research_intelligence`, never hand-scored; all claims source-reported from abstracts, UNVERIFIED beyond abstract unless stated)

**Run's top — #447 QuantCortex, score 62 → WATCH.** Chan/Lee, arXiv:2611.39297v1, submitted 29 Nov 2026, accepted NeurIPS 2026 TAE workshop. Separates portfolio construction from execution/valuation; shows crediting a new allocation with pre-execution returns can reverse strategy rankings, and cash income, costs and seed move comparisons. Code link stated in comment (github.com/magnaprog/quantcortex) — NOT verified, GitHub leg banned. Directly supports the purged-WF / Build 1 audit lane: executable evaluation contracts are the desk's missing check on backtest accounting. [FACT: venue + code-link statement from arXiv record, read 2026-12-01. INFERENCE: transfer to Build 1 harness design.]

**#449 Mandal — news sentiment × NVDA/JPM, score 60 → WATCH.** arXiv:2611.40394v1, submitted 30 Nov 2026. Leakage-controlled walk-forward: causal headline sentiment (1-day lag, exponential decay), 4,843 headlines, 476 OOS days 2019–2020. Honest null — no model beats the zero-return forecast pooled; sentiment moves MSE <0.6% either way (all p>0.6); only NVDA linear models gain, concentrated in the 2020 crash. Code+data link stated — NOT verified. Watchlist-relevant (NVDA) and a clean negative result for any sentiment feature in the vol/return models. [FACT per abstract; INFERENCE: do not add a sentiment feature on this evidence.]

**#446 Dubach — earnings price discovery outside regular hours, score 59 → WATCH.** arXiv:2611.39750v1, submitted 29 Nov 2026. 29,907 S&P 1500 releases, Dec 2016–Sep 2026, 1-min bars + official opens. After-hours session accounts for 0.42 of the event return for after-close releases; trend +0.0007/yr, not significant; the apparent doubling of the next-morning share is half stale pre-market prices in early years — measured to the official open the increase is 0.02, not significant. Earnings-desk read: the overnight gap still carries most of the move; do not over-credit after-hours prints. [FACT per abstract.]

**#451 NoLBERT/Kalshi earnings words, score 51 → WATCH.** Foley et al., arXiv:2611.41813v1, submitted 30 Nov 2026. Hindsight-free encoder forecasts words on next earnings call; on 70,231 Kalshi contracts (2025–26 calls) +2.7% Brier vs history-only; added to the Kalshi price a week before the call cuts its Brier 2.3%; trading the disagreement earns +5.4¢/contract after fees (t=3.7). Earnings-desk adjacent; Kalshi is Desk 7's pricing source, so a model that beats Kalshi prices a week out is worth watching. No code link. [FACT per abstract; SPECULATION: transfer to watchlist earnings timing is untested.]

**#448 Appiah et al. — ML range-variance forecasting, score 54 → WATCH.** arXiv:2611.38494v1, submitted 28 Nov 2026. 21 instruments, 1,715 dates, 5-session Garman–Klass variance; expanding (not rolling) estimation cuts the XGBoost-vs-OLS QLIKE gap 85.45%, yet OLS still wins on loss; 2020 drives 76.5% of the history interaction and longer-HAC-band tests do not reject zero. Vol-forecasting lane: history-length interaction is descriptive, not a free lunch — feeds the desk's RV horse race with a caution. [FACT per abstract.]

**#450 FCIX dispersion vs VIX, score 48 → WATCH.** Ataei et al., arXiv:2611.41833v1, submitted 30 Nov 2026. Financial chaos index = average pairwise return disagreement; 1,000 largest US stocks, 1990–2025. Implied variance is 42% of excess-chaos variance; one-third to one-half of high-chaos episodes are dispersion-led, not VIX-led. Premium-desk read: index IV can stay calm while single-name dispersion spikes — relevant to the SPY-vs-single-name IV gap. [FACT per abstract.]

**#452 SABR distributional representation, score 48 → WATCH.** Barski et al., arXiv:2611.40813v1, submitted 30 Nov 2026. Exact asset-price distribution as a functional of two Brownian motions via an explosive auxiliary diffusion; Black–Scholes mixture for European calls; Rao–Blackwellized MC simulating only a 1-D diffusion. Vol-model lane; no code. [FACT per abstract.]

**#453 Matched-benchmark construction audit, score 48 → WATCH.** Chen, arXiv:2611.40781v1, submitted 30 Nov 2026. If a benchmark optimises the same objective over the same feasible set with the matched measure set to the rule's realised value, the benchmark IS the rule and excess performance is zero by construction; gives an audit protocol (vacuous / attains measure / interpretable remainder). Methodology reference for every desk backtest comparison. [FACT per abstract.]

**#455 FinRegimeBench, score 48 → WATCH.** Han/Qu, arXiv:2611.39172v1, submitted 29 Nov 2026. Shared-protocol benchmark for self-supervised regime identification across asset classes; some methods show modest average gains but no persistence across periods vs simple correlation/vol features. Regime lane; evaluation-design caution for the TSMOM gate (Build 3). [FACT per abstract.]

**#454 Bermudan model-free lower bound, score 45 → WATCH (band floor).** Misirpashayev, arXiv:2611.38922v1, submitted 28 Nov 2026. Sharp model-free lower bound for Bermudan options via optimal semi-static subhedge (generalises Piterbarg's Canary affine straddle–butterfly); no minimax gap. Parity lane (Desk 6): constructive subhedge bounds are the deterministic check that outranks model output. [FACT per abstract.]

**#456 BCMOS HMM order selection, score 45 → WATCH (band floor).** Khalil/Leung, arXiv:2611.38469v1, submitted 28 Nov 2026. Behavioural-complexity order selection for overparameterised HMMs; on the MSFT limit-order-book dataset selects K=15 vs BIC at the boundary K=30. Microstructure/regime lane. [FACT per abstract.]

**#457 Anchored regime identification, score 45 → WATCH (band floor).** Allain/Kogelbauer, arXiv:2611.41189v1, submitted 30 Nov 2026. Semi-supervised regime ID anchored on 14 historical template months; Student-t HMM allocation Sharpe 1.19 vs 0.98 Hungarian / 0.83 constrained EM, 9.16%/yr, 17.08% max drawdown (buy-and-hold US equities 11.07%/yr, 50.95% DD). Portfolio lane; regime-stability idea only. [FACT per abstract; INFERENCE: Sharpe comparison is in-sample-tuned by construction — treat as suggestive, not evidence.]

**#460 Correlation-mixture VaR/ES learning, score 45 → WATCH (band floor).** He/Rachev, arXiv:2611.39301v1, submitted 29 Nov 2026. Learning mixture weights over equal mixing is statistically inconclusive for 1-day VaR/ES on 4 ETF portfolios over 3,772 dates. Honest null; risk-measurement lane only. [FACT per abstract.]

**ARCHIVE on band discipline (scores 25–43, no desk transfer or out-of-lane):** #458 Zhang LLM unanimous-bullish 37 (correlated LLM errors, ρ=0.96, 1.03 effective voters — interesting caution, but LLM-signal lane, no desk use); #459 Chaouch intraday-curve VaR/ES 42; #461 Muthu causal-network HRP 43 (honest null, code link stated NOT verified); #462 Tamura pattern dictionaries 39; #463 Liu KAPM factor zoo 39; #464 Ren LLM-agent observability survey 36; #465 Chen VaR diversification 30; #466 Lim/Zhang basket-quote recovery 33; #467 El Kaissi graphon repayment 25; #468 Lin/Sun/Wang OT order statistics 30; #469 Bagheri Bates American-put numerics 39.

**Triage exclusions (no ledger rows):** 2611.41377 stablecoin depeg losses (DeFi/crypto); 2611.41622 pairing-bias AMM (crypto); 2611.41626 puAMM prediction markets (prediction markets out of scope); 2611.40635 ruin theory with risky investments (insurance); 2611.38999 HF-data randomness beacon (crypto); 2611.38845 consumption/wealth Pareto trap (macro theory).

**No TEST/INTEGRATE movement** — run max 62 (QuantCortex), below the 65 TEST band. LOO cut range stands at 26–36% (47–48% NVDA-only, Nov 23/26 windows) — not re-litigated.

**Ledger:** all 24 candidates appended to `~/workspace/hedge-desk-research/quant-lab-ledger.md` as #446–#469 (468 rows total), plus the 2026-12-01 Jidoka log note. *Filing note: the desk agent's ledger-row draft listed #460's disposition column as ARCHIVE while its section text and Jidoka note both say WATCH (band floor, score 45); filed as WATCH per the section text — the agent's own follow-up column ("watch only") agrees.*

---

## 5. Weather / War / Logistics Futures Events

**Lead catalyst today: Hormuz mine strikes.** [FACT] Three oil tankers struck naval mines while leaving the Strait of Hormuz on Tue Dec 1, causing explosions and fires, per Iran's Revolutionary Guards navy via Iranian state media (Reuters, Dubai, Dec 1). Two were first reported, then a third caught fire north of Oman's Musandam peninsula on a route Iran calls unauthorised. [FACT] Iran closed the Strait after Israel/US attacks in late February and says it will not reopen to normal shipping unless Washington lifts its naval blockade of Iranian ports and ends the war. [FACT] Houthis have stepped up attacks on Saudi energy infrastructure in recent weeks — claimed strikes on Jeddah port, gas facilities in the Eastern Province, and a gas facility at Khamis Mushait, which Saudi authorities said caused a limited fire but did not affect operations. [FACT] Kpler (via Borsa, Nov 30): Hormuz oil flows running ~10m b/d on a 7-day average vs a ~17m b/d baseline ex-Iran. [INFERENCE] Empty-tanker capacity into the Gulf reportedly down ~40% since late August (Moomoo, via Reuters) — if true, the flow constraint binds before any physical supply cut does.

### Catalyst table

| Event / date | Reported fact | Inference / market read | Source + as-of |
|---|---|---|---|
| Hormuz mine strikes — Dec 1 | [FACT] 3 tankers hit mines, fires; IRGC statement via state media. | [INFERENCE] Risk premium returning after November's plunge; Ritterbusch: "evaporation in risk premium… is reversing as attacks… escalate." Front-month crude +~2% by 0730 GMT, +~4.5% by US afternoon — the day's dominant price driver. | Reuters via Euronext/KRRO, Dec 1, 0730 GMT print |
| OPEC+ 42nd ministerial — Sun Nov 29 | [FACT] December output targets held steady; 2027 quotas deferred; capacity consultations continue through end-March, next ministerial decision Jun 6, 2027 (or earlier). ~2m b/d voluntary cuts remain through Dec 31, 2026. Kpler: hold extends through Q1 2027. | [INFERENCE] Six more months of quota uncertainty (Paratus: meeting "billed as the roadmap for 2027… delivered six more months of uncertainty"); deferred contracts, not prompt barrels, carry the surplus risk. | WSJ / Stonex / Reuters, Nov 30–Dec 1 |
| Iraq / OPEC cohesion — Nov 30 | [FACT] Reuters reported Iraq considering suspending/exiting OPEC; Iraq sought ~5.9m b/d quota vs ~4.9m proposed (current 4.431m, pumps ~5m). [FACT] Iraq oil ministry rejected the exit reports, calling the capacity review technical. Saudi minister: 2027 decision could slip past June if Hormuz/Bab el-Mandeb disruptions persist. | [INFERENCE] Cohesion risk is headline, not (yet) supply: no member has cut or raised output on this. | Reuters via TTNews / Seeking Alpha, Nov 30–Dec 1 |
| EIA Weekly Petroleum Status Report — Wed Dec 2, 10:30 ET | [FACT] Last print (w/e Nov 20, released Nov 25): commercial crude +1.1m bbl to 418.9m; Cushing −0.5m to 25.6m; SPR −2.9m to 273.5m, lowest since 1982; refinery utilisation 97.5%. WSJ survey for w/e Nov 27: crude +0.1m to ~419m (range −2.1m to +3.0m), gasoline +1.5m, distillate +1.0m, utilisation 97.3%. | [INFERENCE] A fourth straight weekly build would confirm the glut narrative the curve is already pricing in deferred months; a draw vs the +0.1m consensus would be the near-term bullish surprise. | EIA table 4 (eia.gov); WSJ survey via Morningstar, Dec 1, 12:57 ET |
| API weekly inventories — Tue Dec 1 evening | [FACT] API print due this evening (subscriber-only); no verified print available at run time. | — | UNVERIFIED at 13:30 PT — do not trade the number until EIA confirms Wed. (One search hit citing a 5.3m build refers to the w/e Nov 13 week, stale — disregarded.) |
| EIA nat-gas storage — Thu Dec 3, 10:30 ET | [FACT] Last print (w/e Nov 20, released Nov 25): first withdrawal of season, −24 Bcf to 3,858 Bcf; −2.0% vs year-ago, +2.1% (+80 Bcf) vs 5-yr avg 3,778 Bcf. Reuters poll for w/e Nov 27: −14 Bcf vs 40 Bcf 5-yr avg; NGI −20 Bcf; Arc Research model −41 Bcf. | [INFERENCE] A ~14 Bcf draw widens the surplus to ~106 Bcf (+2.8%) — bearish for Jan gas unless a mid-Dec cold shot materialises. | EIA via Premier Energy / TradingNews, Dec 1 |
| USDA — final Crop Progress, Mon Nov 30 | [FACT] Final 2026 report: corn 97% harvested (vs 99% last yr / 5-yr avg); winter wheat 91% emerged; 57% good-to-excellent, +3pts w/w, 4th straight weekly rise, vs 37% 5-yr avg; Kansas 65% (+5pts), Oklahoma 47% (+8pts). Reports resume April 2027. | [INFERENCE] Strong fall wheat establishment removes a near-term weather premium from wheat; no fresh USDA catalyst until WASDE Dec 10. | USDA NASS via DTN / Pro Farmer, Nov 30, 3:02pm CT |
| USDA WASDE — next Thu Dec 10, 12:00 ET | [FACT] Last WASDE (Nov 10, #677): corn 2026/27 prod 15,893m bu, carryout 1,758m, farm price $4.60; soy prod 4,574m, carryout 300m, $12.10; wheat prod 1,534m, carryout 743m, $6.20. No WASDE today. | — | USDA WASDE page; Lakefront Futures summary |
| Section 301 tariffs — Nov 25 determinations | [FACT] USTR affirmative determinations on 14 economies; proposed tariffs NOT in force. Singapore: up to 20% net of existing Sec. 301, 10% with a reciprocal trade agreement. India up to 25%, Vietnam up to 35%, China up to 20% net. Comments due Jan 5, 2027; hearings Jan 25, 2027. Singapore METI (Nov 26) rejected the findings ("very disappointed"). No new development Dec 1. | [INFERENCE] The Jan 5 comment deadline is the next real decision point; until then this is a supply-chain cost overhang, not a realised duty — most direct for NVDA's Singapore-centred chip flows (see below). | USTR via KPMG / Kelley Drye; Singapore METI, Nov 25–26 |
| NVDA — Huang testifies — today, Dec 1 | [FACT] Huang gave closed-door, transcribed, under-oath testimony to House Foreign Affairs + Select Committee on China from 9am ET; prepared statement: Nvidia complied with all export-control/national-security laws, did not knowingly sell to diverters, believes Megaspeed did not divert chips to China, denies giving Alice Huang sensitive info; admitted "serious mistakes" over the affair. [FACT] Next: NVDA GC Tim Teter Wed Dec 2 (same committees); Huang public before Senate Banking Thu Dec 3, 10am, "Protecting America's AI Advantage." Congress weighing Chip Security Act / MATCH Act / AI Overwatch Act. | [INFERENCE] Testimony is the opening act of a longer inquiry (new Congress seated in January); near-term NVDA catalyst is Thu's public hearing, not today's closed session. The Nov 19 BIS rule's 90-day licensing window (~Feb 17) and the reported Dell/Supermicro shipment halt to Malaysia/Singapore/Thailand/Indonesia remain the live supply-chain overhang — whether the halt is temporary is still UNVERIFIED. | NPR/WHRO, USA Today, NY Post, Dec 1 (updated 11:21am ET) |
| Gold / rates backdrop — Dec 1 | [FACT] COMEX front-month gold settled $3,600.40 on Dec 1, −$37.30 (−1.03%), 4th-lowest settlement of the year, −32.3% off the Jan 29 record $5,318.40; Nov was −6.4%, a 3rd straight monthly fall. UBS cut year-end target to $4,250 from $4,500. | [INFERENCE] Gold fell even as oil spiked — the day's move was a rates/dollar move, not a safe-haven bid. | Dow Jones via Morningstar / WSJ, Dec 1, 13:49 ET |

### Futures pricing — what the curves are saying

Yahoo Finance v8 chart pull, Tue Dec 1 ~13:26 PT (16:26 ET); closes are the last 4 sessions incl. today where shown:

| Contract | Level | Day move | Curve read |
|---|---|---|---|
| WTI Jan-27 (CL=F) | **$86.21/bbl** | +$3.81 (+4.6%) vs Nov 30 settle $82.40 | [FACT] Steep backwardation: Nov 30 settlements (NYMEX via Databento, GetArc): M1–M2 +$0.98, M1–M12 +$10.26 (75th pct of 5-yr). Prompt tight, deferred soft. |
| Brent Feb-27 (BZ=F) | **$92.00/bbl** | vs Jan-27 settle $95.66 — NOT comparable: Jan expired Nov 30; Feb is the new front month. Reuters 0730 GMT: Feb $92.21, +2.0% | [FACT] Backwardation, stronger than WTI: Nov 30 M1–M2 +$2.48, M1–M12 +$16.59 (85th pct of 5-yr). Feb–Dec-27 strip ~$94.61 → ~$79.43 (OilMeme, secondary aggregator — its Feb print runs ~$2.60 above Yahoo/Reuters, so treat strip levels as approximate, shape as corroborated). |
| Brent–WTI | ~$5.7–$8.0 | Nov 30 front-month spread $8.04 | [INFERENCE] Wide spread + backwardation = market paying for prompt waterborne barrels while pricing a 2027 surplus further out (EIA Nov STEO: global inventories +3.5m b/d avg H1-2027; Goldman via press: Brent ~$88 avg in 2027, ~$78 by Dec — secondary). |
| Nat-gas Jan-27 (NG=F) | **$3.517/MMBtu** | +$0.13 (+4.0%) vs Mon settle $3.383 — a bounce, after −9.8% in a week ($3.750 → $3.383) | [FACT] Winter strip is the tell: Feb ~$3.01, Mar ~$2.34, Jan–Mar strip ~$2.91 — lowest in 5 yrs (Premier Energy). Curve prices warm December + record LNG demand + record production (116.4 Bcf/d) as a wash, with weather as the swing factor. |
| Gold (GC=F) | **$3,630.80** (Yahoo) vs **$3,600.40** Dec-1 COMEX front-month settle (Dow Jones) | −1.03% on the day (settle basis) | [UNVERIFIED] The ~$30 gap between the Yahoo print and the reported Dec front-month settle is not reconciled — likely a contract-month difference (Dec vs Feb most-active); do not quote either as "the" gold price without its contract. Direction is agreed: down. |
| Corn / soy (ZC=F, ZS=F) | $4.605 / $12.73 | Yahoo 5-d closes jumped ~4.5% / ~1% into today | [UNVERIFIED] Likely a Dec→Mar contract roll, not a price move — do not use as a market signal. Fundamentals unchanged from Nov 10 WASDE. |

### Watchlist read-through
- **NVDA — direct.** Huang testimony today + Senate Banking Thu + BIS 90-day window (~Feb 17) + Section 301 Singapore 20% proposal all hit the same Singapore-centred export-control channel. No new restriction was announced today. [INFERENCE] The desk-relevant risk is a further tightening (legislation or BIS action), not today's testimony itself.
- **SPY / QQQ / AAPL / MSFT / TSLA — indirect only.** No fresh desk catalyst today for any of them. [INFERENCE] A sustained +$4/bbl crude move is an energy-cost / margin headwind for the broad market and a tailwind for energy names, but one day of Hormuz premium against a curve still pricing a 2027 surplus is not a regime change.
- **Energy curve tension (the one thing to watch):** prompt backwardation (75th–85th pct of 5-yr) vs deferred pricing of a large 2027 surplus. [INFERENCE] The market is paying up for barrels today while betting on glut next year — that tension resolves either by Hormuz flows actually falling (prompt stays bid, deferred rises) or by flows normalising (prompt gives back the ~$4, deferred unchanged).

**Desk verdict: Hormuz escalation is today's real catalyst; everything else is calendar.** [FACT] Three tankers mined Dec 1 is the first multi-vessel Hormuz incident in this cycle and it lifted prompt crude ~4.5% against a still-bearish deferred curve. OPEC+ deferred the 2027 decision to June, EIA crude lands Wed 10:30 ET (consensus +0.1m bbl), EIA gas Thu (consensus −14 Bcf vs 40 Bcf avg), WASDE Dec 10, Section 301 comments Jan 5. **What would change it:** (1) verified Hormuz flow data (Kpler/PortWatch) showing flows materially below the ~10m b/d 7-day average, or a fourth incident / closure escalation — prompt stays bid and deferred reprices up; (2) EIA Wed printing a build well above +3m bbl or a draw — settles the glut-vs-tight prompt question; (3) any new BIS/legislative chip-export action out of Thu's public Huang hearing — direct NVDA catalyst; (4) a cold-shot forecast shift before Thu's gas storage print — Jan gas re-rates off the $2.91 winter strip. Absent those, today's crude spike reads as a geopolitical premium on top of a surplus-priced curve, not a trend change.

**Nothing material from:** USDA today (next WASDE Dec 10); Section 301 (no Dec 1 development); API (print pending this evening, UNVERIFIED at run time).

---

## 6. Box / Parity Observer

**Bottom line: nothing material this week on parity itself. Two Cboe market-structure items in the last 7 days are worth one line each; the SPY box check shows mid-price noise, not an arbitrage.**

### 1. Index methodology / market structure — new in the last week

- **[FACT]** Cboe filed to list **binary equity options** on individual stocks and ETPs (filed Nov 13, 2026; SEC notice Nov 24, 2026 — Release No. 34-106980, SR-CBOE-2026-087). Cash-settled, European-style, PM settlement, $100 exercise settlement amount, 100 multiplier, new Rule 4.90. Source: sec.gov. Adjacent to this desk, not a parity change: binaries are a new payoff type, and their pricing/replication does not alter put-call parity on vanilla SPX/SPY options.
- **[FACT]** Cboe launched **binary options linked to company-reported metrics (KPIs)** at 23 public companies on Nov 24, 2026, offered via Robinhood at launch (binary call pays $1 if the reported metric meets/exceeds threshold, else $0). Source: Cboe/Robinhood contract descriptions via press coverage Nov 29. Market-structure novelty only; no parity implication for the watchlist.
- **[FACT, recent not this week]** AM-settled weekly SPX options under symbol **SPXO** began listing Nov 9, 2026 (first expiries Nov 18 and Dec 16, 2026, aligned to VIX settlement Wednesdays); SPXO sits on matching unit 33 with SPX, price-time allocation (SPX remains pro-rata), complex orders allowed across SPX/SPXO/SPXW. Source: cboe.com, Nov 9, 2026. Relevance: SPXO gives a second AM-settled SPX series for parity/box construction on VIX-settlement dates — worth watching for any SPXO-vs-SPXW settlement-basis pricing, none observed yet.

### 2. Published parity-violation analysis — last week

- **[FACT]** No new academic or exchange parity-violation paper in the Nov 24–Dec 1 window found. Closest recent work, both pre-dating this week: Useong Shin, *"The Cost of a Free Lunch"* (Aug 24, 2026) — quoted SPX/RUT put-call parity residuals vs traded futures are near zero, but the option-implied discount factor sits a median **~37bp** above the OIS curve (>98% positive), framed as an implementation/funding wedge, not a tradable violation; and Shin, *"The P behind Q"* (May 26, 2026, v3) — same carry-gap finding. **[INFERENCE]** The desk's standing read is unchanged: quoted parity is tight; the wedge lives in funding/carry space, not in executable price space.
- **[FACT, practitioner]** Solvinc measurement (Nov 12, 2026, CBOE delayed SPX chain, 31,016 contracts): SPX box-implied financing **3.86%** short-end, **5.16%** at 435 days vs ~5.39% first-tier IBKR margin. Same piece demonstrates naive box math on delayed quotes producing −95.66% to +186% — stale-quote noise amplified by subtracting four legs. Source: blog.solvinc.io. Corroborates the desk's own check below.
- **[FACT]** Saxo Options Briefs (Nov 2 and Nov 5, 2026) report put-call parity on the Nov 18 SPX options at 20.16 and 17.73 respectively, in line with the corresponding VIX futures settlements — parity holding in practice. No equivalent check published in the last week.

### 3. SPY box sanity check — live Yahoo pull, Dec 1, 2026 ~12:52 PST

**[FACT]** Pulled SPY Dec 18, 2026 (nearest monthly, T = 17d) options via Yahoo v7 with cookie+crumb handshake. SPY last **$738.95** at pull time. Mid-price long-box costs (buy low call, sell high call, sell low put, buy high put):

| Box | Cost | Width | PV of width @ 4.3% | Implied rate |
|---|---|---|---|---|
| 680 / 700 | $19.93 | $20 | $19.96 | 6.99% |
| 670 / 690 | $20.17 | $20 | $19.96 | negative (impossible) |
| 690 / 710 | $19.69 | $20 | $19.96 | 32.99% |

**[INFERENCE — labelled, not a verdict]** The three boxes scatter ±$0.2–0.3 around the 4.3% present value, including one cost above the width itself. That is mid-price noise, not mispricing: deep-ITM SPY call bid/ask spreads run ~$2.80 wide (e.g. Dec 680C 59.81/62.61), and a box is a difference of four legs, so spread noise swamps the ~$0.04 of carry in a 17-day $20 box. **No executable parity signal — UNVERIFIED as an arbitrage read.**
**[FACT — limits]** SPY options are American-style on a dividend-paying ETF, so unlike a European cash-settled SPX box the payoff is not deterministic (early-exercise/dividend risk); a clean SPY box deviation would not by itself prove a risk-free arbitrage. Deterministic parity (the math that outranks models) applies to the SPX box, not the SPY box — this check is a liquidity/noise read only.

**Desk verdict:** No parity violation, no new index-methodology change affecting parity, and no action. Watch items: (a) SPXO-vs-SPXW pricing around the Dec 16 VIX settlement; (b) whether Cboe binary options draw any parity/replication commentary once listed.

---

## 7. Bonds & Rates desk (Desk 7 — consolidated deliverable)

**Status: desk ran clean. Module `rates_environment()` returned REAL_FRED_RATES, pulled ~13:26 PT Dec 1; observations dated Nov 30 (Monday close). All 10 core indicators refreshed from FRED pulls this session. New data today: October JOLTS only. Tally UNCHANGED: 5 HIKE / 0 CUT / 5 NEUTRAL. Call UNCHANGED: 25bp hike on Dec 9.**

**F1–F9 status — STILL OPEN, verified this session, not carried:** Sentry W49 said the rates_desk autopsy findings F1–F9 were open and unaddressed since Nov 18. Today's live module output confirms it: `fed_funds_change_over_window` is still the unsigned `"0.01"` with no baseline date/level (F1); no DFEDTARU/L target-range fields exist (F2); `spread_10y_2y_points` is still `"19.00"` and `curve_slope` `"0.023750"` with units unlabeled (F3); `data_source` is still hardcoded `"fred-public-csv-http-200"` (F6). **The module's fed-funds change and curve-slope fields are NOT cited anywhere below.** The slope and funding spreads in §1 are my own arithmetic on same-date FRED levels, labeled as such, in basis points — no vintage mix, no module field.

*Module gap, flagged again: `rates_desk` exposes only `rates_environment()` — it does **not** return the 10 core indicators. The indicator table below was built by pulling each FRED series through the module's own `fred_series_rows` helper, same transport. No Yahoo yields were substituted anywhere.*

### 1. Rates table (FRED, `rates_desk.rates_environment()`, pulled ~13:26 PT Dec 1)

| Read | Value | As-of |
|---|---|---|
| EFFR (fed funds effective, DFF) | 3.89% | Nov 30 |
| 2Y Treasury (DGS2) | 4.74% | Nov 30 |
| 10Y Treasury (DGS10) | 4.93% | Nov 30 |
| 2s10s slope (own arithmetic on same-date levels: 4.93 − 4.74) | +19bp, upward-sloping | Nov 30 |
| SOFR | 4.03% | Nov 30 |
| OBFR | 3.89% | Nov 30 |
| SOFR − EFFR funding spread (own arithmetic: 4.03 − 3.89) | +14bp | Nov 30 |

**Direction of change (FACT, dated FRED levels):** vs Nov 27 (2Y 4.69%, 10Y 4.94%, spread +25bp — same module's history rows), the 2Y rose +5bp, the 10Y fell −1bp, and the curve flattened 6bp to +19bp. Funding is calm: SOFR sits 14bp over EFFR (was +10bp), OBFR equals EFFR — no funding stress. (FACT)

### 2. Core-indicator table (all pulls this session; FRED unless noted)

| Indicator | Trigger rule | Today's read | Signal | Broker POV |
|---|---|---|---|---|
| Core PCE (PCEPILFE, BEA via FRED) | HIKE if y/y > 2.5% or m/m > +0.25% | **Oct: y/y +3.26%, m/m +0.29%** (131.312 vs Sep 130.929; Oct 2025: 127.165; Sep y/y +3.14%). Released Nov 25; no revision this session. | **HIKE** | Anchor the discount rate to the higher regime. The target variable is not softening: y/y rose from +3.14% to +3.26%. Do not re-anchor on a soft CPI print; PCE is the decision variable. |
| Breakevens (T5YIE / T10YIE) | HIKE if > 2.75% | **2.17% / 2.15%** (Nov 30), from 2.16% / 2.15% (Nov 27). | NEUTRAL | Anchored market expectations: no credibility crisis in the bond market. Room for 25bp, not a forced 50bp. Tripwire remains a break above 2.75%. |
| Michigan expectations (MICH, U-M) | HIKE if yr-ahead > 3.5% | **3.7% yr-ahead, Nov final** (U-M release Nov 20; prelim 4.3%, Oct 4.7%). FRED MICH still lags at Oct 4.7% — manual marker, as standing. | **HIKE** | Still fires, but only 20bp above the tripwire. The credibility gap vs breakevens (3.7% vs ~2.15%) narrowed sharply from the Nov 13 read. A Dec 4 prelim below 3.5% flips this NEUTRAL. |
| Payrolls, 3-mo avg (PAYEMS, BLS) | HIKE if > +150k; CUT if < +50k | **3-mo avg +137k** (Aug +186k, Sep +60k, Oct +165k; levels 158,882 / 159,068 / 159,128 / 159,293). No new print — Nov jobs report lands Dec 4. | NEUTRAL | Rule as written: NEUTRAL. The +165k October print does not override the average. |
| Initial claims, 4-wk avg (ICSA, DOL) | CUT if > 300k; NEUTRAL < 250k | **196,000** (w/e Nov 21: 189k; prior three weeks 191k / 202k / 202k). No new print — next release Dec 3. | NEUTRAL | No action. Check every Thursday; a 4-wk average above 300k flips labor to CUT before payrolls confirm. |
| Job openings (JTSJOL, BLS) | HIKE if 3-mo change positive | **7,739k, Oct 2026 — NEW TODAY** (BLS USDL-26-1744, released Dec 1, 10:00 ET; Sep revised 7,523k → 7,525k). Jul→Oct **+404k** (7,335k → 7,739k). Highest since May 2024; beat Reuters consensus ~7.45M (FXStreet 7.46M). Hires 5.365M (down 104k), quits 3.3M, layoffs 1.6M (lowest since Jun 2024). | **HIKE — stronger than Nov 30** | Demand has not rolled over; it accelerated past every estimate in Bloomberg's survey. This rules out the "labor is cracking" case for a hold and is the last JOLTS read before the Dec 8–9 meeting. |
| Real GDP (GDPC1, BEA) | HIKE if > 2.5% annualized | **Q3 +4.3% annualized** (second estimate, Nov 25; levels 24,665.201 vs Q2 24,408.011). Unchanged this session; third estimate Dec 23. | **HIKE** | Above-trend growth removes the "restraint is biting" objection. Growth is the backdrop, not the trigger — the prints that can move the call before Dec 9 are claims (Dec 3) and the Dec 4 jobs report. |
| Housing starts (HOUST, Census) | CUT if −5% over 3 months | **1,309k, Oct** (Sep 1,191k). Jul→Oct **−4.4%**; Sep→Oct +9.9% m/m. Unchanged this session. | NEUTRAL | The CUT signal lapsed on the October bounce and stays lapsed. The strongest counter-evidence to a hike remains weakened, which is why the call is 25bp with no CUT vote in the tally. |
| High-yield OAS (BAMLH0A0HYM2) | CUT if > 5.00%; NEUTRAL < 4.00% | **3.60%** (Nov 30), down from 3.68% (Nov 27); peaked 3.77% Nov 25–26. Up +40bp since Nov 12 (3.20%). | NEUTRAL | No stress, and the widening paused: −8bp off the Nov 27 read. The +40bp move since Nov 12 is still the one line to watch in this set. Tripwire 5.00%. |
| FOMC vote & guidance | HIKE if dissents favor tightening / language turns hawkish | Oct 28: held 3.75–4.00%, 10–2, Cook + Hammack for +25bp. **Nov 18 minutes: "almost all participants judged that… further action to raise the target range… would likely be appropriate"; "a couple" said >25bp could warrant consideration in December if inflation data were unfavorable; the hold itself was a "close call" for some.** (FACT — minutes text via Federal Reserve, corroborated by multiple reports.) No new vote or guidance this session. | **HIKE** | Weight the minutes above the vote: 10–2 understated the division, and the Committee put a >25bp December move on the record. The Dec 8–9 meeting carries a Summary of Economic Projections — the dots, not just the decision, are the signal. |

**Tally: 5 HIKE (core PCE, Michigan, JOLTS, GDP, FOMC) / 0 CUT / 5 NEUTRAL (breakevens, payrolls, claims, housing, HY OAS).** No change vs Nov 30. The only new print today (JOLTS) strengthened an existing HIKE vote.

### 3. Market pricing vs the indicator read

**Kalshi, direct API pull this session (~13:28 PT Dec 1), Dec-2026 meeting (`KXFEDDECISION-26DEC`):** 25bp hike **$0.93** (bid 0.93 / ask 0.94, prev 0.95); more than 25bp **$0.06** (0.05/0.06, prev 0.04); hold **$0.02** (0.01/0.02, prev 0.03); cut 25bp $0.01; cut >25bp $0.01. Five lasts sum to $1.03 (3-cent over-round). **Total hike $0.99.** (FACT)

**Change vs Nov 30:** 25bp $0.95 → $0.93 (−2c); the >25bp tail $0.03 → $0.06 (doubled); hold $0.02 unchanged. The size question is not fully settled: the tail is re-pricing up, not down. **Prev-field wobble, flagged (same class as Sentry W49 MO4):** today's >25bp `prev` reads $0.04 while Nov 30's last was $0.03 — a 1c inconsistency in Kalshi's own prev field; lasts and bid/ask are the reliable fields.

**CME FedWatch:** not directly readable (embedded app, no public text API). Secondhand reads dated Dec 1 converge at **92–96% for a 25bp hike** (FXStreet 92.6% / 7.4% for 50bp; Reuters via CNBC 92%, later updated 94% / 6%; Hindu BusinessLine 92% / 8%; Fool 96%; futures-implied 91.2% per predictionmarketspicks, 6:30 AM ET). **The Nov 30 "~99.6–99.9%" figure is NOT carried forward** — it does not reconcile with today's 92–96% range for the same outcome and was likely a total-hike or stale snapshot; the direction (near-certain hike) is unchanged, the precision is not. (INFERENCE from convergent secondhand reads; label the FedWatch figure secondhand, not direct.)

**Disagreements, named:** (1) Indicators vote direction, not size — no rule distinguishes 25bp from 50bp; markets now split $0.93 vs $0.06, and the tail moved against the 25bp-only read today. (2) **Gov. Waller is the one disconfirming voice:** Nov 10 London speech — "a 50-basis-point hike… should be considered at the December meeting" if October CPI ran hot (it did); Nov 18 CNBC interview — 50bp in December or an explicit signal of a January hike, to "shock people" out of accepting ~3% inflation. (FACT, multiple sources incl. direct quotes.) Waller is one of 12 votes; markets price his 50bp at ~6%. (3) **January is the live question:** Kalshi Jan-2027 meeting, pulled this session — 25bp hike $0.55 (unchanged, prev 0.55), hold $0.42 (prev 0.41), >25bp $0.02, cuts $0.05 combined. Roughly a coin flip leaning to another hike. (FACT) (4) **JOLTS vs the tail — INFERENCE, not causation:** today's JOLTS beat (7.739M vs ~7.45M expected, highest since May 2024) is the only new data in the window before the >25bp tail doubled $0.03 → $0.06. The timing fits; no market source attributes the move to JOLTS. Treat as coincidence until a source says otherwise.

### 4. Verdict — thesis / evidence / what would change it

**Thesis:** 25bp hike on Dec 9, target range to 4.00–4.25%. Direction is no longer a judgment call: the target variable (core PCE) sits at +3.26% y/y, the Committee's own minutes say "almost all" expect further hikes, today's JOLTS beat removed the last labor-softening argument, and markets price a hike at $0.99 total (Kalshi) / 92–96% for 25bp (FedWatch, secondhand). (INFERENCE from the FACTs above.)

**Evidence:** core PCE m/m +0.29% and y/y +3.26% (both triggers fire); JOLTS 7,739k, highest since May 2024, above every Bloomberg-survey estimate; GDP second estimate +4.3%; Nov 18 minutes (close-call hold, >25bp on the record); Kalshi 25bp $0.93, FedWatch ~92–96% secondhand. Counter-evidence, fairly stated: Michigan at 3.7% is only 20bp above its tripwire; breakevens ~2.15% and falling; HY OAS is +40bp since Nov 12; the >25bp tail doubled today. None of it reaches a tripwire.

**What would change it:** (a) Nov jobs report Fri Dec 4, 8:30 ET — a sharp payrolls miss plus claims 4-wk avg spiking toward 300k (FactSet consensus +85k, unemployment 4.1% — secondhand via TradingView); (b) Dec 4 Michigan prelim below 3.5% (flips that indicator NEUTRAL, though the tally would still favor hike); (c) nothing left on the JOLTS leg — the last pre-meeting read printed today and went the hawkish way. November CPI lands **Dec 10, 8:30 ET (BLS schedule, FACT)** — after the decision, so it cannot change December; it frames January. Q3 GDP third estimate Dec 23.

**Calendar before the decision:** claims Dec 3; Nov jobs + Michigan prelim Dec 4; FOMC Dec 8–9 (decision Dec 9, 14:00 ET, with SEP/dots); Nov CPI Dec 10.

### 5. Graham lens (arithmetic, not opinion)

10Y at **4.93%** (Nov 30) vs 4.94% (Nov 27). At assumed perpetual growth g = 3.00%, Gordon multiple 1 ÷ (r − g): **51.81x** now vs 51.55x on Nov 27 — **+0.5% expansion**, essentially flat. Duration ≈ 8 puts the −1bp move at ≈ **+0.08%** on a 10-year position (approximation; ignores convexity). The margin of safety is unchanged on the rate side: re-anchor to 4.93%. The defensive read stands: the bond side pays ~5% on a contractual claim, so equity risk must be compensated from price — a wider required discount, not a chase for yield. Earnings-yield vs bond-yield spread: UNVERIFIED (no S&P earnings yield from a primary source this session; no spread asserted).

**Sources:** `rates_desk.rates_environment()` + `fred_series_rows` pulls, Dec 1 ~13:26–13:28 PT (FRED: DFF/DGS2/DGS10/SOFR/EFFR/OBFR, PCEPILFE, T5YIE, T10YIE, MICH, PAYEMS, ICSA, JTSJOL, GDPC1, HOUST, BAMLH0A0HYM2 — all observations dated Nov 30 or earlier as noted); BLS JOLTS release USDL-26-1744, Dec 1, 10:00 ET (bls.gov); Kalshi trade API v2, Dec 1 ~13:28 PT; CME FedWatch via FXStreet / Reuters / Hindu BusinessLine / Fool / predictionmarketspicks, Dec 1 (secondhand); Federal Reserve Nov 18 minutes (prior verified record, no new read this session); FOMC calendar Dec 8–9, decision Dec 9 14:00 ET (federalreserve.gov via Polymarket resolution source and multiple Dec 1 reports).

**Desk 7 headline for the package:** JOLTS printed 7.739M today — highest since May 2024, above every estimate — and the >25bp tail doubled to $0.06 while 25bp slipped to $0.93. Tally and call unchanged (5/0/5, 25bp Dec 9), but the size question reopened a crack: the market no longer prices 25bp as the only hike outcome.

---

## Run notes

- **Desk status:** all 7 desks delivered. Desk 3's first attempt completed but its full report was not delivered to the parent, so the single prescribed retry ran ~13:40 PT and delivered (live Yahoo pull 13:35 PT). The original report then arrived late (after the package was written) and carried a material correction — Finding 2, Yahoo's IV field understates true IV at short DTE (T=(DTE+1)/365 bias, verified by exact arithmetic) — so the Desk 3 section was amended: levels are now BS-solved straddle-implied vols (SPY ~17%, QQQ ~28%, NVDA ~82% front-week), the retry's NVDA Dec-2 UNVERIFIED flag is resolved, and the Dec-4 avoid-vs-caution disagreement is flagged in the section. No desk failed; no desk was silently dropped.
- **No failures requiring user alert.** Recovery was not exhausted on any desk.
- **Ledger:** Quant Lab candidates #446–#469 appended to `~/workspace/hedge-desk-research/quant-lab-ledger.md` (468 rows); 2026-12-01 Jidoka log note appended.
- **Files:** this package at `~/workspace/hedge-desk-research/2026-12-01.md`; IV inputs at `~/workspace/hedge-desk-research/nightly/2026-12-01-iv-inputs.json` (as_of 2026-12-01T06:54:47-08:00).
