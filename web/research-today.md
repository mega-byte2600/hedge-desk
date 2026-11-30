# Hedge-Desk Daily Research — Mon 2026-11-30

**Run:** 13:30 PT, Mon Nov 30, 2026. **Watchlist:** SPY, QQQ, AAPL, MSFT, NVDA, TSLA.
**Standing rules:** research + input only (no git, no PRs, no code changes). Yahoo Finance first, Nasdaq second, then fallbacks. ^TNX = 10Y, ^FVX = 5Y (never 2Y); 13W bill is the front-end anchor, labeled 13W. No federal shutdown — CR through Dec 11; EIA/WASDE on schedule. Labels: FACT = primary source + as-of; INFERENCE = stated logic from FACTs; SPECULATION = ungrounded guess, flagged; UNVERIFIED = looked, could not confirm. No Risk of Ruin content anywhere. No trade authorization proposed.

## Decision-relevant items (synthesis — 5)

1. **Dec 9 hike is now a near-certainty in markets; the live question moved to January.** Kalshi Dec 25bp $0.95 (total hike $0.98), FedWatch ~99.6–99.9% secondhand; the >25bp tail collapsed $0.12 → $0.03. Core PCE accelerated to **+3.26% y/y** (Oct, released Nov 25) and the Nov 18 minutes are more hawkish than the 10–2 vote suggested (">25bp could warrant consideration"). Kalshi Jan-2027: 25bp hike $0.55 / hold $0.41 — roughly a coin flip. (Desk 7, FACT)
2. **Tally shifted: 5 HIKE / 0 CUT / 5 NEUTRAL** (was 5/1/4). Housing starts' CUT vote lapsed on the October bounce (+9.9% m/m; Jul→Oct −4.4%, no longer meets the −5% rule). HY OAS widened **+48bp since Nov 12 to 3.68%** — the one line to watch; tripwire 5.00%. 10Y fell 5.15% → 4.94% (Nov 27); Gordon multiple at g=3% expands 46.51x → 51.55x (+10.8%). (Desk 7, FACT)
3. **No earnings binary in the next 2 weeks; one *declared* dividend in the window.** No watchlist earnings Nov 30–Dec 14 (next cluster Jan 27–28). Only declared ex-div: **NVDA Dec 2, $0.25 flat** (announced Nov 17, pay Dec 23). SPY Dec 18 and QQQ Dec 21 are *scheduled* ex-dates per the issuers' distribution schedules, but amounts are undeclared (UNVERIFIED). No increases, cuts, or specials. (Desks 1–2, FACT)
4. **IV < realized on all six names — but no clean "cheap premium" verdict anywhere.** AAPL/MSFT/NVDA/TSLA windows are WINDOW-CONTINGENT (single-day variance share 30–59%); SPY/QQQ provisional until Nov 5 ages out (Dec 3 pull / Dec 4 clean read). **NVDA is the only event-premium name** (live IV 74–78% into Dec 2/Dec 4 expiries; Huang testifies Dec 1) — premium into it = avoid per desk rule. IV rank UNVERIFIED (no free IV history). (Desk 3, FACT/INFERENCE)
5. **OPEC+ failed to set 2027 policy; oil is in a ~20% monthly washout despite a live war.** No 2027 baselines agreed Nov 29; decision deferred to Jun 6, 2027. Hormuz mine claims (3rd tanker, Nov 29) are **unconfirmed**; CENTCOM says it destroyed a mine-laying USV before mines were laid. EIA: 3rd straight crude build (+1.1m bbl). Next hard catalysts: EIA petroleum Wed Dec 2, EIA gas Thu Dec 3, jobs + Michigan prelim Fri Dec 4, WASDE Thu Dec 10. (Desk 5, FACT)

