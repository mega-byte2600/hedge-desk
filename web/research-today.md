# Hedge-Desk Daily Research — Sat 2026-11-28

**Run:** Sat 2026-11-28 ~13:30 PT (run_id c03a64ee-9fad-4e3e-99bc-1eecfa6b35c4). **Markets closed today (Saturday).** Thu Nov 26 Thanksgiving (closed); Fri Nov 27 half-day session (1:00pm ET close). Next open Mon Nov 30. All prices below are Fri Nov 27 half-day closes unless noted. **Watchlist:** SPY, QQQ, AAPL, MSFT, NVDA, TSLA. **Lens:** value investor — mispricings, intrinsic-value gaps, margin of safety. Every material claim is labeled FACT / INFERENCE / SPECULATION / UNVERIFIED.

## Decision-relevant items (synthesis)

1. **Desk 7 holds: 5 HIKE / 0 CUT / 5 NEUTRAL; Dec 9 25bp hike call intact.** Kalshi 25bp $0.93, total hike $0.96 (1¢ softer). HY OAS 3.77% — still +57bp since Nov 12, the only credit drift in the set. The single most flippable HIKE line is Michigan: Nov final 3.7%, only 20bp above the 3.5% tripwire; a Dec 4 prelim below 3.5% flips it NEUTRAL. Next decisive prints: Oct JOLTS ~Dec 2, claims Dec 3, payrolls + Michigan prelim Dec 4.
2. **OPEC+ decides Sun Nov 29; Brent Jan settled $95.44 Fri, expires Mon.** Headline Brent prints ~$92 (February) Monday with zero information content — re-anchor to February. Gulf escalation widened then faded ($98.06 intraday → $95.44); no new refinery/port hit since Jazan Nov 26. Hormuz flows ~54–55% of pre-war on the total-clearance series (a 31% series in the press is a different, ex-Iranian definition — flagged, not averaged).
3. **Premium: no clean IV-vs-realized verdict on any watchlist name.** Live ATM IV sits below 20d realized on all six, but every comparison is jump-contaminated (single- or two-day concentration 49–77% of 20d variance). Clean read arrives Dec 3 (AAPL/MSFT) and Dec 4 (SPY/QQQ/TSLA); NVDA stays contingent until ~Dec 22. NVDA Dec 4 IV humps to 84.6% into Dec 1 Huang testimony — avoid selling premium into it.
4. **Earnings: zero watchlist binary risk before Dec 11.** The tradable earnings risk is adjacent: Dec 1–2 software cluster (MRVL ±13.7%, OKTA ±15.8%, MDB ±16.5%, CRM ±10.6%, SNOW ±14.6%) and Dec 9 AVGO as the AI-demand checkpoint — with the AVGO/ADBE consensus-basis conflict still unresolved (Nasdaq $3.45/$5.11 vs MarketBeat/TipRanks $3.83/$6.33). Do not call a beat/miss on Dec 9 until the release states its basis.
5. **Quant Lab: run top is #419 (score 59, WATCH)** — concave pre-earnings IV curves predict earnings-day returns; directly checkable on the live Yahoo chain before the next watchlist earnings. 9 new rows (#416–#424), no TEST/INTEGRATE movement.

---

## 1. Earnings Event desk

**Verdict: No watchlist earnings Nov 28 – Dec 11, 2026 — verified afresh, not carried forward.** [FACT] Nasdaq earnings calendar API queried for every date in the window (Nov 28, 30, Dec 1–4, 7–11, plus weekend Dec 5–6) — each returned 200 with rows for other companies and no watchlist symbol among them. No release exists in-window, so no statement teardown was possible (CFA rule: read the release itself — there is none to read).

### Next watchlist reports (all beyond the window — estimates, UNVERIFIED)

| Symbol | Next report | Timing | Consensus EPS | Revenue est. |
|---|---|---|---|---|
| MSFT | Wed Jan 27, 2027 | TBA | $4.85 (range $4.82–$4.97) | $96.70B |
| TSLA | Wed Jan 27, 2027 | TBA | $0.50 (range $0.36–$0.88) | $29.28B |
| AAPL | Thu Jan 28, 2027 | TBA | $2.91 (range $2.83–$3.18) | $156.43B |
| NVDA | Tue Feb 24, 2027 | After close | $2.87 (Zacks) / $2.88 (TipRanks) | ~$130.80B |

Sources: Yahoo `quoteSummary` calendarEvents (live, cookie+crumb); Yahoo flags MSFT/TSLA dates as estimates, AAPL not flagged — all treated as UNVERIFIED until company-confirmed via IR. NVDA: Yahoo still shows only the Nov 17 report; Feb 24 per TipRanks/Zacks, "estimated / TBA (Not Confirmed)". TipRanks NVDA consensus drifted $2.80 → $2.88 across crawls — not settled. Nasdaq calendar returned no rows for Jan 26–28 / Feb 3–4 / Feb 23–24 [FACT] — consistent with dates too far out for Nasdaq's calendar.

### Adjacent prints in window (the actual earnings risk)

Consensus EPS and timing: Nasdaq calendar [FACT, pulled today]. Implied move = nearest-Friday-expiry ATM straddle mid ÷ price, Yahoo v7 options, Fri Nov 27 close marks. The straddle spans the report plus two extra days to Friday expiry, so it slightly **overstates** the pure earnings-day move — read as the through-expiry move.