**Correction appended Mon Nov 30 ~13:40 PT (main agent, verified against the package's own table):** item 4 and §3 misattribute the max-variance day for SPY/QQQ. Table 1's max shares — SPY 27.3%, QQQ 26.3% — are **Nov 23's** shares (Nov 29 correction, Yahoo v8 recomputation: SPY Nov 23 27.27% vs Nov 5 26.2%; QQQ 26.32% vs 25.9%), not Nov 5's. The §3 prose ("the Nov 5 crash day is still the largest single contributor in their windows") contradicts the package's own table. Consequence: the Dec 4 read is only a **partial** clean read for SPY/QQQ — Nov 23 (27.3%/26.3%) and Nov 20 (17.7%/19.6%) stay in-window until ~Dec 22. Only AAPL/MSFT go clean on the Dec 2 pull / Dec 3 run. Do not carry "Dec 4 first clean read for SPY/QQQ" into the brief.
**Also:** the #427 turnover flag did NOT ride this run — the Premium desk section publishes IV / RV20 / max-share / window-contingent only; no LOO-RV column, no dropped date, no turnover flag. The Dec 1 reporting-line decision (widget, Sun Nov 29 ~21:11 PT) is still open; the note file did not reach the run's Premium desk agent. The W48 §4 commitment (four fields on the Dec 4 read) still stands.

---

## 1. Earnings Event desk

**Headline: no watchlist earnings in the next 2 weeks (Nov 30 – Dec 14, 2026). No binary event to price, no implied move to compute, no release to tear down this run.**

| Name | Earnings in window? | Next report | Timing |
|---|---|---|---|
| AAPL | No | Jan 28, 2027 (Yahoo) — see note | After close (16:00 ET) |
| MSFT | No | Jan 27, 2027 (Yahoo) | After close (16:00 ET) |
| NVDA | No | Not yet set (Yahoo); expected ~Feb 2027 | UNVERIFIED |
| TSLA | No | Jan 27, 2027 (Yahoo; MarketBeat agrees) | After close (16:00 ET) |
| SPY / QQQ | No | N/A — ETFs, no earnings | N/A |

- **FACT** (Nasdaq earnings calendar API, checked each trading day in the window Nov 30, Dec 1–4, 7–11, 14; pulled Nov 30 ~21:27 UTC): no AAPL/MSFT/NVDA/TSLA/SPY/QQQ row in the window. Rows existed on those dates (e.g. MRVL Dec 1, 5 rows Dec 14), none watchlist.
- **FACT** (Yahoo Finance v7 quote, cookie+crumb, Nov 30): next-earnings timestamps for all four names fall Jan 27–28, 2027 or later. Two independent sources agree on the empty window.
- **AAPL next-date conflict — flagged, immaterial:** Yahoo says Jan 28, 2027; MarketBeat lists Feb 4, 2027 (estimated). Exact date **UNVERIFIED**; both are outside the window, so the window conclusion stands either way.
- **Implied expected move: N/A** — no earnings inside the window, no front-expiry straddle to price. Not computed for the January dates (8 weeks out; not the desk's window).
- **Historical average earnings-day move: UNVERIFIED** — multi-quarter average not computed from free sources this session; 3-month chart history covers only one print per name. Most-recent reaction only (below).

### Most recent prints (context — all four reported Oct–Nov, all after close)

| Name | Last report | Result vs consensus | Reaction-day move* |
|---|---|---|---|
| AAPL | Mon Nov 2, 2026 | EPS $2.10 vs $1.99; rev $114.48B vs $113.40B (beat) | **−1.90%** (Nov 3 close $331.90 vs Nov 2 $338.32) |
| MSFT | Wed Oct 28, 2026 | Nasdaq calendar row, EPS fcst $4.71 | **−0.16%** (Oct 29 $530.14 vs Oct 28 $531.01) |
| NVDA | Tue Nov 17, 2026 | EPS $2.68 vs $2.47; rev $115.84B vs $109.28B (beat) | **−2.89%** (Nov 18 $150.96 vs Nov 17 $155.46) |
| TSLA | Wed Oct 21, 2026 | EPS $0.48 vs $0.455; rev $28.05B vs $28.06B (mixed) | **−3.08%** (Oct 22 $374.58 vs Oct 21 $386.47) |

\*Reaction-day move = close on first session after the after-close print vs close on report day, computed from Yahoo v8 chart closes pulled Nov 30. **FACT** (prices); "beat/miss" labels **FACT** per MarketBeat earnings tables and Apple's own Nov 2, 2026 press release (apple.com/newsroom — revenue $114.5B, +12% YoY; EPS $2.10, +14% YoY; gross margin 47.9% incl. ~1pt tariff-refund benefit). NVDA's −2.89% matches the desk's prior record exactly.

**Corrections to prior record (FACT, verified this session):** AAPL's Q4 FY2026 print was **Nov 2, 2026** (Monday, after close) — confirmed by Apple's own press release and MarketBeat — not Oct 30 as carried in desk memory. TSLA's Q3 print was **Oct 21, 2026**, not Oct 22.

**Technique note:** per `references/statement_analysis.md` (guidance vs consensus → GAAP statement → cash flow → segment margins → balance-sheet deltas → call last): no new release exists in the window, so there is no release to tear down this run. The Nov 2 AAPL and Nov 17 NVDA releases were covered in prior runs; no re-read performed.

**Desk verdict:** nothing material. **INFERENCE:** with no earnings inside the window, near-term premium has no earnings-event risk to avoid on these names — a statement about the calendar only, not a trade view. Next checkpoint: confirm January dates once companies confirm them (AAPL date conflict is the one open item).

**Sources:** Nasdaq earnings calendar API (`api.nasdaq.com/api/calendar/earnings`), 11 window dates + 4 last-report dates, Nov 30; Yahoo v7 quote + v8 chart, Nov 30; Apple Q4 FY2026 press release, Nov 2, 2026; MarketBeat earnings tables; StoneX U.S. Tech Earnings calendar.

---

## 2. Dividend Opportunity desk

**Question:** which watchlist names go ex-dividend in the next 4 weeks (Mon Nov 30 – Mon Dec 28, 2026), and has anything been raised, cut, or special-declared? **Answer: unchanged from Nov 29 — one routine declared ex-date (NVDA, Dec 2, flat $0.25); two scheduled-but-undeclared ETF distributions (SPY Dec 18, QQQ Dec 21). No increases, cuts, or specials announced for any watchlist name in the window.** [FACT]

*As-of: Mon Nov 30, 2026, ~13:30 PT. Verification re-run fresh today, not carried forward.*

### Upcoming ex-dividend dates (4-week window)

| Symbol | Ex-date | Amount | Pay date | Status |
|---|---|---|---|---|
| NVDA | **Wed Dec 2, 2026** | $0.25/qtr | Dec 23, 2026 | **FACT — declared Nov 17, 2026**, flat vs prior quarter |
| SPY | **Fri Dec 18, 2026** | UNVERIFIED | Jan 29, 2027 | Date **FACT — State Street 2026 distribution schedule**; amount not yet declared (declaration ~Dec 17) |
| QQQ | **Mon Dec 21, 2026** | UNVERIFIED | UNVERIFIED | Date **FACT — Invesco schedule**; amount/pay date conflicted (see below) |
| AAPL | none in window | — | — | Last ex-date Nov 12, 2026 ($0.27, paid Nov 16); next expected ~Feb 2027 [INFERENCE from quarterly cadence] |
| MSFT | none in window | — | Dec 10, 2026 (payment only) | Ex-date passed Nov 19, 2026 ($0.98); first payment at new rate Dec 10 |
| TSLA | none — pays no dividend | — | — | [FACT — no declaration; Yahoo chart dividend events empty] |

- **FACT** (Nasdaq dividends calendar API + per-symbol endpoints, desk sweep + synthesizer spot-check Nov 30): NVDA is the only *declared* watchlist ex-div in the window — $0.25, announced Nov 17, 2026, indicated annual $1.00. The synthesizer's spot-check of the calendar API returned the NVDA Dec 2 row directly.
- **NVDA — the only declared in-window ex-date.** [FACT — Nasdaq `/api/quote/NVDA/dividends` re-queried today: ex-date 12/02/2026, $0.25 cash, declared 11/17/2026, record 12/02/2026, payable 12/23/2026; corroborated by Zacks dividend history.] The Nov 17 declaration is a **flat re-declaration, NOT a new increase** — do not report it as a raise. The actual increase was May 20, 2026 ($0.01 → $0.25, +2,400%). Capture requires owning shares before the Dec 2 open; $0.25 on a ~$152.55 stock (Yahoo v8 meta, Nov 30 close) is a ~0.66% forward yield — no capture edge [INFERENCE].
- **SPY — Dec 18 is scheduled, amount undeclared.** [FACT — State Street 2026 distribution schedule, re-confirmed today via worldmoneyroadmap.com (data as of Nov 20, 2026) and dividendvision.com (updated Nov 30, 2026): ex-date Fri Dec 18, 2026, payable Fri Jan 29, 2027; dividendmax.com lists declaration Dec 17, 2026.] Amount is **UNVERIFIED** — do not carry the ~$1.889 estimate (last quarter's amount) as a fact. **Watch item:** the same State Street schedule lists a **potential Dec 31, 2026 excise distribution** (payable Jan 29, 2027) — scheduled as a possibility, not declared; amount UNVERIFIED. Last paid distribution: $1.88883, ex Sep 18, 2026, paid Oct 30, 2026 [FACT].
- **QQQ — date scheduled, amount and pay date conflicted (unchanged).** [FACT — Invesco schedule: ex-date Mon Dec 21, 2026, pay date Mon Jan 11, 2027, amount not declared as of Nov 13.] **Conflict flagged, still open:** dripcalc.com claims the Dec 21 dividend is "declared" at $0.7941 payable Dec 28, 2026 — but $0.7941 is exactly the Dec 2025 amount ($0.79408), Nasdaq's own QQQ dividends endpoint (assetclass=etf, re-queried today) shows no Dec 2026 row, and dividendmax.com lists it as a forecast with declaration Dec 18 and pay date Dec 28; divtrkr.com gives yet another pay date (Jan 7, 2027). **Amount: UNVERIFIED. Pay date: UNVERIFIED** (Jan 11 per Invesco schedule vs Dec 28 / Jan 7 per aggregators). Buy-by close is Fri Dec 18 for the Dec 21 ex-date [FACT — T+1 settlement arithmetic on a Monday ex-date]. Last paid: $0.75143, ex Sep 21, 2026, paid Oct 8, 2026 [FACT — Nasdaq ETF endpoint].
- **No increases, cuts, or specials announced for any watchlist name in the window.** [FACT — Nasdaq dividends calendar sweep weeks of Nov 30, Dec 7, Dec 14, Dec 21 (no watchlist rows); Nasdaq per-symbol dividend histories; news sweep Nov 29.]
- **MSFT — increase already in effect, not new:** Sep 15, 2026 board raise $0.91 → $0.98 (+$0.07, +7.7%), payable Dec 10, 2026 to holders of record Nov 19, 2026. [FACT — Microsoft newsroom, Sep 15, 2026.]
- **AAPL — increase already in effect, not new:** $0.26 → $0.27 (+3.8%), declared Apr 30, 2026, first paid May 14, 2026. [FACT — Nasdaq AAPL dividend history.]
- **No watchlist name cut or suspended** in 2026; the 36 US cutters/stoppers year-to-date (StockDecider, to Nov 20) were concentrated in food/restaurants and include no watchlist name. [FACT — secondary study; watchlist absence cross-checked against Nasdaq histories.]

### Consecutive-increase counts (desk standard: announcement-date counting, `~/workspace/hedge-desk-research/dividend-count-standard.md`)

| Symbol | Count | Basis |
|---|---|---|
| MSFT | **24 consecutive annual increases** | [FACT — desk standard; streak incl. Sep 15, 2026 raise to $0.98; initiated 2003.] Two third-party write-ups this week say "25-year streak" — a different counting methodology, not a new fact; the desk does not drift. Next raise expected Sep 2027. |
| AAPL | **14 consecutive years** | [INFERENCE — increases announced every year 2013–2026; latest $0.26 → $0.27, May 2026. Corroborated by financecharts.com and the Nasdaq payment history. Full 2013–2026 run NOT re-verified against Apple IR this run; screeners have disagreed before (12 vs 14 vs 15).] Next raise expected May 2027. |
| NVDA | **2 increases in the last 5 years** | [FACT — Zacks dividend history: $0.01 → $0.25 in 2026 is the step that matters; no consecutive-years streak claim made.] |

**Value lens / decision relevance:** nothing in this window changes a margin-of-safety read: the only in-window cash event is NVDA's $0.25 flat re-declaration (0.66% forward yield), and the two ETF distributions are undeclared amounts on scheduled dates. No raise, cut, or special alters any watchlist name's payout thesis. The MSFT $0.98 payment on Dec 10 is the first cash at the raised rate — already priced into the 0.80% forward yield, not a new signal. [INFERENCE]

**Method notes:** Nasdaq dividends calendar API, weeks of Nov 30 / Dec 7 / Dec 14 / Dec 21: rows returned for other companies, zero watchlist hits in the agent's sweep — **caveat:** the calendar sweep did not surface NVDA Dec 2 in the agent's run even though the per-symbol endpoint confirms it declared, so the calendar API is not a reliable negative; per-symbol histories are the primary check (the synthesizer's own spot-check did return the NVDA Dec 2 calendar row, so the endpoint is flaky rather than empty). Yahoo v8 chart `events=div` returned **no dividend events for any of the six names** today — including AAPL Nov 12, which definitely occurred — so that pull is unusable as corroboration and is not treated as evidence of absence. SPY returned zero rows on Nasdaq's ETF dividends endpoint (rCode 200, empty data) — an endpoint limitation, not evidence of no distribution; SPY Dec 18 confirmed via the State Street schedule instead.

**Desk verdict:** nothing material. NVDA Dec 2 is routine and flat; SPY Dec 18 and QQQ Dec 21 are scheduled dates with undeclared amounts. **Correction note:** this section was first written from the desk agent's headline plus the Nov 29 carry and a synthesizer spot-check, which wrongly showed no SPY/QQQ ex-div in the window. The agent's full text arrived after the first write and corrected it — SPY Dec 18 and QQQ Dec 21 are scheduled per the issuers' distribution schedules (dates FACT, amounts UNVERIFIED). The section above is the corrected version.

**Sources:** Nasdaq dividends calendar API, Nov 30; Nasdaq per-symbol dividend histories (NVDA/AAPL/MSFT) + ETF dividends API (QQQ/SPY); State Street 2026 SPDR distribution schedule (via worldmoneyroadmap.com, dividendvision.com); Invesco QQQ schedule (via wallstreethorizon.com, financialregulationcourses.com); Microsoft newsroom Sep 15, 2026; Zacks dividend histories; financecharts.com; StockDecider 2026 raises/cuts study (Nov 22, 2026).

---

## 3. Overnight Premium desk (IV)

### Freshness guard — PASS (within 26h), labeled STALE
- File `~/workspace/hedge-desk-research/nightly/2026-11-29-iv-inputs.json` exists. **as_of: 2026-11-29T14:54:29−07:00** — ~22.5h old at run start (13:26 PT), inside the 26h guard. **FACT**
- It is yesterday's post-close pull, so every number from it below carries the **STALE** label. It is not today's IV.
- File note: repo failover module unavailable in the clone; legacy Yahoo-only pull used. **FACT (file's `failures` field)**
- Heads-up for tonight's 13:54 PT pull: the file's nearest expiry (2026-11-30) died at 16:00 ET / 13:00 PT today, and the pull switch is still inert (user decision pending) — so tonight's pull will fail closed to `atm_iv=null` on all six names per the post-expiry guard. **INFERENCE** (code + clock)

### Table 1 — STALE snapshot (Nov 29 file, as_of Nov 29 14:54 PT; expiry Nov 30, 1 DTE)

| Sym | ATM IV | RV 20d | IV−RV | Max 1-day var share | Window-contingent? |
|---|---|---|---|---|---|
| SPY | 20.24% | 32.81% | −12.6pp | 27.3% | No |
| QQQ | 30.92% | 49.07% | −18.1pp | 26.3% | No |
| AAPL | 22.27% | 28.51% | −6.2pp | 45.4% | **Yes** |
| MSFT | 33.16% | 39.35% | −6.2pp | 37.3% | **Yes** |
| NVDA | 71.83% | 130.67% | −58.8pp | 59.0% | **Yes** |
| TSLA | 48.89% | 77.38% | −28.5pp | 30.4% | **Yes** |

Realized window for all six: 2026-10-30 to 2026-11-27 (19 closes). **FACT (file)**
- Stale-jump screen: AAPL, MSFT, NVDA, TSLA are **WINDOW-CONTINGENT** — any IV-vs-realized verdict on them is **WINDOW-CONTINGENT, not clean**. SPY/QQQ pass the >30% rule, but the Nov 5 crash day is still the largest single contributor in their windows and stays in-window through the Dec 2 pull (drops out Dec 3 pull) — so the SPY/QQQ "IV below realized" read is provisional until the Dec 4 clean read. **FACT (file shares) + INFERENCE (clean-read calendar, standing record)**

### Table 2 — LIVE Yahoo pull (labeled live; Mon Nov 30 ~13:27 PT, cookie+crumb handshake, nearest *unexpired* expiry — Nov 30 expiry already dead)

| Sym | Spot | ATM strike | Call IV | Put IV | ATM IV mean | Expiry | DTE |
|---|---|---|---|---|---|---|---|
| SPY | 731.66 | 732 | 14.65% | 11.83% | **13.24%** | Dec 1 | 1 |
| QQQ | 658.15 | 658 | 21.38% | 21.33% | **21.35%** | Dec 1 | 1 |
| AAPL | 354.00 | 355 | 19.32% | 23.19% | **21.26%** | Dec 2 | 2 |
| MSFT | 487.20 | 487.5 | 28.36% | 37.44% | **32.90%** | Dec 2 | 2 |
| NVDA | 152.55 | 152.5 | 69.34% | 79.32% | **74.33%** | Dec 2 | 2 |
| TSLA | 413.73 | 412.5 | 43.62% | 46.17% | **44.89%** | Dec 2 | 2 |

- Live IV is lower than the STALE Nov 29 prints on SPY (13.2% vs 20.2%) and QQQ (21.4% vs 30.9%), near-flat on the single names. **FACT** — but this is **not** an apples-to-apples IV move: different expiries/DTEs (Dec 1/2 vs Nov 30), so do not read it as a vol regime change. **INFERENCE**
- Data-quality caveat: SPY Dec 1 ATM quotes are crossed in the Yahoo snapshot (call bid 3.13 > ask 3.00; put bid 2.83 > ask 2.73) — treat the SPY 13.24% mean with caution. Other five names show normal bid<ask. **FACT (pull output)**
- Skew: puts trade rich to calls on MSFT (+9.1pp), NVDA (+10.0pp), AAPL (+3.9pp) — normal equity downside skew, not a parity violation; no parity check was run (needs rates/dividends), and per desk rule parity math outranks any model read. **FACT (pull output) + INFERENCE**

### Term structure (live, same pull)

| Sym | 1–2 DTE | Dec 4 (4 DTE) | Dec 18 (18 DTE) | Shape |
|---|---|---|---|---|
| SPY | 13.24% | 18.83% | 19.03% | Front depressed; flat Dec 4→18 |
| QQQ | 21.35% | 28.75% | 27.86% | Front depressed; flat-to-down |
| NVDA | 74.33% | 78.49% | 64.17% | Hump at Dec 4, decays by Dec 18 |
| TSLA | 44.89% | 50.75% | 47.86% | Mild hump at Dec 4 |

No front-month event hump on the indexes — the curve is upward-sloping out of the 1-DTE stub, consistent with no binary event in the immediate front. NVDA/TSLA hump at Dec 4, then decay. **INFERENCE**

### Earnings inside the window — NONE
- Live Nasdaq earnings-calendar sweep Nov 30–Dec 14: zero watchlist hits. Corroborated by the Nov 29 file's 45-day sweep (next_earnings null for all six). **FACT**
- No premium-into-earnings avoidance call is triggered on any name.

### Events inside the window (non-earnings)
- **NVDA: Huang testifies Dec 1** (tomorrow) — inside the Dec 2/Dec 4 windows, where NVDA IV is already the tape's outlier at 74–78%. Premium into that event = avoid per desk rule. **FACT (standing record) + INFERENCE**
- Macro front week: JOLTS ~Dec 2, claims Dec 3, payrolls + Michigan prelim Dec 4 — all inside the Dec 4 expiry; that is what the Dec 4 hump on NVDA/TSLA is most plausibly pricing. **FACT (standing Desk 7 calendar) + INFERENCE**

### IV rank — UNVERIFIED
No IV history is available from free sources, so IV rank / IV percentile cannot be computed. **No name is flagged "elevated IV rank"** — the only elevation claim available is absolute: NVDA near-term IV (74–78%) is far above the rest of the watchlist and above its own Dec 18 level (64%), i.e. near-term event premium, not a rank statement. **UNVERIFIED (rank); FACT (levels)**

### Verdicts (each with what would change it)
1. **IV < realized on all six — but no clean "cheap premium" verdict anywhere.** SPY/QQQ provisional until Nov 5 ages out (Dec 3 pull / Dec 4 run); AAPL/MSFT/NVDA/TSLA WINDOW-CONTINGENT by the >30% rule. **What would change it:** the Dec 3 pull dropping Nov 5 (SPY/QQQ/TSLA) and the Dec 2 pull dropping the Nov 4 up-day (AAPL/MSFT); NVDA stays contingent on Nov 23 until ~Dec 22.
2. **No premium-selling edge is claimable today on IV-vs-realized grounds** — every comparison is polluted by a jump day. The live front-end IV being below the STALE RV20 is a statement about a contaminated window, not a mispricing. **INFERENCE**
3. **NVDA is the only name with event premium in the window** (Dec 1 testimony + Dec 4 macro), and it is the only name where the desk rule bites: avoid selling premium into it. **INFERENCE**
4. **Nothing else is actionable on IV today.** Index front IV is low in absolute terms and the curve carries no event hump; no earnings; no rank signal exists. **INFERENCE**

**Sources:** `~/workspace/hedge-desk-research/nightly/2026-11-29-iv-inputs.json` (as_of 2026-11-29T14:54:29−07:00) — STALE; live Yahoo v7 options chains, cookie+crumb via curl-seeded jar, Mon 2026-11-30 ~13:27 PT; Nasdaq earnings calendar API sweep, Nov 30–Dec 14; technique: `references/derivatives_options.md`.

---

## 4. Open Quant/AI Model Lab

**Coverage (FACT, verified at source this run):** arXiv q-fin Mon 30 Nov listing — 20 new + 9 cross-listed + 18 replacements, closing the Nov 25–27 submitted window (no Thu 27/Fri 28 announcement — Thanksgiving). API submittedDate range Nov 26–30 returned only 14 of 29 (missing 13 Nov-25 submissions + 2 cross-lists); the listing caught all. GitHub leg SKIPPED per the run brief's ban on GitHub operations — no new-repo discovery, no repo re-checks, no repo contents/license verification (code links named in comments NOT verified). All candidates scorer-run with the repo module (never hand-scored). 16 new ledger rows appended (#430–#445). No TEST/INTEGRATE movement (run max 61).

### New candidates (scored, dispositioned)

| # | Candidate | Score | Disposition | Why |
|---|---|---|---|---|
| 445 | Dubinsky/Johannes/Kaeck/Seeger — "Option Pricing of Earnings Announcement Risks" (RFS 32(2), 2019) | 61 | **WATCH** | Run's top score. Separates earnings-announcement price uncertainty from normal day-to-day vol; event uncertainty quantitatively large, varies over time, informative about future return vol. The event-vol decomposition behind the desk's avoid-short-vol-into-earnings rule and the IV-crush read; peer-reviewed RFS. Scorer: signal 4 / data 3 / impl 2 / risk 3 / cred 5. Re-check: full-paper read for the estimator's desk use. |
| 432 | Gun — "From Prompt to Variable: How Acceptance, Section, and Label Rules Shape LLM-Extracted Financial Disclosures" (arXiv:2611.37293, IEEE BigData 2026) | 53 | **WATCH** | 15,600 SEC 10-K filings (2000–2025): identical models/prompts/docs produce different variables and opposing conclusions under different acceptance/section/label rules. Earnings-desk relevant: any LLM extraction of filings/releases must fix its acceptance rule first — a direct audit input to desk LLM use. |
| 433 | Gun — "When Multi-LLM Agreement Misses Shared Errors: Evidence from Debt Covenants in 10-K Filings" (arXiv:2611.37296, IEEE BigData 2026) | 53 | **WATCH** | Multi-LLM consensus does not certify accuracy: raw agreement can hide an error a pipeline rule induces in every model. Pairs with #432 as the desk's LLM-audit pair — consensus ≠ verification for any LLM extraction workflow. |
| 444 | Peng/Abdelfattah — "Forecasting realized volatility using idiosyncratic and systematic jump risks: ML with market regimes" (Systems and Soft Computing 9, 2026) | 53 | **WATCH** | ML + regime-dependent parameters forecast sector RV (HAR-style predictor set incl. systematic co-jumps, idiosyncratic jumps); WRDS HF data 2007–2026, five SPDR sector ETFs; three-regime ensemble lifts OOS R² 0.5312→0.5928 (XLY), 0.4538→0.6093 (XLP). Data is licensed WRDS HF. Re-check: read the journal article at source; horse-race the regime idea on desk RV data. |
| 430 | Wang/Rachev/Fabozzi — "Accounting for News" (arXiv:2611.36771) | 51 | **WATCH** | Text's meaning = the revision it induces in expected outcomes; exact identity splits the event-day price move among fundamentals, later returns, and valuation. Decade of 8-K filings: text accounts for 5.5% of event-day return variance. Earnings-desk relevant: news→fundamentals decomposition for earnings-day moves; method transfer only, no code. |
| 443 | Lee/Chang/Song — "A hybrid graph neural network for realized volatility forecasting" (HyGNN-RV, SSRN 7576359) | 51 | **WATCH** | Daily/weekly/monthly RV + jump component each define an asset-relation graph; DJIA constituents 2014–2025: lowest MSE/QLIKE, −9.9%/−3.4% vs second-best, first in all six windows incl. COVID + tariff-shock periods. Vol-forecasting horse race candidate vs HAR/LOO benchmarks; no code. |
| 434 | Koa et al. — "Don't Model the Price, Model the Investors" (RoleCast, arXiv:2611.37390, ICAIF 2026 Workshop Best Paper) | 50 | **WATCH** | Market as investor archetypes; LLM agent simulates each archetype's portfolio actions from real 13F disclosures, aggregates into simulated demand, price forecast via closed-form equation. Agent-based forecasting from public 13F; no code link. Re-check: code release? Look-ahead audit required before any use. |
| 431 | Wang/Zhou/Niu/Hong — "Fourier-Block CTMC Pricing of American Futures Options under Jump-Diffusion Models" (arXiv:2611.35557) | 48 | **WATCH** | Fourier-block CTMC: DFT reduces the (NxNv)×(NxNv) matrix-exponential to Nx independent Nv×Nv problems; American futures options under SV + jumps. Premium-desk methodology: American-option pricing engine; no code link. |
| 435–442 | MFFDFA-LSTM commodity forecasting (31); BSDE dynamic risk measures (33); Hull-White Bermudan swaption calibration (37); ProvenanceTrace atomic claim verification, vision paper (41); robust Nash investment-consumption games (28); Expected Shortfall under AL likelihood (34); LLM agents on obfuscated futures data (37); Generalised market impact (34) | 28–41 | **ARCHIVE** | Archived on band discipline — pure theory, no desk transfer, vision paper without implementation, or commodity-only with no vol/options transfer. |

Triage exclusions (no ledger rows): 2611.34963 IAM climate emulator, 2611.35123 TAVR diffusion, 2611.35130/2611.35139 org theory, 2611.35740 AI-inference commodity market, 2611.36023 AgroFood GTAP, 2611.36154 human-AI synergy, 2611.36159 workplace amenities, 2611.36701 corruption lab experiment, 2611.37067 airline outsourcing, 2611.37124 production-network rewiring, 2611.37163 stopping-game PBE, 2611.37536 LLM personalization, 2611.37645 Google AI Overviews opt-out, 2611.37691 Iberian CfDs, 2611.37725 quantum StQP (all out of scope).

Replacements: #213 CosmosAlpha v1→v2, #317 Ruelloux bond-yield string model v1→v2, #318 Qureshi committed-rebalance v1→v2, #353 Filipovic kernel framework v1→v2, #364 LLM KG survey v1→v2 (title updated, 80-reference guide with dataset/code links added) — version movement only, no disposition change. Re-checks via arXiv API id_list (two batches): #4, #9, #13, #14, #15, #20, #21, #25, #30, #31, #255, #257, #312/#331–#337/#339–#342/#344–#351 spot set, #352–#357, #361–#368 spot set, #410, #416, #417, #418 — no version movement, all stay WATCH/ARCHIVE as recorded.

**Desk verdict:** the run's one item with desk-transfer potential is **#445 (Dubinsky et al., RFS 2019)** — the earnings-event-vol decomposition that underwrites the Premium desk's avoid-short-vol-into-earnings rule; worth a full-paper read. The Gun pair (#432/#433) is the second item: an acceptance-rule audit for any desk LLM extraction of filings. Everything else is WATCH at most; nothing scores into TEST/INTEGRATE. All claims above are source-reported from abstracts (UNVERIFIED at full-paper level) unless noted.

**Sources:** arXiv q-fin listing Mon Nov 30 + arXiv API; SSRN 7576359; journal article via bioengineer.org secondary summary (primary page not opened this run — #444's figures UNVERIFIED at primary source). Ledger: `~/workspace/hedge-desk-research/quant-lab-ledger.md` rows #430–#445 + run note.

---

## 5. Weather / War / Logistics Futures Event desk

**As-of:** Yahoo v8 chart pulls ~13:30 PT Mon Nov 30, 2026; daily bars dated 2026-11-30 are the latest prints. All % changes recomputed from the two closes named.

### 1. Catalyst triage — what moved / moves next

**A. OPEC+ fails to set 2027 policy — top catalyst [FACT]**
- 42nd OPEC/non-OPEC ministerial, Sun Nov 29: no agreement on 2027 production baselines. Decision deferred to **June 6, 2027** "or earlier, if market conditions may permit." Iraq challenged the production-capacity assessment meant to guide 2027 targets and is seeking a quota rise to 5.9m bpd. Sources: WSJ, Reuters via Boston Report/EnergyNow, Nov 30.
- [INFERENCE] No quota framework for 2027 = no supply discipline anchor into next year; combined with the IEA surplus call (below), the curve is pricing oversupply risk, not scarcity — despite the war premium.

**B. US–Iran / Strait of Hormuz — live, but flows still moving [FACT, with UNVERIFIED mine claims]**
- IRGC Navy claimed late Sun Nov 29 a **third tanker struck a naval mine ~2 km off Ghanam Island** in the Strait; two earlier mine claims near Khasab. **None of Tehran's mine claims has been independently confirmed**; CENTCOM rejected earlier ones outright.
- CENTCOM: US forces saw the IRGC launch an unmanned surface vessel to lay mines on Nov 29 and a US aircraft destroyed it before any mines were laid. [FACT — CENTCOM]
- Iranian FM Araghchi: Tehran's "two-day proposal" still on table — US lifts the naval blockade of Iranian ports first, Iran reopens the strait the next day. [FACT — reported statement; outcome SPECULATION]
- JMIC has logged 203 regional maritime incidents since Mar 1; UKMTO: transits rose last week but remain below pre-war levels. [FACT]
- Flows: Middle East crude supplies at **75–85% of pre-war levels in Nov** (vs 80–90% in Oct), still above the 60–70% needed to keep global markets balanced; combined Saudi/UAE/Iraq/Kuwait exports +10% to 15.53m bpd in Oct (Bloomberg tanker data via Barchart). IEA: Hormuz crude+fuels 9.1m bpd in Q3 vs 21.4m bpd a year earlier. [FACT, as reported]
- Ukraine stepped up strikes on Russian energy: **15 refineries hit in Nov**, >3.6m bpd combined nameplate (>half Russia's capacity); Russian refinery runs 2.6–2.7m bpd, down by half since Oct 30, lowest in 20+ years (Bloomberg/Rystad via Barchart). Putin vowed retaliation. Russia launched 139 drones at Ukraine overnight Nov 29–30, hitting substations in six regions. [FACT, as reported]
- [INFERENCE] The market is pricing a *contained* disruption: flows depressed but not cut, Gulf exports recovering — which is why a shooting war in the Gulf coincides with a ~20% monthly oil drop (see §2).

**C. EIA petroleum — third straight crude build [FACT — EIA Weekly Petroleum Status Report, released Wed Nov 25, week ending Nov 20]**
- Commercial crude **+1.1m bbl to 418.9m bbl** (3rd straight build), ~3% below the 5-yr average; in line with the WSJ survey (+1.1m). Gasoline **+1.7m to 217.7m** (3% above 5-yr avg); distillate **+0.7m to 105.6m** (6% below 5-yr avg). Cushing **−0.5m to 25.6m**. SPR **−2.9m to 273.5m**. Production 14.065m bpd (+33k bpd). Rig count +6 to 469.
- Next weekly petroleum release: **Wed Dec 2, 10:30 ET** on the standing Wednesday schedule. No shutdown/blackout issue — releases on schedule per standing rule. [FACT]

**D. EIA natural gas — first withdrawal of heating season [FACT — EIA, released Nov 25, week ending Nov 20]**
- Storage **−24 Bcf** (vs 19 Bcf expected) to **3,858 Bcf**; −2.0% y/y, **+2.1% vs 5-yr avg** (3,778 Bcf). Next storage report Thu Dec 3; NGI projects a −20 Bcf draw (vs 12 Bcf year-ago, 40 Bcf 5-yr avg). LNG feedgas ~21.7 Bcf/d, near the 21.8 record. EIA Nov STEO: Henry Hub avg $2.87/MMBtu Nov–Mar on warm weather / 13% fewer Nov heating degree days.
- EU storage 66% full Nov 27 — lowest on record for the date, 10 pts below a year ago. [FACT — Morgan Downey]

**E. USDA — Nov WASDE is 20 days old; next Dec 10 [FACT]**
- WASDE-677 (Nov 10): corn ending stocks **1,758m bu (−91m)**, stocks-to-use 10.8%, season price $4.60; soybeans **300m bu (−15m)**, 6.5%, $12.10; wheat **743m bu (+3m)**, $6.20. DTN: US numbers bullish corn/soy, neutral wheat; world soybean stocks below the survey range, world wheat stocks above it.
- **Next WASDE + Crop Production: Thu Dec 10, 12:00 ET** (USDA schedule). USDA Crop Progress due today Mon Nov 30, 4:00 p.m. ET — **not yet reflected in sources checked at pull time: UNVERIFIED**.
- Fresh ag flow today [FACT — Feedstuffs, Nov 30]: two soybean flash sales — 19.8m bu to China, 17.9m bu to unknown destinations, 2026-27 delivery. Export inspections wk ending Nov 26: corn 27.8m bu (−41% w/w; cumulative 566m bu, −25% y/y); soybeans 41.3m bu (−31% w/w; cumulative 685.6m bu, +57% y/y). Brazil soy planting 86–91% complete; AgroConsult est. record 6.698b bu; real +~8% in two days made US beans ~20¢/bu cheaper for foreign buyers. US winter wheat 54% good-excellent (vs 48% a year ago), 95% planted; corn harvest ~94–95% complete.

**F. Section 301 tariffs — proposed, NOT effective [FACT — USTR, Nov 25]**
- USTR affirmative determinations vs **14 economies** (China, EU, Japan, Korea, Taiwan, Switzerland, Singapore, Indonesia, Malaysia, Thailand, Cambodia, Bangladesh, India, Vietnam) on structural excess manufacturing capacity; proposed additional tariffs: up to 15% (EU/Japan/Korea/Switzerland/Taiwan), 18% (Indonesia/Malaysia/Thailand/Cambodia/Bangladesh), **20% (China, Singapore — net of existing Sec. 301 duties)**, 25% India, 35% Vietnam. Singapore: 10% if a reciprocal trade agreement is reached. Comments due Jan 5, 2027; hearings begin Jan 25, 2027. Nothing in force yet.
- [INFERENCE] Watchlist relevance is second-order but real: semiconductors / lab instrumentation are named covered sectors — a tariff overhang on NVDA/MSFT/AAPL hardware supply chains and on Singapore/Malaysia-linked AI-server flows. No earnings or margin impact is quantifiable until final rates land — do not model it as effective. Related context carried from prior record: FT reported Nvidia told Dell/Supermicro to halt AI-server shipments to Malaysia, Singapore, Thailand, Indonesia under the Nov 19 BIS rule; whether the halt is temporary is **UNVERIFIED**.

### 2. Futures reads — what the curves are pricing

Yahoo v8 chart pull, Mon Nov 30 intraday (UA-only; front-month continuous):

| Contract | Last | Fri Nov 27 close | Nov 24 | Read |
|---|---|---|---|---|
| WTI crude CL=F | $82.69 | $83.08 | $82.05 | Flat-to-soft day |
| Brent BZ=F (Feb, post-roll) | $88.24 | $91.40* | $91.40 | Sharp slide — see note |
| Nat gas NG=F (Jan) | $3.395 | $3.49 | $3.32 | Warm-weather fade |
| Gold GC=F | $3,653.10 | $3,639.60 | $3,561.90 | Rebounding off lows |
| Silver SI=F | $43.24 | $43.17 | $40.76 | +~6% in 4 sessions |
| Corn ZC=F | 456.25¢ | 446.75¢ | 434.0¢ | +5% in 4 sessions |
| Soybeans ZS=F | 1,259.5¢ | 1,266.25¢ | 1,234.0¢ | Holding gains |
| Wheat ZW=F | 588.0¢ | 566.5¢ | 569.75¢ | Month-end bounce |
| Copper HG=F | $5.554 | $5.52 | $5.36 | Firm |

\* Yahoo BZ=F previous close is the rolled Feb contract; not comparable to the Jan contract.

- **Crude — November is a ~20% washout [FACT]:** both benchmarks head for their first monthly decline since June (~−19% WTI, ~−18% Brent). Jan WTI settled Mon **$82.40 (−0.8%)**; Jan Brent went off the board at **$95.66 (+0.2%)** (WSJ). Feb Brent traded ~$91.33 midday (OPIS) then slid to ~$88.2–88.6 late (Yahoo/energynews) — **expiry-day distortion: do not read the Feb print as a clean month-end Brent close.** WTI curve: Jan $83.52 vs Feb $82.48 (OPIS) = **~$1.04 backwardation**; Brent Jan $95.93 vs Feb $91.33 = steep backwardation, inflated by the roll. [INFERENCE] The curve prices near-term tightness (war premium, Cushing draws) against a looser 2027 (no OPEC+ framework + IEA surplus). EIA Nov STEO: Brent avg $104 Nov, $99 Dec, **$86 in 2027** as Middle East flows return and inventories rebuild. IEA (Nov 13): 2026 demand cut to 102.29m bpd; market swings to a **2m bpd surplus this quarter** — first surplus since the Iran war began.
- **Nat gas — weather beats storage [FACT + INFERENCE]:** Jan futures fell ~5% Fri to ~$3.45–3.52 despite the bigger-than-expected 24 Bcf draw; LSEG 2-wk heating-degree-day outlook slipped to 292 from 299. [INFERENCE] Warm Dec forecasts + Lower-48 output ~113 Bcf/d dominate; record LNG feedgas is the floor, not the driver.
- **Gold/silver — brutal month, sharp snap-back [FACT]:** COMEX Dec gold settled **$3,637.70 (−0.1% day, −6.4% month — third straight monthly decline)**; silver **$42.918 (−13% month)**. Spot gold touched **$3,703.09** in early Asia Mon — first above $3,700 in ~2 weeks — after a Nov range of $4,036 → $3,426.35 low. Fri: silver futures +10%, gold +4%. [INFERENCE] The rebound looks partly mechanical (short-covering / silver-led) plus revived physical demand in India/China; the Dec 9 Fed hike (near-certain per Desk 7) and a firm dollar cap the upside — a test of the floor, not a confirmed turn.
- **Grains — contango/flat [FACT]:** corn Dec $4.405 vs Mar $4.5675 (contango ~16¢, Feedstuffs Mon settlements); soy Jan $12.61 vs Mar $12.625 (flat); wheat Dec 577¢ (Nov 23 USDA) vs Mar 595.5¢ (contango). [INFERENCE] WASDE tightening is in the price; the next mover is Dec 10 WASDE + Brazil weather (critical soy period mid-Dec–Jan).

### 3. Watchlist linkage
- **SPY/QQQ:** the dominant macro read is the oil/gold tape — a ~20% Nov oil drop with a war premium still attached is disinflationary tailwind for equities into the Dec 9 FOMC, but the OPEC+ vacuum + Hormuz mine risk keep a fat-tailed upside in crude. No direct watchlist-name catalyst from this desk today.
- **NVDA:** Section 301 (proposed semi tariffs) + BIS SE-Asia server-shipment halt reports are the two live overhangs; both are proposed/unconfirmed in effect — **UNVERIFIED** as earnings impact.
- **AAPL/MSFT/TSLA:** no fresh futures/logistics catalyst today; tariff headline risk is the shared channel.

### 4. Nothing material / gaps
- No new USDA or EIA release today; next hard catalysts: **EIA petroleum Wed Dec 2, EIA nat gas Thu Dec 3, USDA Export Sales Thu Dec 3, WASDE Thu Dec 10**.
- **UNVERIFIED:** today's Crop Progress (4 p.m. ET) results; permanence of the Nvidia SE-Asia shipment halt; any independent confirmation of the third Hormuz mine strike (vessel name / insurer / flag-state); full Dec-2 EIA petroleum numbers (not yet released).

**Sources:** eia.gov Weekly Petroleum Status Report (Tables 1/4, week ending Nov 20, released Nov 25) + EIA nat-gas storage release Nov 25 + EIA Nov STEO (Nov 10); USDA WASDE-677 (Nov 10) + USDA release calendar (next WASDE Dec 10); WSJ oil/gold settles Nov 30; OPIS via TradingView Nov 30; Barchart Nov 30; EnergyNow Nov 30; Schwab "What's Impacting Futures" Nov 30; Morningstar/Dow Jones Nov 25; CENTCOM via AND Magazine morning brief Nov 30; USTR Nov 25 determinations + Singapore METI statement Nov 26 + Thompson Coburn/Alvarez & Marsal summaries; Feedstuffs afternoon recap Nov 30; Wright on the Market weekly ag rewind Nov 29; Yahoo Finance v8 chart (UA-only) pulled Mon Nov 30 ~13:30 PT.

---

## 6. Box / Parity Observer

**Verdict: No parity violation. No new methodology document today. One watch item: S&P DJI style pro forma files due Dec 4.**

### 1. Parity sanity check — SPY options, live Yahoo pull (cookie+crumb v7)

SPY regular close Nov 30: **$731.66** (+0.46% vs prior close $728.32); post-market **$733.18** (+0.21%). Source: Yahoo Finance v7 options/quote, pulled Mon Nov 30 ~13:26 PT (post-close). **[FACT]**

Synthetic forward (C − P + K, mid quotes, r≈0 — discounting at ~4% over 1–3 days is <$0.10):

| Expiry | Synthetic forward range (strikes 717–746) | vs regular close | vs post-market price |
|---|---|---|---|
| Dec 1, 2026 (1 DTE) | $732.12–$733.45, mean ~$732.7 | +$1.04 (+14 bps) | −$0.5 |
| Dec 3, 2026 (3 DTE) | $732.61–$733.12, range only $0.51 across 30 strikes | +$1.39 (+19 bps) | −$0.1 |

- **Parity holds.** The Dec 3 synthetic forward is flat to within $0.51 across 30 strikes — no strike-dependent mispricing. **[FACT, computed from the pull above]**
- The +$1.0–1.4 gap vs the regular close is **explained by the post-market move, not a violation**: the synthetic forward tracks the live post-market price ($733.18) to within $0.1–0.5. **[INFERENCE — supported by the post-market quote matching the synthetic forward]**
- **Box check (same data):** Dec 3 synthetic forward at K=720 ($732.98) vs K=740 ($733.05) differs by **$0.07 over a $20 width** — no box arbitrage, well inside bid/ask. **[FACT, computed]**
- Caveats: SPY options are American-style, so parity is a band, not exact equality; Dec 1 marks are noisier (wide far-strike spreads, a few crossed post-market quotes, e.g. 730 put bid $2.06 / ask $1.97). Mid-based deviations sit inside the combined bid/ask spread — **nothing executable**. **[FACT/INFERENCE]**

### 2. Index methodology

- **S&P DJI growth/value overhaul — announced Oct 23, 2026; effective Dec 21, 2026 (annual reconstitution).** Growth drops 12-month price momentum; value adds intangibles-adjusted book-to-price, a trailing/forward earnings blend, and free-cash-flow-to-price. Pro forma files to clients **Dec 4**. ≥$375B passive tied to affected gauges (Bloomberg Intelligence's James Seyffart estimate). Parent S&P 500 admission criteria unchanged — no SPY membership impact; this is style-index (IVW/IVE/SPYG) reclassification only. **[FACT — corroborated across Bloomberg, CNBC TV18, NextFin, Goodman Macro; primary S&P DJI release not directly fetched]**
- **Watchlist relevance:** AAPL/MSFT/NVDA are the mega-cap growth names most exposed to growth/value split changes at the Dec 21 reconstitution. **[INFERENCE]** Next check: Dec 4 pro forma files.
- FTSE Russell style consultation (reconsidering the 50/50 growth/value split given mega-cap tech dominance) closes **Dec 11**. **[FACT, per Bloomberg via HeadlinesBriefing]**

### 3. Published parity-violation analysis (sweep)

- **Solvinc SPX box-spread scan, Nov 12, 2026** (CBOE delayed feed, 31,016 contracts): short-end implied box rate **3.86%**, 435-day **5.16%** vs ~5.39% first-tier IB margin — boxes cheaper than margin at the long end, **no negative-rate arbitrage**; naive scanner printed impossible −95.66%/+186% rates from stale quotes (measurement artifact, not money). **[FACT as a reported single-source measurement — blog, not a primary feed]**
- **Saxo Options Briefs, Nov 2–6:** put-call parity on Nov 18 SPX options returned 20.16 / 19.96 / 17.73 / 24.55, in line with VIX futures settlements — no violation, no roll. Stale now (early Nov). **[FACT, dated]**
- OptionsLab crypto PCP scan (Jul 2026): median edge negative after spread — crypto venues only, **not applicable to the watchlist**. **[FACT, noted and set aside]**

**Bottom line:** no box/parity signal for any watchlist name. Nothing actionable today; carry the **Dec 4 S&P DJI pro forma** and **Dec 11 FTSE Russell consultation close** as dated watch items.

---

## 7. Bonds & Rates desk (Desk 7 — consolidated deliverable)

**Status: desk ran clean. Module `rates_environment()` returned REAL_FRED_RATES, as-of Nov 27 (Friday close; Nov 30 Monday data not yet in FRED). All 10 core indicators refreshed from FRED pulls this session — the Nov 13 snapshot is superseded. New tally: 5 HIKE / 0 CUT / 5 NEUTRAL (was 5 / 1 / 4). Call UNCHANGED: 25bp hike on Dec 9 — now near-certain in markets, with the open question shifted from direction to the January path.**

*Module gap, flagged: `rates_desk` exposes only `rates_environment()` — it does **not** return the 10 core indicators (the consolidated doc's description overstates it). The indicator table below was built by pulling each FRED series through the module's own `fred_series_rows` helper, same transport. No Yahoo yields were substituted anywhere.*

### 1. Rates table (FRED, `rates_desk.rates_environment()`, pulled ~13:27 PT Nov 30)

| Read | Value | As-of |
|---|---|---|
| EFFR (fed funds effective) | 3.88% | Nov 27 |
| 2Y Treasury (DGS2) | 4.69% | Nov 27 |
| 10Y Treasury (DGS10) | 4.94% | Nov 27 |
| 2s10s slope | +25bp, UPWARD_SLOPING | Nov 27 |
| SOFR | 3.98% | Nov 27 |
| OBFR | 3.88% | Nov 27 |
| SOFR − EFFR funding spread | +10bp | Nov 27 |

**Direction of change (FACT, FRED):** vs the Nov 13 snapshot (2Y 4.88%, 10Y 5.15%, slope +27bp), both yields fell — 2Y −19bp, 10Y −21bp — and the curve flattened 2bp to +25bp. Funding is calm: SOFR sits 10bp over EFFR, OBFR equals EFFR — no funding stress. (FACT)

### 2. Core-indicator table (all pulls this session; FRED unless noted)

| Indicator | Trigger rule | Today's read | Signal | Broker POV |
|---|---|---|---|---|
| Core PCE (PCEPILFE, BEA via FRED) | HIKE if y/y > 2.5% or m/m > +0.25% | **Oct: y/y +3.26%, m/m +0.29%** (131.312 vs Sep 130.929, revised from 130.902; Oct 2025: 127.165). Released Nov 25. | **HIKE** | Anchor the discount rate to the higher regime. The target variable accelerated: Sep y/y revised to +3.14%, Oct +3.26% — the opposite of softening. Do not re-anchor on a soft CPI print; PCE is the decision variable. |
| Breakevens (T5YIE / T10YIE) | HIKE if > 2.75% | **2.16% / 2.15%** (Nov 27), down from 2.31% / 2.24% (Nov 12). | NEUTRAL | Anchored market expectations: no credibility crisis in the bond market. Room for 25bp, not a forced 50bp. Tripwire remains a break above 2.75%. |
| Michigan expectations (MICH, U-M) | HIKE if yr-ahead > 3.5% | **3.7% yr-ahead, Nov final** (U-M release Nov 20; prelim 4.3%, Oct 4.7%). FRED MICH still lags at Oct 4.7% — manual marker, as standing. | **HIKE** | Still fires, but only 20bp above the tripwire — the Nov 13 read (4.3%) overstated the pressure by 60bp. The credibility gap vs breakevens (3.7% vs 2.15%) narrowed sharply. A Dec 4 prelim below 3.5% flips this NEUTRAL. |
| Payrolls, 3-mo avg (PAYEMS, BLS) | HIKE if > +150k; CUT if < +50k | **3-mo avg +137k** (Aug +186k, Sep +60k, Oct +165k; levels 158,882 / 159,068 / 159,128 / 159,293). No new print — Nov jobs report lands Dec 4. | NEUTRAL | Rule as written: NEUTRAL. The +165k October print does not override the average. |
| Initial claims, 4-wk avg (ICSA, DOL) | CUT if > 300k; NEUTRAL < 250k | **196,000** (w/e Nov 21: 189k; prior three weeks 191k / 202k / 202k). | NEUTRAL | No action. Check every Thursday; a 4-wk average above 300k flips labor to CUT before payrolls confirm. |
| Job openings (JTSJOL, BLS) | HIKE if 3-mo change positive | **7,523k, Sep 2026** — unchanged; Oct JOLTS due Tue Dec 1, 10:00 ET (BLS schedule). | **HIKE** | Demand has not rolled over; rules out the "labor is cracking" case for a hold. |
| Real GDP (GDPC1, BEA) | HIKE if > 2.5% annualized | **Q3 +4.3% annualized** (second estimate, Nov 25; computed from FRED levels 24,665.201 vs Q2 24,408.011), revised up from the +3.37% first estimate. | **HIKE** | Above-trend growth removes the "restraint is biting" objection. Growth is the backdrop, not the trigger — the prints that can move the call before Dec 9 are claims, JOLTS, and the Dec 4 jobs report. |
| Housing starts (HOUST, Census) | CUT if −5% over 3 months | **1,309k, Oct** (Sep revised down to 1,191k from 1,221k). Jul→Oct **−4.4%**; Sep→Oct **+9.9% m/m**. | **NEUTRAL — flipped from CUT** | The CUT signal lapsed on the October bounce: the trailing 3-month change no longer meets the −5% rule as written. Report the flip plainly — the strongest counter-evidence to a hike has weakened, which is why the call is still 25bp but no longer has a CUT vote in the tally. |
| High-yield OAS (BAMLH0A0HYM2) | CUT if > 5.00%; NEUTRAL < 4.00% | **3.68%** (Nov 27), up from 3.20% (Nov 12); peaked 3.77% Nov 25–26. | NEUTRAL | No stress, but the +48bp move since Nov 12 is the one line to watch in this set. A break above 5.00% is the tripwire; a continued drift toward 4.00% would start pricing the Fed's tightening for it. |
| FOMC vote & guidance | HIKE if dissents favor tightening / language turns hawkish | Oct 28: held 3.75–4.00%, 10–2, Cook + Hammack for +25bp. **Nov 18 minutes: "almost all participants judged that… further action to raise the target range… would likely be appropriate"; "a couple" said >25bp could warrant consideration in December if inflation data were unfavorable; the hold itself was a "close call" for some.** (FACT — minutes text via Federal Reserve, corroborated by multiple reports.) | **HIKE — stronger than Nov 13** | Weight the minutes above the vote: 10–2 understated the division, and the Committee put a >25bp December move on the record. The Dec 8–9 meeting carries a Summary of Economic Projections — the dots, not just the decision, are the signal. |

**Tally: 5 HIKE (core PCE, Michigan, JOLTS, GDP, FOMC) / 0 CUT / 5 NEUTRAL (breakevens, payrolls, claims, housing, HY OAS).** The only change vs Nov 13 is housing starts CUT → NEUTRAL.

### 3. Market pricing vs the indicator read

**Kalshi, direct API pull this session (~13:30 PT Nov 30), Dec-2026 meeting (`KXFEDDECISION-26DEC`):** 25bp hike **$0.95** (bid 0.94 / ask 0.95, prev 0.94); more than 25bp **$0.03** (0.03/0.04, prev 0.03); hold **$0.02** (0.02/0.03, prev 0.04); cut 25bp $0.01; cut >25bp $0.01. Five lasts sum to $1.02 (2-cent over-round). **Total hike $0.98.** (FACT)

**Change vs Nov 13:** 25bp $0.88 → $0.95 (+7c); the >25bp tail $0.12 → $0.03 (−9c); hold $0.03 → $0.02. The size question the Nov 13 note left open is now settled in the market's mind: 25bp, not 50bp.

**CME FedWatch:** not directly readable (embedded app, no public text API). Secondhand reads dated Nov 30 converge at **~99.6–99.9% for a 25bp hike** (multiple sources). One older 88–90% read (Nov 29) is superseded. (INFERENCE from convergent secondhand reads; label the FedWatch figure secondhand, not direct.)

**Disagreements, named:** (1) Indicators vote direction, not size — no rule distinguishes 25bp from 50bp; markets now do, and they say 25bp. (2) **Gov. Waller is the one disconfirming voice:** Nov 10 London speech — "a 50-basis-point hike… should be considered at the December meeting" if October CPI ran hot (it did); Nov 18 CNBC interview — 50bp in December or an explicit signal of a January hike, to "shock people" out of accepting ~3% inflation. (FACT, multiple sources incl. direct quotes.) Waller is one of 12 votes; markets price his 50bp at ~3–5%. (3) **January is the live question:** Kalshi Jan-2027 meeting, pulled this session — 25bp hike $0.55, hold $0.41, >25bp $0.03, cuts $0.07 combined. Roughly a coin flip leaning to another hike — consistent with the ~61bp-over-three-meetings read reported Nov 18. (FACT)

### 4. Verdict — thesis / evidence / what would change it

**Thesis:** 25bp hike on Dec 9, target range to 4.00–4.25%. Direction is no longer a judgment call: the target variable (core PCE) accelerated to +3.26% y/y, the Committee's own minutes say "almost all" expect further hikes, and markets price the hike at $0.95–0.99. (INFERENCE from the FACTs above.)

**Evidence:** core PCE m/m +0.29% and y/y +3.26% (both triggers fire, and y/y rose from +3.14%); GDP second estimate +4.3%; Nov 18 minutes (close-call hold, >25bp on the record); Kalshi 25bp $0.95, FedWatch ~99.6%+ secondhand. Counter-evidence, fairly stated: Michigan fell to 3.7% (20bp above its tripwire); housing's CUT signal lapsed; breakevens fell to ~2.15%; HY OAS widened 48bp. None of it reaches a tripwire.

**What would change it:** (a) Nov jobs report Fri Dec 4, 8:30 ET — a sharp payrolls miss plus claims 4-wk avg spiking toward 300k; (b) Dec 4 Michigan prelim below 3.5% (flips that indicator NEUTRAL, though the tally would still favor hike); (c) Oct JOLTS Tue Dec 1 showing openings rolling over hard. November CPI lands **Dec 10, 8:30 ET (BLS schedule — confirmed on bls.gov, now FACT, no longer single-basis)** — after the decision, so it cannot change December; it frames January. Q3 GDP third estimate Dec 23.

**Calendar before the decision:** Oct JOLTS Dec 1; Nov jobs + Michigan prelim Dec 4; FOMC Dec 8–9 (decision Dec 9, 14:00 ET, with SEP/dots); Nov CPI Dec 10.

### 5. Graham lens (arithmetic, not opinion)

10Y at **4.94%** (Nov 27) vs 5.15% (Nov 13). At assumed perpetual growth g = 3.00%, Gordon multiple 1 ÷ (r − g): **51.55x** now vs 46.51x on Nov 13 — **+10.8% expansion**. Duration ≈ 8 puts the −21bp move at ≈ **+1.68%** on a 10-year position (approximation; ignores convexity). The margin of safety is thicker than Nov 13 on the rate side alone: an intrinsic-value estimate carried at the old 5.15% anchor understates value by ~11% on this sensitivity. Re-anchor to 4.94%. The defensive read stands: the bond side pays ~5% on a contractual claim, so equity risk must be compensated from price — a wider required discount, not a chase for yield. Earnings-yield vs bond-yield spread: UNVERIFIED (no S&P earnings yield from a primary source this session; no spread asserted).

---

## Run notes

- All seven desks reported. No desk FAILED. Provenance: the Dividend and Quant Lab agents' full texts arrived after the first write. The Quant Lab section was confirmed against its full text with no change needed (ledger rows #430–#445 verified on disk). The Dividend section was **corrected** after the full text arrived: the first version wrongly showed no SPY/QQQ ex-div in the window; the corrected §2 carries SPY Dec 18 and QQQ Dec 21 as scheduled dates (FACT per issuer schedules) with amounts UNVERIFIED, plus the NVDA count row, value lens, and method caveats. The synthesis item 3 was corrected the same way.
- Cross-desk consistency checked: Earnings desk and Premium desk agree — zero watchlist earnings Nov 30–Dec 14 (Nasdaq calendar + Yahoo + Nov 29 iv-inputs sweep). Premium desk and Parity desk agree — no parity violation; puts rich to calls is normal downside skew. Futures desk and Desk 7 agree — Dec 9 hike near-certain; oil's ~20% November drop is a disinflationary tailwind into the FOMC. Desk 7's Nov 13 snapshot is superseded by today's FRED pulls (as-of Nov 27); the desk7-core-indicators.md file itself was NOT rewritten in this run (research-only input; the section above is the refreshed deliverable).
- Watch items carried forward: tonight's 13:54 PT IV pull will fail closed to atm_iv=null (Nov 30 expiry dead, switch inert); Dec 1 JOLTS + Huang testimony; Dec 2 EIA petroleum + NVDA ex-div; Dec 3 claims + EIA gas; Dec 4 jobs + Michigan prelim + S&P DJI pro forma; Dec 9 FOMC; Dec 10 CPI + WASDE; Dec 11 FTSE Russell consultation close; Dec 21 S&P DJI reconstitution.
- No Risk of Ruin content. No trade authorization proposed. No git operations performed.