| Date | Symbol | Timing | Nasdaq consensus EPS (# ests) | Implied move (expiry) | ATM IV |
|---|---|---|---|---|---|
| Mon Dec 1 | MRVL | After close | $0.79 (12) | **±13.7%** (Dec 4) | ~124% |
| Mon Dec 1 | OKTA | After close | $0.43 (10) | **±15.8%** (Dec 4) | ~141–145% |
| Mon Dec 1 | MDB | After close | $0.08 (9) | **±16.5%** (Dec 4) | ~148–151% |
| Tue Dec 2 | CRM | After close | $2.41 (13) | **±10.6%** (Dec 4) | ~96% |
| Tue Dec 2 | SNOW | After close | ($0.32) (11) | **±14.6%** (Dec 4) | ~130–134% |
| Tue Dec 8 | SNPS | After close | $3.09 (6) | **±10.9%** (Dec 11) | ~69–71% |
| Wed Dec 9 | AVGO | After close | $3.45 (10) — basis conflict | **±12.4%** (Dec 11) | ~78–81% |
| Wed Dec 9 | ADBE | After close | $5.11 (12) — basis conflict | **±10.5%** (Dec 11) | ~67% |
| Thu Dec 10 | COST | After close | $4.89 (11) | **±4.7%** (Dec 11) | ~30–33% |
| Thu Dec 10 | CIEN | Pre-market | $1.77 (8) | **±19.5%** (Dec 11) | ~117–126% |

Also Dec 1 after close: NTAP, consensus $2.14 (8 ests) [FACT] — no implied move computed. Dec 3 (KR, DG, ULTA, VEEV) and Dec 7 (TOL $4.89) outside the flagged set; no watchlist read-through. Historical average earnings-day move: **UNVERIFIED** for every name — no free source verified this run. Single prior print only: AVGO fell 2.4% the day after its Sep 2, 2026 report (reported $3.32 adjusted / $2.68 GAAP vs $3.22 est.) [FACT].

### ⚠️ AVGO / ADBE consensus-basis conflict — unresolved, re-verified today

| Name | Nasdaq consensus EPS | MarketBeat / TipRanks consensus EPS | Gap |
|---|---|---|---|
| AVGO (Dec 9) | $3.45 (10 ests) | **$3.83** (rev $34.90B) | 11% |
| ADBE (Dec 9) | $5.11 (12 ests) | **$6.33** (rev $6.83B) | 24% |

Both $3.83 and $6.33 figures re-verified today across MarketBeat and TipRanks [FACT]. **Do not resolve by picking one.** Working explanation [INFERENCE, not FACT]: Nasdaq's feed carries a GAAP-leaning figure while MarketBeat/TipRanks carry adjusted (non-GAAP). Supporting evidence: AVGO's Q3 FY2026 was reported as "$3.32 adjusted · GAAP 2.68" — the same ~$0.64 wedge pattern as the current $3.45 vs $3.83 gap. Nasdaq's own prior-year EPS also differs from MarketBeat's (AVGO $1.61 vs $1.95; ADBE $5.50 per MarketBeat) [FACT] — the feeds disagree on history too, corroborating a basis mismatch rather than a typo. The Dec 9 release itself settles which basis the company reports against.

### Value-lens read [INFERENCE]
No premium-into-a-binary-event trap for any watchlist name in the next two weeks. The Dec 1–2 cluster is the sentiment proxy: all five price double-digit moves; MDB ±16.5% and OKTA ±15.8% are the widest software straddles; a soft guide from any reads across to MSFT's cloud print in January. Dec 9 is the AI-demand checkpoint: AVGO's AI revenue guide is the closest proxy for NVDA demand read-through before NVDA reports Feb 24. CIEN ±19.5% is the widest straddle in the window — optical/AI-networking volatility; a CIEN blowout or miss moves the NVDA-adjacent tape. COST ±4.7% is the calm print — the only single-digit implied move; its read is on the consumer, not tech multiples.

**What would change it:** a company-confirmed watchlist date inside Dec 11; the Dec 9 releases settling the AVGO/ADBE basis; AAPL's Jan 28 date gaining/losing company confirmation, or NVDA's Feb 24 estimate moving.

Sources: Nasdaq earnings calendar API (`api.nasdaq.com/api/calendar/earnings?date=YYYY-MM-DD`, all window dates + Jan/Feb spot-checks); Yahoo `quoteSummary` + v7 options (cookie+crumb, Fri Nov 27 close marks); TipRanks NVDA earnings page; Zacks NVDA earnings calendar; MarketBeat AVGO/ADBE Dec 9 reports; TipRanks AVGO/ADBE pages; arincen AVGO earnings history.

---

## 2. Dividend Opportunity desk

**As-of:** Sat 2026-11-28 ~13:30 PT. **Window:** Nov 28 – Dec 25, 2026 (4 weeks). Sources: Nasdaq dividends calendar API (per-date pull, all 28 dates, live this session), Yahoo v7 quote (cookie+crumb, this session), issuer announcements. The two bases agree on every ex-date below. **Prices are Fri Nov 27 half-day closes — identical to yesterday's package; yields unchanged.** [FACT]

### Upcoming ex-dividend dates in window

| Symbol | Ex-date | Amount | Record | Payable | Forward yield | Increase / cut / special | Consecutive-increase count |
|---|---|---|---|---|---|---|---|
| NVDA | **Wed Dec 2, 2026** | $0.25/qtr ($1.00/yr) | Dec 2, 2026 | Dec 23, 2026 | 0.66% ($1.00 on $150.49) | None — re-declared at unchanged rate | UNVERIFIED (third-party figures only; not issuer-verified this run) |

[FACT — Nasdaq calendar row (announced 11/17/2026) + Yahoo v7 quote (exDividendDate 2026-12-02, divRate 1.00) + MarketBeat corroborating announcement 11/17, ex 12/2, payable 12/23.] The Nasdaq scan returned live rows on 20 of 28 dates (251 rows total) and **exactly one watchlist hit: NVDA, Dec 2**. No SPY, QQQ, AAPL, MSFT, or TSLA row appears on any scanned date Nov 28–Dec 25. [FACT]

### Increases, cuts, specials
- **No new increase, cut, or special dividend announced.** [FACT — Nasdaq calendar scan + news search for watchlist dividend announcements Nov 27–28, which surfaced no new declaration]
- **NVDA — re-declared, NOT a new increase:** the Nov 17, 2026 earnings release declared the $0.25 quarterly dividend at the **unchanged** rate. The actual increase was May 2026: $0.01 → $0.25. [FACT] Do not report the Nov 17 declaration as a raise. NVDA's TTM dividends paid are $0.52 (two $0.01 quarters + two $0.25 quarters) vs $1.00 forward — the step-up is already fully in the forward rate. [FACT — financecharts dividend history]
- **MSFT — increase already in effect, not new:** Sep 15, 2026 board raise $0.91 → $0.98 (+$0.07, ~7.7%); ex-date was Thu Nov 19 — outside this window. **First payment at the new rate lands Thu Dec 10, 2026** ($0.98/share) — a payment date inside the window, not an ex-date event; no action attached. [FACT, Microsoft newsroom + MarketBeat]
- **MSFT streak-count conflict, resolved per desk standard:** MarketBeat today says "23 Years" of consecutive growth; other screeners have said 25. The standardized definition (`dividend-count-standard.md`, issuer-verified Oct 5) is **24 consecutive annual increases** (incl. the Sep 2026 raise; initiated 2003; count increments on announcement date). [FACT] Do not drift to the screener figures — MarketBeat's 23 evidently counts on a payment-year basis, which the standard rejects.
- **AAPL streak count:** MarketBeat and financecharts both show 14 years of consecutive increases this session — but per the desk standard a count is not cited as FACT until verified against Apple IR, so it stays **UNVERIFIED** (third-party agreement noted, not adopted).

### Names with nothing in the window
- **SPY — nothing in window; December distribution not yet declared.** [FACT] Last distribution $1.889, ex Sep 18, 2026. Next quarterly distribution expected ~Dec 18 (third Friday) — INFERENCE from cadence, not yet declared: no SPY row on the Nasdaq calendar Dec 18 (8 rows that day, none SPY), and no SPY row on any scanned date. Trailing yield 0.78% ($5.662/yr on $728.32). [FACT, Yahoo v7 quote] Note: Yahoo's `dividendYield` field for SPY reads 1.0, inconsistent with its own trailing rate — trailing figure used; the 1.0 is treated as a Yahoo field quirk, not a yield. [INFERENCE]
- **QQQ — nothing in window; December distribution not yet declared.** [FACT] Last distribution $0.7514, ex Sep 21, 2026, paid Oct 8. Next expected ~Dec 21–22 — INFERENCE, not yet declared. Trailing yield 0.27% ($1.77/yr on $650.99). [FACT]
- **AAPL — nothing in window; went ex two weeks ago.** [FACT] $0.27/qtr, ex-date Thu Nov 12, 2026, paid Nov 16, 2026. Next expected ~Feb 2027 (INFERENCE from quarterly cadence). Forward yield 0.30% ($1.08/yr on $358.54).
- **TSLA — no dividend.** [FACT] (Yahoo quote: dividendYield 0.0.)

### Price context for the yield math — unchanged from yesterday (Saturday, no trading)
[FACT, Yahoo v7 quote, Fri Nov 27 half-day close] SPY 728.32, QQQ 650.99, AAPL 358.54, MSFT 492.85, NVDA 150.49, TSLA 400.00.

| Symbol | Close (Fri Nov 27) | Forward yield (today) | Forward yield (Nov 27) |
|---|---|---|---|
| MSFT | $492.85 | 0.80% ($3.92/yr) | 0.80% |
| NVDA | $150.49 | 0.66% ($1.00/yr) | 0.66% |
| AAPL | $358.54 | 0.30% ($1.08/yr) | 0.30% |
| SPY | $728.32 | 0.78% trailing | 0.78% trailing |
| QQQ | $650.99 | 0.27% trailing | 0.27% trailing |
| TSLA | $400.00 | 0.00% | 0.00% |

### Value-lens read [INFERENCE]
Yields remain thin (MSFT 0.80%, NVDA 0.66%, AAPL 0.30%) — **none is an income opportunity at current prices**; the dividend signal here is balance-sheet strength, not margin of safety. The only dated dividend event in the next four weeks is NVDA's Dec 2 ex-date — a routine $0.25 payment, not a catalyst. The MSFT Dec 10 payment at the new $0.98 rate is the only other dated cash event in the window, and it is already priced into the forward yield.

**Verdict:** One routine ex-date in the window (NVDA, Dec 2, unchanged $0.25). No increases, cuts, or specials announced. SPY's December distribution is the item to watch — expected ~Dec 18, not yet declared; QQQ's ~Dec 21–22 likewise undeclared. **What would change this verdict:** an SPY/QQQ December distribution declaration, or any issuer announcement of a raise/cut/special.

Sources: Nasdaq dividends calendar API (`api.nasdaq.com/api/calendar/dividends?date=YYYY-MM-DD`, all 28 dates Nov 28–Dec 25, live pull Sat Nov 28 ~13:30 PT); Yahoo v7 quote (cookie+crumb — prices are Fri Nov 27 close); MarketBeat dividend tables; financecharts NVDA/AAPL dividend histories; Microsoft newsroom Sep 15, 2026; NVDA Q3 FY2027 release Nov 17, 2026; desk standard `~/workspace/hedge-desk-research/dividend-count-standard.md`.

---

## 3. Overnight Premium desk (IV)

**As-of:** Sat 2026-11-28 ~13:27 PT. Markets closed (Saturday). All IVs below are **live Yahoo pulls made this session** (cookie+crumb handshake, v7 options) — Friday Nov 27 close marks (half-day session), not live Saturday quotes. [FACT]

### IV-inputs file status
`~/workspace/hedge-desk-research/nightly/2026-11-27-iv-inputs.json`, as_of 2026-11-27T14:54:29-07:00 — ~22.5h old at run start, **within the 26h guard: usable as the realized-vol basis**. Its atm_iv is NULL 6/6 (Nov 27 pull failed closed on the dead Nov 27 expiry) — **those nulls are NOT today's levels and are not presented as such**. The live pull below supersedes them. The nearest expiry Yahoo now lists is Mon Nov 30 (live), so no pull-switch/rollover decision arose — the default chain *is* the Nov 30 chain.

### Term-structure snapshot — ATM IV, mean of call/put (FACT, Yahoo v7 options, pulled 2026-11-28 13:27 PT)

| Symbol | Spot (Fri close) | 2-DTE Nov 30 | 6-DTE Dec 4 | 20-DTE Dec 18 | 20d realized* | IV-rank |
|---|---|---|---|---|---|---|
| SPY | 728.32 | **16.5%** | 21.9% | 21.1% | 32.8% | UNVERIFIED |
| QQQ | 650.99 | **25.3%** | 32.8% | 30.9% | 49.1% | UNVERIFIED |
| AAPL | 358.54 | **18.2%** | 23.4% | 23.5% | 28.5% | UNVERIFIED |
| MSFT | 492.85 | **27.1%** | 36.6% | 36.8% | 39.4% | UNVERIFIED |
| NVDA | 150.49 | **58.6%** | 84.6% | 70.1% | 130.7% | UNVERIFIED |
| TSLA | 400.00 | **39.9%** | 52.9% | 52.3% | 77.4% | UNVERIFIED |

\* Realized 20d recomputed live this session from Yahoo v8 chart, fully-closed bars only, window **Oct 30–Nov 27** (20 bars, 19 log returns, stdev × √252). Matches the Nov 27 file's realized vols to within 0.4–2.5pts (file window ended Nov 25; this adds the Nov 27 close). [FACT]

**Term-structure shape [INFERENCE]:** front-end dip on all six — 2-DTE IV sits 3–12pts *below* the 6-DTE tenor, and 6→20-DTE is flat except NVDA. The market is pricing a quiet Monday, with event premium lifting the Dec 4 tenor: Dec 1 Huang testimony, Dec 2 JOLTS, Dec 3 claims, Dec 4 payrolls + Michigan prelim all sit inside the Dec 4 window and outside the Nov 30 window. NVDA's Dec 4 hump (84.6% vs 58.6% front / 70.1% Dec 18) is the sharpest instance — event premium, not richness. Cross-check [FACT]: VIX closed Fri at 23.81 (down from 28.29 Wed Nov 25); VXN 33.34 (down from 38.53) — consistent with SPY 20-DTE IV 21.1% / QQQ 30.9%.

### IV vs realized — verdicts (all window-sensitive; none clean)

| Symbol | Max single-day share | Window-contingent? | Verdict |
|---|---|---|---|
| SPY | 27.3% (Nov 23, +4.6%) | No (single-day rule) | **WINDOW-SENSITIVE — no clean verdict.** IV (21.1%) far below RV (32.8%), but Nov 5 + Nov 23 jointly drive **53.5%** of 20d variance. The "cheap IV" read is a jump artifact until those days age out. |
| QQQ | 26.3% (Nov 23, +6.8%) | No (single-day rule) | **WINDOW-SENSITIVE — no clean verdict.** Same pattern: top-2 days = **52.2%** of variance. |
| AAPL | 45.4% (Nov 4, +5.2%) | **Yes** | **WINDOW-CONTINGENT.** Any IV-vs-RV verdict (23.5% vs 28.5%) is contingent. |
| MSFT | 37.3% (Nov 4, +6.5%) | **Yes** | **WINDOW-CONTINGENT.** (36.8% vs 39.4%.) |
| NVDA | 59.0% (Nov 23, +27.4%) | **Yes** | **WINDOW-CONTINGENT.** RV 130.7% is dominated by the single +27.4% reinstatement day (top-2 days = 77.0% of variance). IV 70.1% vs RV 130.7% proves nothing. |
| TSLA | 30.4% (Nov 5, −11.4%) | **Yes** | **WINDOW-CONTINGENT.** (52.3% vs 77.4%.) |

**Clean-read calendar [FACT, per Nov 27 correction]:** Nov 5 stays in the 20d window through the Dec 2 pull, drops out Dec 3. AAPL/MSFT clean on the Dec 2 pull / Dec 3 run; SPY/QQQ/TSLA clean Dec 3 pull / Dec 4 run; NVDA stays contingent on Nov 23 until ~Dec 22.

### Earnings inside the window
**None. [FACT]** — Nasdaq earnings-calendar sweep, next 14 days (pulled this session), returned no watchlist names; the Nov 27 file's 45-day sweep also returned null for all six. No binary-event premium-avoid flag this run. (Earnings desk owns confirmation.)

### Data-quality flags (FACT, from the raw chains)
- **NVDA Nov 30 ATM call crossed:** bid $3.45 > ask $3.35 on the Friday-close marks. Put side normal ($2.92/$3.05). The 58.6% mean is still usable but the call leg is not a clean tradeable quote — treat NVDA front IV as approximate.
- **QQQ Nov 30 skew:** call IV 23.0% vs put IV 27.5% — puts 4.6pts rich at the front; downside protection bid into Monday. Dec 18 spread narrows to ~0.5pt.
- **AAPL calls rich:** call IV above put IV at all three tenors (Nov 30: 19.3% vs 17.1%; Dec 18: 24.9% vs 22.2%) — upside-chase shape, the reverse of normal equity skew. [INFERENCE:] call-side demand, not a mispricing claim.
- All other ATM markets tight (e.g. SPY Nov 30 call $4.40/$4.46, put $4.19/$4.25) — tradeable marks.

### IV rank
**UNVERIFIED for all six** — no free IV-history source available to this desk; never guessed. VIX/VXN closes above are level context only, not a rank.

### Premium-selling read (value lens) [INFERENCE]
No verifiable edge today. IV sits *below* trailing 20d realized at the 20-DTE tenor on every name — but that comparison is jump-contaminated on all six (single-day or two-day concentration 49–77% of variance), so it is not evidence of cheap premium to sell, nor of rich premium to buy. NVDA Dec 4 is event premium into the Dec 1 testimony — avoid selling premium into it. Nothing here is a buy signal; the desk's actionable item is to wait for the Dec 3/Dec 4 clean realized window.

**What would change it:** Dec 2 pull (Nov 5 drops out Dec 3) and the Dec 4 run's clean IV-vs-realized read for SPY/QQQ/TSLA; AAPL/MSFT clean Dec 3. Monday's live quotes: if the Nov 30 2-DTE IVs reprice materially above today's Friday-close marks, the quiet-Monday read is wrong. An IV-history source would convert IV-rank from UNVERIFIED to a scored call.

Sources: Yahoo Finance v7 options (query1.finance.yahoo.com, cookie+crumb, pulled Sat 2026-11-28 13:27 PT) and v8 chart (realized vol, ^VIX/^VXN closes); Nasdaq earnings calendar API (api.nasdaq.com, 14-day sweep, same session); `~/workspace/hedge-desk-research/nightly/2026-11-27-iv-inputs.json` (as_of 2026-11-27T14:54:29-07:00). Technique: `~/workspace/custom-skills/local-cfa-financial-analysis/references/derivatives_options.md` (vol term structure, IV sanity checks, parity as ground truth — no parity violation observed on the ATM straddles pulled).

---

## 4. Open Quant/AI Model Lab

**Coverage [FACT, as of 13:28 PT]:** arXiv q-fin listing and `/list/q-fin/new` still show **Thu 26 Nov 2026** as the latest announcement — **no Fri 27 Nov announcement posted**; arXiv API `submittedDate` range Nov 26–28 returns **0 q-fin submissions**, and the newest q-fin submission overall is still 2611.34771 (2026-11-25T17:36:04Z). Thanksgiving lull continues into the weekend. All 14 Thu-26-Nov listing items were already ledgered (verified by ID grep). GitHub leg **skipped** per the run brief's ban — no new-repo discovery, no repo re-checks, no license verification. SSRN/search leg run (3 searches). All scores below are **module runs** of `hedge_desk.research_intelligence.assess_source` (never hand-scored); all abstract-only claims are labeled UNVERIFIED.

### New candidates (9 rows appended, ledger now at #424)

| # | Candidate | Score | Disposition | Reason / re-check |
|---|---|---|---|---|
| 416 | Pollok — "Predicting Realized Variance Out of Sample: Can Anything Beat The Benchmark?" — arXiv:2506.07928v2, updated 25 Nov 2026 | 48 | WATCH | RV-vs-market-view gap predicts individual equity options; marginal forecast-error gains → economically significant portfolio gains (UNVERIFIED). Feeds IV-vs-RV read + horse race (#399). Re-check: code release? full-paper read, purged OOS? |
| 417 | Safari/Schmidhuber — "Volatility Forecasts with Market Trends" — arXiv:2606.20145v2, updated 25 Nov 2026 | 51 | WATCH | Trend-strength quadratics improve EWMA/GARCH/range/SV vol models; 3 decades of futures (UNVERIFIED). Cheap, directly implementable factor. Re-check: desk test — add to SPY/QQQ HAR, purged OOS QLIKE |
| 418 | Parrella/Wu — "Prediction Inference for Hybrid Models on Realized Volatility Forecasting" — arXiv:2611.13212v1, 9 Nov 2026 | 48 | WATCH | GARCH-LSTM + ARMA mean + forward-bootstrap/conformal prediction intervals for RV, 4 US indices 2020–2025 (UNVERIFIED). Re-check: code release? interval coverage on desk SPY/QQQ RV |
| 419 | Alexiou/Goyal/Kostakis/Rompolis — "Pricing Event Risk: Evidence from Concave IV Curves" — SSRN 3840081, posted May 2021, rev Feb 2024 | **59 — run's top** | WATCH | Concave pre-earnings IV curves → higher absolute EAD returns + higher post-announcement RV; straddle/strangle returns negative and lower with concave curves (UNVERIFIED). **Directly actionable: concavity is checkable on the live Yahoo chain before watchlist earnings.** Re-check: full-paper read; desk replication — concave-IV flag ahead of next earnings |
| 420 | Lipkin/Tatevossian/K M — "Earnings Moves and Pre-Earnings IV" — SSRN 4701633, Feb 2024 | 34 | ARCHIVE | Naive-model note; corroborates known prior (implied ≈ realized on average, fat tails), no new method. |
| 421 | Konstantinidis — "An Honest Assessment of RV Forecasting with FFNNs" — SSRN 5441355, Jul 2025 (thesis) | 43 | ARCHIVE | HAR-RV unambiguously beats FFNNs on 8 indices, crisis-robust (UNVERIFIED). Useful null for #399, but unreviewed thesis, no code. |
| 422 | Plakandaras/Bonato/Gupta/Cepni — "ML and the Forecastability of RV: The Role of Realized Moments" — Bull. Econ. Research, first published 25 Nov 2026 | 53 | WATCH | Monthly RV, 49 industries + 50 states; Panel-SVR only model left in confidence set at 12–24mo; oil moments add nothing (UNVERIFIED). Code promised on acceptance, not yet deposited. Re-check: code deposit? |
| 423 | IIT Roorkee team — "Physical-Measure Merton Jump-Diffusion Calibration Surrogates and Direct RV Forecasting" — Research Square rs-11729845/v1, 17 Nov 2026 | 43 | ARCHIVE | Leakage-free SPY 2019–2023 audit, 211 windows + purge: MJD fits fail ~80% of windows; jumps selected only around COVID; direct hybrid LSTM best 21-session RV RMSE, but model-selection fragility acknowledged (UNVERIFIED). Authors **not shown in the fetched record (UNVERIFIED)**; preprint, no code. Keep the purge + selection-fragility lesson. |
| 424 | Díaz/Hansen/Cabrera — "Machine-learning stock market volatility" — IRFA 94, 103286, Jul 2024 | 53 | WATCH | ML beats HAR at 1-month only, not 6/12mo; no substantial economic gains (UNVERIFIED). Peer-reviewed null framing the horse race (#399). Re-check: 1-month ML-vs-HAR check in the desk horse race |

**No TEST/INTEGRATE movement (run max 59).** Run's most decision-relevant item: **#419 (59)** — the concave-IV earnings signal is the only new candidate directly checkable on the live chain before the next watchlist earnings.

### Movement / re-checks
- Replacements (11 in Thu-26-Nov listing): only 4 touch the ledger — **#209 still v3, #330 still v2, #343 still v3** (all confirmed via arXiv API `id_list`); 2611.20589 WITHDRAWN (already recorded 2026-11-27). The other 7 replacements surfaced the 2 first-time entries #416/#417 above.
- Spot re-checks via API `id_list`: #4 (v1), #9 (v2), #13 (v1), #14 (v3), #15 (v1), #20 (v2), #21 (v3, ICAIF '26), #25 (v4, 2026-11-10), #30 (v3), #31 (v3), #255 (v2, 2026-11-20), #257 (v2, 2026-11-12), #312 (v1), #331 (v1), #332 (v1) — **no version movement**; all stay WATCH/ARCHIVE as recorded. (Code links named in the #25/#331/#332 API records were noted but NOT verified — GitHub leg skipped.)

### Triage exclusions (no ledger rows)
Kakinaka/Umeno 2608.04987v2 (portfolio allocation); Ledingham 2512.05659v2 (AI/division of labor, public sector); Staykov 2605.24514v2 (incremental SVD); Lee et al 2609.35744v3 (FinAutoRubric, research-agent evaluation); Veetil/Vemmarath 2607.09951v3 (maritime trade disruptions); Alqahtani FX ML vs ARIMA (FX-only); Van Buskirk 1740513 (2011 — prior covered by #413); Diavatopoulos 1309613 (2008 — same prior family as #413); McMillan SSRN 6021797 (D/P return predictability, 48 markets — no watchlist/ex-date transfer); SSRN 5101091 (European ex-day, non-US); JBF vol-spread paper (already excluded 2026-11-27); Tinbergen earnings-announcement risks (DP identity/date still not verified at source); Peng/Abdelfattah sector-vol paper (primary source not verified — secondary summary only, no venue/ID/date; follow up, no row).

Ledger: `~/workspace/hedge-desk-research/quant-lab-ledger.md` — rows #416–#424 + 2026-11-28 run note, verified on disk (file now 528 lines, was 518).

---

## 5. Weather / War / Logistics Futures Event desk

**Sat 2026-11-28, ~13:30 PT — as-of: Fri 2026-11-27 closes (half-day NYSE session; Thu Nov 26 markets closed for Thanksgiving). Futures do not trade Saturday.**

### Headline: Gulf escalation widened, then faded into the close — OPEC+ decides tomorrow

**FACT — Brent Jan (front-month, ICE) settled Fri Nov 27 at $95.44/bbl, −$1.13 (−1.2%) on the day, after trading as high as $98.06 intraday.** Sources: Reuters via The Profit Owner / Naira Energies / Daily Voice of Asia, Nov 28; CNBC via FinanceFeeds. **FACT — That is +3.1% on the week** vs the Fri Nov 20 settle of $92.57, the first weekly gain in November. **FACT — Thu Nov 26 Brent settled $96.57, +$1.96, its highest close since Nov 6.**

**FACT — WTI Jan settled Fri Nov 27 at $83.08/bbl, −$0.60 (−0.72%).** No Thu settle (Thanksgiving). Sources: OilPrice / Mercatus Data / WSJ via Pakistan TV, Nov 28. **FACT — Brent–WTI spread at the Fri settles is $12.36/bbl** ($95.44 − $83.08; GoldSquawk confirms +$12.36).

**INFERENCE — The market is pricing a Gulf / seaborne-crude risk premium, not a US-supply shock:** the spread is roughly double the $3–$6 range TradingNews cites as normal, while WTI is ~19% below late-October highs near $104 (WSJ). The premium sits in Brent/Dated Brent (TradingNews: Dated Brent near $100), not in Cushing barrels.

**CAUTION — screen-price trap, FACT:** many screens already quote **February Brent near $92**, not January. January expires **Mon Nov 30**. A ~$91 quote on Saturday is the February contract, not a $4.50 fall in January. Do not read it as a weekend move.

### What actually happened in the Gulf, Nov 25–28

| Date | Event | Label / source |
|---|---|---|
| Wed Nov 25 | Houthis claim strike on Ras Tanura (550,000 b/d refinery + main crude export terminal, Eastern Province). Saudi coalition says 4 drones intercepted/destroyed; satellite imagery Wed showed a large black-smoke plume; a shipping source told CNN loadings were suspended, resumption unclear. Damage to the refinery itself **not officially confirmed**. | FACT (claim + intercept + imagery): CNN, Nov 26 — https://www.cnn.com/2026/11/26/middleeast/houthi-saudi-oil-refinery-strike-satellite-imagery-intl?cid=external-feeds_iluminar_meta |
| Thu Nov 26 | Hostile projectile struck Aramco's **Jazan refinery (400,000 b/d, Red Sea coast)**: 1 Nepalese worker killed, several injured, fire brought under control, **some operations temporarily halted**. Coalition blamed the Houthis; said it destroyed a ballistic-missile launch platform in Hodeidah. Houthis also claimed Jeddah/Jazan ports. | FACT: Saudi Energy Ministry via SPA/Reuters, carried by CNN and Strategic Energy Map, Nov 26–27 |
| Thu Nov 26 | **Kuwait:** drone struck an air-defence surveillance station; **2 Italian Rheinmetall technicians killed**, 2 others injured (incl. a Pakistani national and a Kuwaiti army captain). Kuwait attributes it to Iran; Iran denies involvement and offers a joint probe. | FACT (deaths + attribution + denial): Kuwait Defence Ministry / Al Jazeera / ABC via DDS Marine; Daily Jagran, Nov 27 |
| Thu Nov 26 | US aircraft disabled Palau-flagged bulk carrier **M/V Pacific Archer** in the Gulf of Oman after it left Bandar Abbas, firing precision munitions at its stern; propulsion disabled, **crew unharmed**. Announced Fri Nov 27 by CENTCOM. | FACT: CENTCOM via WSJ / AP, Nov 27–28 — https://www.wsj.com/world/middle-east/u-s-strikes-vessel-attempting-blockade-run-near-iran-338439e4 |
| Thu–Fri Nov 26–27 | IRGC claims tankers struck naval mines in/near Hormuz (claims Nov 23 and Nov 26, incl. an LNG carrier + 2 tankers). | **UNVERIFIED:** JMIC says unconfirmed; no independent confirmation in any source checked. Do not price as a confirmed supply loss. |
| Fri Nov 27 | Coalition says it hit **50 targets in Yemen** in retaliation. | FACT: GlobalSecurity daily summary, Day 273 |
| Sat Nov 28 | Coalition **intercepted a Houthi cruise missile aimed at Riyadh** (and a ballistic missile toward the southern region). Kuwait **summoned Iran's ambassador** over the Nov 26 Kuwait strike. Mecca-pact allies condemned Houthi attacks but announced no measures. | FACT: Africanews via GlobeNow, Nov 28; SPA, Nov 28 — https://www.spa.gov.sa/en/N2738011 ; GlobalSecurity Day 274 summary |
| Sat Nov 28, to 13:30 PT | **No new refinery/port hit reported** since Jazan (Nov 26). No new Hormuz tanker strike confirmed. | FACT (absence as of this check — searches run 13:26 PT) |

**INFERENCE — Escalation is broadening geographically (Saudi east + Red Sea + Kuwait) and the casualty count (3 dead in one day) raises the retaliation tempo, but the market's Fri fade ($98.06 → $95.44) says traders priced a quick Jazan restart and no confirmed export-terminal outage.** The Pacific Archer disabling is the 15th disclosed vessel disabled since the blockade began in spring, 6th since it resumed this summer (AP via TMJ4, Nov 28) — enforcement is steady, not a new phase.

### Strait of Hormuz — flows still roughly half of pre-war; definitions matter

**FACT — Kpler "Total Hormuz Clearance" averaged 9.25 mb/d in the 7 days to Nov 24, ~54% of the 17.14 mb/d pre-war baseline** (Kpler via The National, Nov 27; House of Saud). Split in Kpler's Nov 26 briefing: **crude 58% of pre-war, products only 40%** — the product shortfall is the tighter leg. **FACT — CNN Fri Nov 27, citing preliminary Kpler data: flows at 55% of pre-war in the week to Nov 25.**

**CONFLICTING SERIES — FLAG, do not average:** WSJ (Nov 28) cites preliminary Kpler at **31% of pre-war**. That is consistent with Kpler's *strait-transits-only, ex-Iranian* series (5,612 kbd = 33% in the week to Nov 8, Kpler briefing Nov 10), which **excludes** Gulf of Oman ship-to-ship transfers that the 54–55% "total clearance" series includes. **UNVERIFIED which definition any single headline uses unless it says so.** The directional read is the same either way — flows are far below pre-war and the STS bypass is near capacity (House of Saud, Nov 27) — but the level is definition-dependent.

**FACT — Physical context:** IEA Nov 13 Oil Market Report: global supply 105.4 mb/d in Oct (+2.3 mb/d m/m); Gulf oil exports ex-Oman 18.4 mb/d, 26% below pre-war; crude 15 mb/d (82% of pre-war) vs refined products/LPG ~half of pre-war. IEA calls diesel the "overriding concern" (CommandEleven, Nov 19). **INFERENCE — Two markets persist: crude has found workarounds (dark crossings, escorted convoys, Yanbu/Fujairah bypass); diesel/LNG/products have not.** That is the durable margin-of-safety read for energy-adjacent watchlist exposure (freight, insurance, refining cracks), not a crude-direction call.

**SPECULATION — Trump claim (via Jerusalem Post, Nov 28) that more oil now moves through Hormuz than before the war is UNVERIFIED and contradicted by Kpler/IEA/Al Jazeera flow data above; do not use it.**

### Futures curve — steep backwardation into the roll

| Contract | Level | Label / source |
|---|---|---|
| Brent Jan 27 (front, expires Mon Nov 30) | **$95.44 settle Fri**; intraday high $98.06 | FACT: Reuters/CNBC |
| Brent Feb 27 | **~$92** (TradingNews Fri); $91.37 at 13:08 GMT Thu Nov 26 vs Jan $95.58 | FACT (Thu print); Fri level reported, not a verified settle |
| Brent prompt spread (Jan − Feb) | **$3.97 Wed Nov 25** (CME settlements via FXEmpire); ~$4.20 Thu | FACT: FXEmpire via Fremora Mastery |
| WTI Jan 27 | **$83.08 settle Fri**; Jan WTI expires Dec 21 | FACT |
| Nat gas Henry Hub Jan 27 (new front month) | **$3.491/MMBtu Fri, −$0.167 (−4.57%)** on mild-weather forecasts + rising Norwegian exports (TTF also −5%); the +6.79% print on some tables is a Dec→Jan **contract-roll artefact**, not a rally | FACT: OilPrice / Boxwood, Nov 28. RBOB $2.4439 (+0.07%); heating oil $3.71/gal |
| Gas storage | **3,858 Bcf, −24 Bcf w/w, +2% vs 5-yr avg** (latest EIA print, w/e Nov 25 area) | FACT: GoldSquawk, as of Nov 27 |

**INFERENCE — The curve says: pay up for prompt barrels, expect lower prices later.** Jan–Feb Brent backwardation of ~$3.50–$4.00 is steep; the curve slopes down toward the IEA/Goldman 2027 surplus (Goldman ~2 mb/d surplus in 2027; Kpler ~3 mb/d glut — analyst estimates, not facts). WTI backwardation is smaller, matching its smaller war premium. **Practical consequence for Monday: headline "Brent" will print ~$92 (February) with no market move — re-anchor all levels to February after the roll.**

### EIA / USDA — calendar verified; one fresh release since Nov 27

| Release | Status |
|---|---|
| **EIA Weekly Petroleum Status Report — last released Wed Nov 25, 10:30 ET (w/e Nov 20): commercial crude +1.109M bbl to 418.906M bbl; gasoline +1.7M; distillate +0.7M** | FACT: EIA via CommoditiesChart / TraderInput |
| **Next EIA petroleum: Wed Dec 2, 10:30 ET (w/e Nov 27).** API preview Tue Dec 1, 16:30 ET. Next EIA nat-gas storage: Thu Dec 3, 10:30 ET. | FACT: EIA schedule via Merini / Algovex, Nov 28. Prior-context "Thanksgiving-week skip" is **corrected**: EIA released normally Nov 25; Dec 2 is the normal next weekly slot. |
| **USDA Weekly Export Sales — released Fri Nov 27 (delayed 1 day by holiday), w/e Nov 19: wheat 564,700 MT (+64% w/w, 4-wk high); corn 1,927,900 MT (+21% w/w); soybeans 755,800 MT (−50% w/w, −55% vs 4-wk avg; "unknown destinations" cancelled ~225,000 MT); soybean meal 543,500–546,600 MT (strong, top of estimates); upland cotton 330,300 bales (+72% vs 4-wk avg)** | FACT: USDA FAS via IndexBox / Dumas Co-op, Nov 28 |
| **USDA flash sales:** Fri Nov 27 — 132,000 MT (4.9M bu) soybeans to Netherlands; Wed Nov 25 — 4.9M bu soybeans to China | FACT: USDA via Farm Progress, Nov 27 |
| **Next WASDE: Thu Dec 10, 12:00 ET** (confirmed — prior "Dec 9–10" narrowed to Dec 10) | FACT: USDA official schedule — https://www.usda.gov/oce/commodity/wasde |
| Ahead: Mon Nov 30 first-notice day Dec corn/wheat + weekly export inspections; Tue Dec 1 USDA soybean crush / fats & oils; Thu Dec 3 weekly export sales | FACT: Substack grain calendar, Nov 28 (dates, not values) |

**INFERENCE — Grain read is mixed-to-firm, not a catalyst for the watchlist:** corn/wheat export demand is strong (corn near top of trade expectations), soybeans weak on the weekly print but supported by back-to-back China/Netherlands flash sales and a Friday rally (Jan soybeans $12.66¼, +22¼¢ Fri; +45½¢ on the week). Brazil planting ~86% done; CONAB/ABIove put Brazil's crop ~181.6–182.3 MMT vs USDA 186 MMT — a modest downside supply risk to the Dec 10 WASDE, **SPECULATION** until USDA prints.

**FACT — No federal shutdown; no data blackout.** CR passed Sep 1, signed Sep 2, funding through Dec 11. EIA/USDA released on schedule this week.

### Section 301 tariffs — proposed, not in effect; dates now firm

**FACT — Wed Nov 25, USTR announced determinations in 14 of 16 Section 301 "structural excess capacity" investigations** (China, EU, Singapore, Switzerland, Indonesia, Malaysia, Cambodia, Thailand, Korea, Vietnam, Taiwan, Bangladesh, Japan, India) and proposed additional ad valorem tariffs on nearly all imports from them. **Proposed ceilings: Vietnam up to 35% (20% with a reciprocal trade deal); India up to 25% (17% with a deal); China up to 20% (up to 10% Annex A goods, Annex B exempt; alternative up to 40% if engagement judged inadequate); EU/Japan/Korea/Switzerland/Taiwan up to 15%; others 15–20%.** Sources: USTR Nov 25 via Lexology, Nov 26 — https://www.lexology.com/library/detail.aspx?g=c7f2941e-21be-4864-84f2-51e960f28910 ; Attorney Wu, Nov 26.

**FACT — Nothing is in effect; no effective date set. Written comments + requests to appear due Jan 5, 2027; public hearings begin Jan 25, 2027.** USTR Greer: does not expect tariffs "earlier than a couple months from now" (Boston Report, Nov 25). Investigations opened Mar 11, 2026; 1,070+ comments, ~140 witnesses May 5–8.

**INFERENCE — Watchlist relevance is a Jan-2027 tail risk, not a priced cost:** NVDA/AAPL/MSFT supply chains run through Taiwan/Korea/China/Vietnam (semis, electronics assembly); TSLA autos through China/Japan/Korea inputs. A 15–35% ceiling, if finalised, would be a margin / sourcing shock; the Jan 5 comment deadline and Jan 25 hearings are the next decision points. Until then it is a headline-risk overhang with no cash-flow impact — **do not model it as a current cost.**

### Watchlist read-through (value lens)
- **No direct watchlist catalyst today.** No SPY/QQQ/AAPL/MSFT/NVDA/TSLA-specific futures event; the desk's material items are energy risk premium (Brent-specific), the OPEC+ decision, and the Section 301 timetable.
- **Margin-of-safety note:** the crude curve prices a 2027 surplus while prompt barrels price war risk — the two can both be right on different horizons. A long-energy or energy-cost assumption built on either leg alone is mispriced; the roll on Monday mechanically lowers headline Brent ~$3.50 with zero information content.
- **What is NOT priced [INFERENCE]:** a confirmed Ras Tanura export-terminal outage (loadings suspension is shipping-source-only, resumption unknown); a Kuwait/Iran escalation spiral after the ambassador summons; an OPEC+ surprise on 2027 quotas (rollover is the consensus).

### What would change it
- **Mon Nov 30 / Sun Nov 29 (evening, futures reopen):** OPEC+ statement — a Q1-2027 rollover is the Reuters-sourced consensus (3 sources: agreement in principle to hold; 2 sources: likely hold, no decision reached yet — **not an official decision until the statement**); any hike/cut in 2027 quotas, or a capacity-baseline fight spilling into public disagreement, reprices Brent immediately. Also the Jan→Feb roll: re-anchor to February (~$92).
- **Any confirmed new strike** on Ras Tanura/Yanbu/Fujairah export infrastructure, a confirmed Hormuz tanker sinking/mining (JMIC-confirmed, not IRGC-claimed), or a Kuwait–Iran military step — each would re-widen Brent–WTI and steepen backwardation.
- **Wed Dec 2, 10:30 ET EIA petroleum** (w/e Nov 27) — a large crude draw vs the +1.109M build would undercut the surplus leg; a build confirms it.
- **Thu Dec 10, 12:00 ET WASDE** — Brazil soybean/corn revisions vs USDA 186 MMT.
- **Jan 5 / Jan 25, 2027** — Section 301 comments close / hearings begin; any narrowing (deals with Vietnam/India/Singapore) or hardening (40% China alternative) moves the tariff tail risk.

Sources: CNN Ras Tanura/Jazan (https://www.cnn.com/2026/11/26/middleeast/houthi-saudi-oil-refinery-strike-satellite-imagery-intl?cid=external-feeds_iluminar_meta); Brent Fri settle / OPEC+ hold (https://theprofitowner.com/2026/11/28/brent-crude-price-95-44-opec-sets-2027-quotas-sunday/ ; https://nairaenergies.com/news/brent-95-44-first-weekly-gain-november-opec-plus-sunday/ ; https://www.dailyvoa.com/business/oil-books-first-weekly-gain-of-november-ahead-of-opec-talks); OPEC+ Reuters sourcing (https://www.tradingview.com/news/reuters.com,2026:newsml_S8N4340CT:0-opec-set-to-keep-oil-production-targets-steady-in-first-quarter-sources-say/ ; https://www.kitco.com/news/off-the-wire/2026-11-26/opec-likely-roll-over-oil-output-targets-q1-capacity-disputes-persist); curve / roll / Feb Brent (https://www.tradingnews.com/news/oil-brent-fades-to-95-20-wti-holds-83-74-closes-above-98-06-and-85-78-open-100-and-88-50-usd-targets ; https://financefeeds.com/brent-crude-oil-price-95-58-thursday-three-day-rally-before-opec-plus-sunday-bull-100-bear-91/); WTI / nat gas Fri closes (https://mercatusdata.com/energy/ ; https://oilprice.com/commodity-price-charts?1&name=Natural%20Gas&page=chart&sym=NGK14 ; https://www.goldsquawk.com/oil/data); Hormuz flows (https://houseofsaud.com/hormuz-throughput-sts-capacity-nov2026/ ; https://www.cnn.com/2026/11/27/business/oil-prices-rising-intl?cid=external-feeds_iluminar_meta ; https://www.wsj.com/business/energy-oil/oil-prices-rise-ahead-of-opec-meeting-as-middle-east-supply-risks-persist-63fbb550); Pacific Archer (https://www.wsj.com/world/middle-east/u-s-strikes-vessel-attempting-blockade-run-near-iran-338439e4); Kuwait condemnation (https://www.spa.gov.sa/en/N2738011); EIA schedule / last print (https://merini.com/en/calendar/eia-crude-oil-inventories/ ; https://commoditieschart.net/crude-oil/us-eia-commercial-crude-oil-inventory ; http://Traderinput.com/terminal/macro/releases/eiawpsr/2026-11-27/); WASDE (https://www.usda.gov/oce/commodity/wasde); Export sales (https://www.indexbox.io/blog/us-agricultural-export-sales-mixed-for-week-of-november-13-19-2026/ ; https://www.farmprogress.com/marketing/flash-sales); Section 301 (https://www.lexology.com/library/detail.aspx?g=c7f2941e-21be-4864-84f2-51e960f28910 ; https://attorneywu.com/section-301-excess-capacity-tariffs-vietnam-origin/ ; https://thebostonreport.com/2026/11/25/ustr-section-301-tariffs-14-countries-china-20-percent/).

**Desk status: COMPLETE. Nothing failed; no desk item missing. Two items flagged UNVERIFIED by design (IRGC mine claims; Hormuz 31% vs 54% definition gap) — both are labelled, not resolved by guessing.**

---

## 6. Box / Parity Observer

**Bottom line: nothing material and new since Fri Nov 27.** No new CBOE/SEC index-methodology filing, no new published parity-violation study, and no reported parity break in the Nov 27 (Thanksgiving-week) session. One new commentary item on the SPXO Dec 16 expiry is worth flagging; the rest is carry-forward watchlist.

### New since Nov 27
- **SPXO Dec 16 expiry flagged as first live stress test — commentary, not a primary source.** An independent Medium piece published ~Nov 27 argues the Dec 16, 2026 SPXO expiry (AM-settled weekly SPX, coinciding with monthly VIX settlement) creates an overnight hedge gap: SPXO trading halts at 5:00 p.m. ET the day before expiry and does not resume in the Global Trading Hours session, with settlement to the 9:30 a.m. SOQ — ~17.5 hours with no live SPXO hedge. [INFERENCE — author's framing; the underlying mechanics are FACT per Cboe: SPXO expires at the open, settles to the SPX opening settlement price, and on the last trading day before expiry trading ends 5:00 p.m. ET with no GTH resumption.] Source: https://medium.com/@lumerastyle06/choe-just-added-am-settled-spx-weeklies-the-december-16-expiration-could-change-the-overnight-abad67986645 ; Cboe's own SPXO page: https://www.cboe.com/insights/posts/cboe-introduces-am-settled-weekly-options-on-the-s-p-500-index/
  - Parity relevance: an AM-settled weekly expiring on a VIX settlement Wednesday concentrates pinning/settlement risk at the SOQ; any Dec 16 settlement anomaly would show first as a synthetic-forward vs. traded-forward wedge, not as a quoted put-call parity break. No position implied — watch only.

### Carry-forward watch items (not new)
- **SPXO launch (Nov 9, 2026) — FACT.** Cboe extended AM settlement from monthly third-Friday SPX to weekly expiries under symbol SPXO; first expiries Nov 18 and Dec 16, 2026; SPXO uses price-time allocation (SPX remains pro-rata), complex orders allowed across SPX/SPXO/SPXW. Source: https://www.cboe.com/insights/posts/cboe-introduces-am-settled-weekly-options-on-the-s-p-500-index/
- **SR-CBOE-2026-085 fee schedule — FACT, effective Nov 1, 2026; SEC notice Nov 13.** Applies the $0.14/contract SPXW electronic execution surcharge to SPXO; also amends QCC fees/credits. No change to index methodology or settlement. Source: https://cdn.cboe.com/resources/regulation/rule_filings/approved/2026/SR-CBOE-2026-085.pdf
- **S&P Dow Jones Indices style-methodology revision — FACT, effective Dec 21, 2026; pro-forma files due Dec 4.** Removes 12-month momentum from growth scoring; value scoring moves to an intangibles-adjusted book-to-price plus free-cash-flow-to-price and earnings-to-price. Affects S&P 500 style classification, not parity math — watch Dec 4 pro-forma for any watchlist reclassification. Source: https://wisevoter.com/world/us/2026/10/24/sp-indices-revise-style-methodology (secondary summary; primary S&P DJI announcement not re-verified this session — UNVERIFIED at primary-source level)
- **SPX box-spread financing measurement (Nov 12, 2026) — single-source blog measurement, not peer-reviewed.** Pulling the full Cboe delayed SPX chain (31,016 contracts) and regressing put-call parity synthetics per expiry, the author measured implied box rates of 3.86% at the short end to 5.16% at 435 days vs ~5.39% first-tier Interactive Brokers margin. Key methodological warning, consistent with the desk's standing rule: naive four-leg box math on delayed quotes produced impossible rates (−95.66% to +186% APR) from stale-quote noise; the parity regression (synthetic = C − P linear in strike, slope −e^(−rT)) is what makes the measurement usable. Source: https://blog.solvinc.io/posts/box-spread-financing-spx-rate-scanner/
- **Shin (arXiv, May 26, 2026) carry-gap papers — published analysis, not new.** Finds quoted SPX/RUT put-call parity tightly compressed in price space, but a systematic wedge between the OIS-discounted synthetic-forward channel and traded futures — interpreted as a finite-arbitrage-capital implementation premium, not a terminal-payoff violation. No new version since May. Sources: https://arxiv.org/pdf/2605.12250v5.pdf and https://arxiv.org/pdf/2604.19605
- **0DTE structure (Cboe Q3 2026) — FACT.** Market-wide 0DTE averaged a record 24.2M contracts/day in Q3 (~36% of total options volume); index 0DTE was 56% of index options activity. Daily 0DTE now spans SPX/XSP/NDX/RUT/DJXW plus SPY/QQQ/IWM/IBIT/GLD and Mon/Wed/Fri single stocks including NVDA, TSLA, AAPL, MSFT (Tradytics update Nov 24). No new structural change since Nov 27. Sources: https://fintech.tinta.news/article/197 ; https://tradytics.com/learn/0dte-options-list

### What was checked and found empty
- No new CBOE SEC rule filing dated Nov 27–28 in search; the only Nov 27-dated exchange notice surfaced was BOX Notice 2026-114 (routine intraday quote-width relief, not parity-relevant). Source: https://boxexchange.com/notices/notice-2026-114-update-intraday-quote-width-relief-bid-ask-differentials-for-all-option-symbols-for-november-27-2026/
- No new published put-call-parity or box-spread violation study dated Nov 27–28; the Nov 24 Quantopia guide is educational content, not new research. No reported parity break on the Nov 27 SPXW expiry.

### Desk stance
No parity signal for the watchlist (SPY, QQQ, AAPL, MSFT, NVDA, TSLA). Deterministic parity stands: quoted SPX parity remains compressed per the Shin evidence and the Nov 12 box measurement; any apparent short-dated box "arbitrage" on delayed feeds should be treated as quote noise until confirmed by the parity regression, not as a tradeable violation. The Dec 16 SPXO/VIX-settlement expiry is the next date this desk watches.

**What would change it:** a new Cboe/SEC methodology or listing filing; a published parity-violation study or a measured SPX box-rate print materially off the funding curve on live (not delayed) quotes; or any settlement disruption at the Dec 16 SPXO expiry.

---

## 7. Bonds & Rates desk (Desk 7)

**Tally: 5 HIKE / 0 CUT / 5 NEUTRAL — unchanged from Fri Nov 27. Dec 9 25bp hike call HOLDS.**
**Saturday session — no new FRED daily prints beyond Fri Nov 27. Latest data as-of: yields/SOFR Nov 25, DFF/HY OAS Nov 26, breakevens Nov 27 (FRED). Markets closed Thu Nov 26 (Thanksgiving); Fri Nov 27 half-day.**

### Rates table (module pull this session)

Source: `rates_desk.rates_environment()`, mode REAL_FRED_RATES, run Sat Nov 28 ~13:30 PT; every yield below cross-checked against a direct FRED pull this session (values match exactly). **Caveats (Sentry W48, still open):** module `as_of` "2026-11-28" is wall-clock, not data as-of — true as-of is Nov 25/26 per series. Module `curve_slope` "0.030000" conflicts with its own spread field and with arithmetic — **not cited**; slope below is arithmetic DGS10 − DGS2. Module `fed_funds_change_over_window` "0.00" has no published baseline — reported as module-reported; the underlying FACT is DFF flat at 3.88% Nov 23–26.

| Series | Level | As-of | Change |
|---|---|---|---|
| Fed funds (DFF) / EFFR | 3.88% / 3.88% | Nov 26 / Nov 25 | Flat all week (3.88% Nov 23–26) — FACT (FRED) |
| 2Y (DGS2) | 4.61% | Nov 25 | −2bp vs Nov 24 (4.63%) — FACT |
| 10Y (DGS10) | 4.85% | Nov 25 | −6bp vs Nov 24 (4.91%) — FACT |
| **2s10s slope** | **+24bp** | Nov 25 | **Narrowed 4bp** vs +28bp Nov 24 — bull-flattening into the holiday — FACT (arithmetic, FRED) |
| SOFR | 3.95% | Nov 25 | vs EFFR 3.88% → **+7bp funding spread**, widened from +4bp Nov 23, +6bp Nov 24 — FACT |
| 13W bill (^IRX, Yahoo) | 4.15% | Nov 27 | Flat (4.17% Nov 24) — front-end anchor, labeled 13W not 2Y — FACT |

**Friday cross-check (Yahoo v8 chart, UA only):** ^TNX (10Y) closed Fri Nov 27 at **4.94%**, +9bp vs Wed Nov 25 (4.85%) — FACT. FRED DGS series has not printed Nov 27 yet, so no mixed-date slope is computed; if the 2Y held, Friday's move re-widens the slope — UNVERIFIED until a Nov 27 2Y print lands. ^FVX (5Y, never 2Y) 4.75% Nov 27 vs 4.66% Nov 25.

### Core-indicator table (10 indicators, trigger-scored)

| Indicator | Today's read (source + as-of) | Signal | Broker POV — discount rate / margin of safety |
|---|---|---|---|
| Core PCE (PCEPILFE, BEA via FRED) | **Oct: y/y +3.26%, m/m +0.29%** (131.312; Sep revised 130.929, was 130.902; Oct-25 base 127.165) — FACT, FRED pull this session | **HIKE** | Hotter, not softer: y/y up from Sep's +3.14% (revised). Anchor the discount rate to the higher regime; the target variable is moving away from 2%, not toward it. |
| Breakevens (T5YIE / T10YIE, FRED) | **2.16% / 2.15%** Nov 27 (vs 2.13%/2.12% Nov 25) — FACT | NEUTRAL | Anchored; no credibility crisis. Room for 25bp, not a forced 50bp. Tripwire stays 2.75%. |
| Michigan expectations (MICH, U-M) | **Nov final 3.7%** yr-ahead (manual U-M read, verified Nov 24; FRED MICH still lags at Oct 4.7% — FACT on the lag) | **HIKE** | Only 20bp above the 3.5% tripwire. A Dec 4 prelim below 3.5% flips this NEUTRAL — the single most flippable HIKE line. |
| Payrolls 3-mo avg (PAYEMS, BLS via FRED) | **+137k** (Aug +186k, Sep +60k, Oct +165k; levels 158,882 / 159,068 / 159,128 / 159,293) — FACT | NEUTRAL | Rule as written: below the +150k HIKE line. One +165k print is noise; the average is the signal. Next print Dec 4. |
| Initial claims 4-wk avg (ICSA, DOL via FRED) | **196k** (w/e Nov 21: 189k; Nov 14: 202k; Nov 7: 202k; Oct 31: 191k) — FACT | NEUTRAL | No deterioration; the fast labor signal is quiet. Watch line is 300k. Next print Dec 3. |
| Job openings (JTSJOL, BLS via FRED) | **7,523k, Sep 2026** (Jul 7,335k → Sep +188k over 3 mo) — FACT, no new print | **HIKE** | Demand has not rolled over; rules out the "labor is cracking" hold case. Oct JOLTS ~Dec 2. |
| Real GDP (GDPC1, BEA via FRED) | **Q3 +4.3% annualized** (24,665.201 vs Q2 24,408.011) — FACT, Nov 25 revision confirmed | **HIKE** | Above-trend growth removes the "restraint is biting" objection. Backdrop, not trigger. |
| Housing starts (HOUST, Census via FRED) | **Oct 1,309k, +9.9% m/m** (Sep 1,191k revised, Aug 1,280k, Jul 1,369k); **Jul→Oct −4.4%** — FACT | NEUTRAL | **Borderline hold of the Nov 18 flip:** the −4.4% 3-mo change sits just 60bp inside the −5% CUT tripwire, and Oct rebounded hard. A weak Nov print or a downward Oct revision flips this back to CUT — the hold argument's only live evidence. |
| HY OAS (BAMLH0A0HYM2, ICE BofA via FRED) | **3.77% Nov 26** (flat vs Nov 25; 3.72% Nov 24) — FACT | NEUTRAL | **The line to watch, unchanged:** still +57bp since Nov 12 (3.20%). No stress yet (tripwire 5.00%), but the drift is the only credit deterioration in the set. |
| FOMC vote & guidance | Oct 28: held 3.75–4.00%, **10–2, Cook + Hammack dissenting for +25bp**; "Inflation remains elevated" — FACT, no new guidance since Nov 27 | **HIKE** | Weight the vote above any single print: two dissents for an immediate hike is the Committee stating its lean. Nov 18 minutes already read (hawkish). |

### Market pricing vs the indicator read
- **Kalshi, DIRECT API pull this session** (`KXFEDDECISION-26DEC`, Sat Nov 28 ~13:30 PT): 25bp hike **$0.93** (bid/ask 0.93/0.94, prev 0.93); >25bp **$0.03**; hold **$0.04** (prev 0.05, −1¢); cuts $0.01 each. **Total hike $0.96** (vs $0.97 Nov 27) — essentially flat, 1¢ softer on the last. Sum of lasts $1.02 (2¢ over-round) — FACT.
- **CME FedWatch: UNVERIFIED by direct read** (embedded app, no public text API). Secondhand via predictionmarketspicks tracker (FedWatch method on fed funds futures, updated Nov 28 4:00 PM ET): 25bp hike **98.6%** — inside the prior ~97–99% range. **Disagreement named:** futures price the exact 25bp outcome ~5–6pp hotter than Kalshi's $0.93; both agree on direction (hike), neither prices a hold above 4% or any cut above 1%. No indicator rule distinguishes 25bp from 50bp, and the market's 50bp tail ($0.03) agrees — size is the open question, not direction.
- **Indicators vs markets: agree.** 5 HIKE / 0 CUT / 5 NEUTRAL, Kalshi total hike $0.96, futures ~99% — direction consensus, size unresolved.

### Verdict
- **Thesis:** 25bp hike Dec 9. The target variable (core PCE, y/y 3.26%, m/m +0.29%) is hot and getting hotter; labor shows no deterioration on any kept read (claims 196k, payrolls +137k, openings +188k over 3 mo); growth runs 4.3%; the Committee already has two dissents for an immediate hike. Markets price it at $0.93–0.99.
- **Evidence:** the table above — every number pulled this session with source + as-of; the two fresh prints since Nov 27 (Oct PCE, Oct starts) both confirm the call, PCE by heating up, starts by rebounding off the CUT tripwire.
- **What would change it:** (1) Michigan prelim Dec 4 below 3.5% — flips a HIKE line to NEUTRAL; (2) claims 4-wk avg above 300k (Dec 3 print) — the fast labor signal turning; (3) Oct JOLTS ~Dec 2 rolling over hard (Sep→Oct negative 3-mo change); (4) Nov starts (mid-Dec) re-flipping housing to CUT; (5) HY OAS breaking 5.00%. Nov CPI lands Dec 10, after the decision — cannot change December.
- **Graham lens (arithmetic, not opinion):** at g = 3.00%, the Gordon multiple 1 ÷ (r − g) is **54.1x at the Nov 25 10Y of 4.85%**, up from 50.5x at the Nov 10 anchor of 4.98% — the market re-priced the same earnings stream ~7% richer as the long rate fell. Friday's Yahoo 10Y close (4.94%) would put it at ~51.5x. Duration ≈ 8 puts the Nov 10→25 −13bp move at about +1.0% on a 10-year position. The margin of safety is thinner than at the Nov 10 anchor on the Friday read — re-anchor to the live print, not the Wednesday one.
- **Next decisive prints:** Oct JOLTS ~Dec 2; claims Dec 3; Nov payrolls + Michigan prelim Dec 4.

**Desk status: COMPLETE. No failures.** Module ran clean (REAL_FRED_RATES); all 10 indicators scored from this session's FRED pulls; Kalshi direct; FedWatch secondhand only (labeled). Module caveats applied: slope and fed-funds change cited only as cross-checked arithmetic / module-reported, never as module FACT.

---

## Run notes
- All 7 desks delivered; no desk FAILED. Two subagent exec calls returned nonzero exit codes inside their own work (Earnings, Quant Lab) — both desks still delivered complete reports and the Quant ledger was verified on disk, so no retry was needed.
- IV-inputs file `2026-11-27-iv-inputs.json` as_of 2026-11-27T14:54:29-07:00, ~22.5h old at run start — within the 26h guard; atm_iv null 6/6 by the expiry-day guard, superseded by the live Yahoo pull in §3.
- Quant ledger: rows #416–#424 appended, now at #424 (file 528 lines). Pre-existing gap — row #246 absent (245→247) — not renumbered.
- GitHub leg skipped per the run brief's ban on GitHub operations.
- No federal shutdown; no data blackout (CR through Dec 11). EIA released normally Nov 25; next Dec 2.
