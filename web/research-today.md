# Hedge-desk daily research — Wed 2026-12-02

**Run:** 13:30 PT, Wed Dec 2, 2026. Research and input only — no git, no PRs, no code changes. Watchlist: SPY, QQQ, AAPL, MSFT, NVDA, TSLA. Lens: value investor — mispricings, intrinsic-value gaps, margin of safety. Every material claim carries FACT / INFERENCE / SPECULATION / UNVERIFIED. Unverifiable = UNVERIFIED, never guessed.

**IV inputs:** `nightly/2026-12-01-iv-inputs.json`, `as_of` 2026-12-01T14:54:30-07:00 — FRESH, within the 26h guard (~22.6h old at run start). Realized vols and window flags in that file are STALE-labeled; today's IV levels are from Desk 3's labeled live Yahoo pull (~13:35 PT). See Desk 3.

**Market snapshot (FACT, Yahoo v8 chart, dated closes pulled this session):** Dec 2 closes — SPY $738.86 (−0.03% vs Dec 1 $739.05), QQQ $666.26 (−0.56% vs $670.01), AAPL $350.95 (−0.07% vs $351.19), MSFT $476.54 (+0.23% vs $475.46), NVDA $151.72 (−3.16% vs $156.67), TSLA $424.59 (+0.03% vs $424.46). S&P 500 $7,401.26 (−0.04% vs Dec 1 $7,404.20). All % recomputed from the two closes named. NVDA is the day's mover, down 3.16% on its ex-dividend day; everything else is within ±0.6%.

## Synthesis — the 5 most decision-relevant items

1. **Hormuz mine strikes are the live catalyst — but the toll is UNVERIFIED as to occurrence.** [FACT] Iran's navy claims tankers struck sea mines in the Strait of Hormuz Dec 1–2 (five claimed in total); no vessel name, flag, or owner has been named, no independent maritime agency has confirmed a mine was involved, and a US official called the earlier claims false. WTI Jan-27 settled Tue at $86.41 (+4.87% vs Mon $82.40), Brent Feb-27 $94.79; Wed morning added ~+1%, then faded after a bearish EIA build (+3.288M bbl vs +0.363M expected; US output a record 14.088M bpd). Both curves in backwardation (WTI Feb −$1.15, Brent Mar −$2.70) — prompt fear, not structural shortage; IEA still frames a 2M bpd Q4 surplus. [Desk 5]
2. **Desk 7: tally unchanged (5/0/5, 25bp Dec 9) — but the market repriced the path, not the meeting.** [FACT] 10Y broke back above 5.00% (+13bp to 5.06%, Dec 1 FRED); HY OAS reversed −26bp off its Nov 25–26 peak to 3.51%; Kalshi's January 25bp hike jumped $0.55 → **$0.65** (+10c, internally consistent — prev fields match Dec 1's lasts exactly). December 25bp $0.94, >25bp tail $0.05; FedWatch secondhand ~88–91.5% for 25bp (down from Dec 1's ~92–96%), with the 50bp tail fatter there (~9–12%) than on Kalshi. January is now a 2-in-3 hike, not a coin flip. [Desk 7]
3. **Premium: no clean IV-vs-realized verdict on any name today — and the Dec 4 "clean read" needs its qualifier.** [FACT] Front-week straddle IV sits below jump-inflated trailing 20d realized everywhere (SPY ~12.5% vs 32.9%, QQQ ~21.5% vs 49.1%, TSLA ~45.6% vs 78.3%), but AAPL/MSFT/NVDA are WINDOW-CONTINGENT (46.8% / 39.7% / 59.0%). A Dec 4 IV hump sits on all six names (payrolls + Michigan) and a Dec 9 uptick on the single names (FOMC). **Correction carried from Dec 1:** the max shares in the Dec 1 file (SPY 27.2%, QQQ 26.4%) are **Nov 23's**, not Nov 5's — Dec 4 is only a **partial** clean read for SPY/QQQ/TSLA (Nov 5 drops out on the Dec 3 pull, but Nov 23 and Nov 20 stay in-window until ~Dec 22). Only AAPL/MSFT go clean on the Dec 3 pull / Dec 4 run. The brief-publish job must not carry "Dec 4 first clean read for SPY/QQQ/TSLA" without the partial qualifier. IV rank is UNVERIFIED (no free IV-history source). [Desk 3]
4. **NVDA goes ex-dividend today — $0.25, flat, a non-event; the real NVDA item is tomorrow.** [FACT] NVDA ex-div Wed Dec 2, $0.25, third straight quarter at that rate, payable Dec 23; 0.66% forward yield, ~9% of Q3 GAAP EPS — immaterial to margin of safety; buybacks ($28.1B returned in Q3 FY27) remain the cash-return story. Shares fell 3.16% today to $151.72. Huang's public Senate Banking hearing is Thu Dec 3, 10am (reported/scheduled; confirmation UNVERIFIED). The BIS export-control halt (Nvidia told Dell/Supermicro to halt AI-server shipments to four SE-Asia markets) is still unconfirmed by any of the three companies. [Desks 2, 5]
5. **Quant lab: 32 new candidates (#470–501), run max 60, none TEST/INTEGRATE.** [FACT] Run top is a three-way tie at 60, and all three are about the same failure mode: #470 Zhang — exact finite superhedging on conditional return supports (superhedging capital cut 24.83–58.33bp on SPY/QQQ/IWM puts — Desk 6 deterministic-bound lane); #471 Chen/Pu — replay Top-20 Carhart alpha 75.1% vs real-time 18.9%, 47–83% of it lookahead bias; #472 Wang — LLM agents around earnings, no agent beat simple bets on a look-ahead-free benchmark. Leakage quantification is now a two-paper pattern this week (#471 + #474). Builds 1→2→3 still await one consolidated green-light. [Desk 4]

**Cross-desk notes (synthesis, not stapling):** Desk 1 and Desk 3 agree there are no watchlist earnings in any expiry window — but they disagree by one day on MSFT's next report (Desk 1: Jan 26 via TipRanks/TradingView/Trefis vs MarketBeat Jan 27; Desk 3: Jan 27 via Yahoo calendarEvents) — carry as Jan 26–27, exact day UNVERIFIED. Desk 2's SPY Dec 18 ex-date falls on monthly options expiry — holders of Dec ITM calls must exercise by Thu Dec 17 to capture the distribution; flag stands for Desk 3. Desk 7's January repricing and Desk 3's Dec 9 IV uptick agree: the FOMC is priced as a hiking path, not a one-off. WTI Tue settle basis note: the Dec 1 package carried $86.21; Desk 5's Reuters-timed Tue settle is $86.41 (+4.87% vs Mon $82.40) — a $0.20 discrepancy, carry $86.41 as the settle and do not blend the two. The Dec 4 read's four-field commitment (W48 §4) still stands for tomorrow's run; no LOO-RV turnover flag rides this package. Desk 5's oil spike has no Desk 7 read-through today (no oil print in the indicator set); a sustained crude rise would feed core PCE with a lag (INFERENCE, not in today's tally).

---

## 1. Earnings Event desk

**Verdict: No watchlist earnings in the next 2 weeks — nothing material.**

**Window:** Wed Dec 2 – Wed Dec 16, 2026. Nasdaq earnings calendar API returned live rows on all 11 dates checked — 239 rows total — and **zero watchlist symbols on any of them**. [FACT — Nasdaq earnings calendar API, live pull Wed 2026-12-02 ~13:30 PT] SPY and QQQ are ETFs and report no earnings. No options-implied expected move or historical earnings-day move is computable — none exists inside the window; both are not applicable, not estimated.

### Next report per watchlist name (all outside the window; all estimates, not company-confirmed)

| Symbol | Next report | Timing | Consensus EPS | Note |
|---|---|---|---|---|
| MSFT | Jan 26–27, 2027 | After close (est.) | $4.87 | **Date disagreement persists:** TipRanks / TradingView / Trefis say Jan 26; MarketBeat says Jan 27; Yahoo calendarEvents (Desk 3) says Jan 27. Exact day UNVERIFIED. |
| AAPL | Jan 28, 2027 | After close (est.) | $2.91–2.94 | Consensus narrowed to Jan 28 since Nov 27 (was Jan 27–Feb 4); TradingView / arincen still show Feb 4 |
| TSLA | Jan 27, 2027 | After close (est.) | $0.51–0.52 | Estimators converged on Jan 27 (Zacks, MarketBeat, YCharts); range was Jan 26–Feb 3 on Nov 27 |
| NVDA | Feb 24, 2027 | After close (est.) | $2.87–2.88; revenue ~$130.8B | Feb 23 outlier (gngresearch, EPS $2.94); revenue consensus sits at the top of the $130B ±3% guide |

All four dates are **UNVERIFIED** as company-confirmed dates — no 8-K / IR notice confirms any of them. [INFERENCE from estimator agreement/disagreement]

### Last watchlist print (context)

NVDA Q3 FY2027, Tue Nov 17 after close — revenue $115.84B vs ~$109.28B expected; EPS $2.68 vs ~$2.49 expected; $130B Q4 guide (±3%). Shares fell 2.89% the next session ($155.46 → $150.96). [FACT — carried from prior verified runs] Governance since: Huang reinstated as President/CEO Nov 23; Huang testified Dec 1. [FACT — standing brief; not re-verified at source this run] No statement teardown this run: no watchlist release exists in the window to read.

### Adjacent (outside watchlist, in window — verified at the Nasdaq feed this run)

| Date | Symbol | Timing | Consensus EPS (Nasdaq feed) | Note |
|---|---|---|---|---|
| Wed Dec 2 (today) | CRM | After close | $2.41 (13 est.; last yr $2.66 — forecast *below* last year) | Enterprise software / AI spend |
| Wed Dec 2 (today) | SNOW | After close | ($0.32) (11 est.; last yr ($0.84)) | Data/AI spend |
| Wed Dec 9 | AVGO | After close | $3.45 (10 est.; last yr $1.61) | The week's anchor print; basis conflict with MarketBeat/TipRanks ($3.83) unresolved — see Nov 27 package |
| Wed Dec 9 | ADBE | After close | $5.11 (12 est.; last yr $4.55) | Same evening as AVGO; same basis conflict ($6.33 elsewhere) |

**What would change it:** a watchlist company confirming (8-K / IR notice) or advancing a report date into Dec 2–16, or a Nasdaq calendar update adding a watchlist symbol to any date in the window. The late-January cluster (MSFT / AAPL / TSLA) enters the 2-week window around Jan 12–13, 2027.

**Sources:** Nasdaq earnings calendar API (`https://api.nasdaq.com/api/calendar/earnings?date=YYYY-MM-DD`, all 11 dates Dec 2–16). Next-date estimates (search, 2026-12-02): MSFT — tipranks.com, tradingview.com, marketbeat.com, trefis.com; AAPL — longbridge.com, namainsights.com, findealsolutions.com (EDGAR-based), earningshub.com, trendspider.com, kalshi.com; TSLA — zacks.com, marketbeat.com, ycharts.com; NVDA — tipranks.com, en.arincen.com, quanteia.com, gate.com, gngresearch.com.

---

## 2. Dividend Opportunity desk

### Headline
**NVDA goes ex-dividend TODAY (Dec 2, 2026) — $0.25, unchanged, third straight quarter at that rate. It is the only watchlist ex-date this week.** The next two are the December ETF distributions: **SPY Dec 18** and **QQQ Dec 21** — both dates issuer-scheduled, amounts not yet declared. AAPL and MSFT are between quarters (last ex-divs Nov 12 / Nov 19); their next ex-dates fall in Feb 2027. TSLA pays no dividend. **No increase, cut, or special dividend was announced anywhere on the watchlist this week.**

### Upcoming ex-dividend dates — next 4 weeks

| Ticker | Ex-date | Record | Payable | Amount | Change flag | Forward yield* |
|---|---|---|---|---|---|---|
| **NVDA** | **Wed Dec 2, 2026 (TODAY)** | Dec 2, 2026 | Dec 23, 2026 | $0.25/qtr | **UNCHANGED** — 3rd straight qtr at $0.25 | 0.66% |
| **SPY** | Fri Dec 18, 2026 | Dec 18, 2026 | Jan 29, 2027 | **UNVERIFIED — not yet declared** (ref: Dec 2025 $1.993; Sep 2026 $1.889) | n/a — ETF distribution, no raise/cut concept | ~1.03% TTM |
| **QQQ** | Mon Dec 21, 2026 | Dec 21, 2026 | Jan 11, 2027 | **UNVERIFIED — not yet declared** (ref: Sep 2026 $0.751) | n/a — ETF distribution | ~0.46% TTM |

\* Yields computed from Yahoo Finance v8 chart Dec 2, 2026 closes pulled this session: NVDA $151.72, SPY $738.86, QQQ $666.26. NVDA $1.00 annualized / $151.72 = 0.66% — corroborated by Seeking Alpha's 0.64% at the Nov 17 close of $155.46.

### Nothing in the next 4 weeks

| Ticker | Last ex-date | Last amount | Next expected | Status |
|---|---|---|---|---|
| AAPL | Nov 12, 2026 | $0.27 (paid Nov 16) | ~Feb 11, 2027 (est., ~91-day rhythm; not declared) | Between quarters — nothing imminent |
| MSFT | Nov 19, 2026 | $0.98 (payable Dec 10, 2026) | ~Feb 2027 (not declared) | Between quarters — nothing imminent |
| TSLA | — | — | — | Pays no dividend (FACT — Yahoo v8 chart, 1-yr range, zero dividend events) |

### NVDA — the item that matters this week
- **FACT:** NVIDIA declared a $0.25 quarterly dividend on Nov 17, 2026 (Q3 fiscal 2027 results release); ex-div Dec 2, 2026; payable Dec 23, 2026 to holders of record Dec 2, 2026. Corroborated three ways: NVIDIA Newsroom release, Nasdaq dividends calendar (announcement Nov 17, ex Dec 2, pay Dec 23, indicated annual $1.00), Yahoo Finance dividend events ($0.25 ex Jun 4 and Sep 10, 2026).
- **FACT:** $0.25 is **unchanged** — Seeking Alpha: "in line with previous… now announced a dividend of $0.25 for three consecutive quarters." No increase, no cut.
- **FACT:** The last NVDA increase was the 25× raise announced May 20, 2026 (approved May 18, 2026, per Form 10-Q): $0.01 → $0.25/qtr. Prior rate had been held flat at $0.01 through all of 2025.
- **Consecutive-increase count (per ~/workspace/hedge-desk-research/dividend-count-standard.md): 1 year.** The standard counts consecutive calendar years with an announced increase, and a no-increase year breaks the streak — 2025 had no announced increase, so the streak reset at the May 2026 raise. (A third-party page's "0.1% average annual raise over 3 years" framing is consistent with a broken streak; do not carry a multi-year NVDA streak.)
- **INFERENCE (value lens):** At 0.66% forward yield and ~9% of GAAP diluted EPS ($2.70, Q3 FY27), the dividend is immaterial to NVDA's margin of safety — buybacks ($28.1B returned in Q3 FY27 incl. dividends; +$150B authorization in Sep 2026) remain the cash-return story. The ex-div itself is a non-event for the thesis; the Dec 2 timing matters only for premium-desk handling of NVDA options expiring around it.
- **What would change it:** A Q4 FY27 (Feb 2027) declaration above $0.25 would start year 2 of the streak; a cut (none signalled) would break it.

### SPY / QQQ — December distributions (dates locked, amounts open)
- **FACT (SPY):** State Street's published 2026 distribution schedule: ex/record Fri Dec 18, 2026, payable Fri Jan 29, 2027. Corroborated by Nasdaq calendar query for Dec 18 (no conflicting SPY row) and multiple schedule copies. Amount **UNVERIFIED** — declared close to the ex-date; last December paid $1.993 (ex Dec 19, 2025) and Sep 2026 paid $1.889. TTM paid $7.58 → ~1.03% at today's close.
- **FACT (SPY):** Every 2026 SPY ex-date falls on a monthly options-expiration day — Dec 18 is also Dec monthly expiry. **INFERENCE:** holders of Dec ITM calls must exercise by Thu Dec 17 to capture the distribution; flag to the Premium desk.
- **WATCH ITEM (SPY):** State Street's schedule also lists a *potential* excise distribution with ex-date Thu Dec 31, 2026, payable Jan 29, 2027 — **SPECULATION** whether it occurs; verify against State Street before the Dec 31 date.
- **FACT (QQQ):** Invesco has scheduled QQQ's next ex-date Mon Dec 21, 2026, pay Mon Jan 11, 2027; amount not declared as of Nov 13, 2026 (per Invesco distribution history). Pattern fits: every regular QQQ ex-date falls on the Monday after the third Friday. TTM paid $3.09 → ~0.46% at today's close.
- **What would change it:** SPY amount declared ~Dec 17–18; QQQ amount declared ~Dec 18–21. A Dec distribution materially above/below last December's ($1.99 / $0.79) would shift TTM yield, not the thesis — these are pass-through distributions, not board signals.

### AAPL / MSFT — quiet, counts confirmed
- **FACT (AAPL):** Last ex-div Nov 12, 2026, $0.27, paid Nov 16. Last raise announced Apr 30, 2026: $0.26 → $0.27 (+3.85%), first paid May 14, 2026. No raise/cut/special since. Next ex-date ~Feb 11, 2027 is an **estimate** (91-day rhythm), not a declaration — **UNVERIFIED** as a date.
- **Consecutive-increase count (AAPL): 14 years** per the desk standard (announced increases in calendar years 2013–2026; May 2026 raise is the latest). **Caveat, stated plainly:** third-party counts range 12–15 by methodology — 12 counts complete calendar years only, 15 counts the 2012 initiation year as year 1. 14 (MarketBeat) matches the standard's announcement-year definition; do not drift to 12 or 15 without re-reading the standard.
- **FACT (MSFT): 24 consecutive annual increases** per the desk standard (anchored 2026-10-05; includes the Sep 15, 2026 board raise to $0.98/qtr). Last ex-div Nov 19, 2026 at the new $0.98 rate; payable Dec 10, 2026. No raise announced in the current quarter — the next raise, if any, is typically announced in September 2027, which would make the count 25. No drift: still 24 as of this package.
- **Yields (FACT, computed this session off Yahoo Dec 2 closes):** AAPL $1.08 annualized / $350.95 = 0.31%; MSFT $3.92 / $476.54 = 0.82%. Both corroborated by independent yield pages (0.30–0.31% AAPL; MSFT ~0.82%).
- **INFERENCE (value lens):** Neither name's dividend moves the margin-of-safety math — AAPL's 0.31% and MSFT's 0.82% are token yields; the signal value is streak durability (MSFT 24 yrs, AAPL 14 yrs), which supports payout reliability, not valuation.

### Verdict
**No dividend action this week.** NVDA's ex-div today is a hold-at-$0.25 non-event; the two December ETF distributions are date-certain but amount-unknown; AAPL/MSFT are quiet until February. **What would change it:** (1) SPY/QQQ December amounts declared Dec 17–21 — a large deviation from last December would be noted, not chased; (2) any AAPL/MSFT February declaration deviating from $0.27 / $0.98; (3) confirmation or denial of the SPY Dec 31 excise distribution.

### Sources (pulled/checked this session, Dec 2, 2026)
- Nasdaq dividends calendar API (`api.nasdaq.com/api/calendar/dividends?date=2026-12-02` etc.) — NVDA row: ex Dec 2, 2026, $0.25, pay Dec 23, 2026, announced Nov 17, 2026; no watchlist rows on Dec 3/4/11/18/21/22/30 queries.
- Yahoo Finance v8 chart (`query1.finance.yahoo.com/v8/finance/chart/{ticker}?range=1y&events=div`, UA-only) — full 2026 dividend histories for AAPL/MSFT/NVDA/SPY/QQQ; zero events for TSLA; Dec 2 close prices above.
- NVIDIA Newsroom, "NVIDIA Announces Financial Results for Third Quarter Fiscal 2027" (Nov 17, 2026) — https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027
- Seeking Alpha, "Nvidia declares $0.25 dividend" — https://seekingalpha.com/news/4674010-nvidia-declares-025-dividend
- State Street 2026 SPY distribution schedule via ETFap — https://www.etfap.com/articles/early-assignment-options-when-it-happens-how-to-avoid-it ; corroborated at https://www.dividendvision.com/dividends/spy-dividend-calendar
- Invesco QQQ distribution schedule via Financial Regulation Courses — https://www.financialregulationcourses.com/articles/exchange-traded-funds/qqq-ex-dividend-date
- AAPL streak/raise: MarketBeat (14 yrs) — https://www.marketbeat.com/stocks/NASDAQ/AAPL/dividend/ ; raise detail https://businessquant.com/stocks/aapl/dividends/
- MSFT count: ~/workspace/hedge-desk-research/dividend-count-standard.md (standing anchor: 24, incl. Sep 15, 2026 raise to $0.98).

---
## 3. Overnight Premium desk (IV)

**IV-inputs file (STALE-labeled, inside guard):** `~/workspace/hedge-desk-research/nightly/2026-12-01-iv-inputs.json`, `as_of` **2026-12-01T14:54:30-07:00** — ~22.6h old at 13:30 PT Dec 2, inside the 26h guard. Realized-vol window in that file: **Nov 2–30**. Yesterday's ATM IVs are stale by construction; today's levels below are from the labeled live pull. **(FACT, source: file on disk)**

**Live Yahoo pull (LIVE, labeled):** pulled ~13:35 PT Dec 2, 2026 (post-close; Dec 2 weekly expiry dead at 16:00 ET, rolled to nearest live expiry per the pull-switch). Cookie+crumb handshake, `User-Agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)`. Prices are Dec 2 closes. **(FACT, source: Yahoo v7 options, query2, pulled this session)**

### IV table — live ATM IV by expiry

| Symbol | Close | Dec 3 DTE 1 | Dec 4 DTE 2 | Dec 7 DTE 5 | Dec 9 DTE 7 | Realized 20d* | Max 1-day var share* | Verdict |
|---|---|---|---|---|---|---|---|---|
| SPY | 738.86 | 10.5% | 12.5% | 11.3% | — | 32.9% | 27.2% | IV ≪ realized — jump-contaminated, not a clean cheap-vol read |
| QQQ | 666.26 | 18.2% | 21.5% | 18.6% | — | 49.1% | 26.4% | IV ≪ realized — jump-contaminated, not a clean cheap-vol read |
| AAPL | 350.95 | — | 21.5% | 18.4% | 21.7% | 28.0% | 46.8% | **WINDOW-CONTINGENT** |
| MSFT | 476.54 | — | 31.4% | 28.3% | 33.4% | 38.3% | 39.7% | **WINDOW-CONTINGENT** |
| NVDA | 151.72 | — | 67.9% | 56.6% | 59.3% | 131.1% | 59.0% | **WINDOW-CONTINGENT** |
| TSLA | 424.59 | — | 45.6% | 39.3% | 45.0% | 78.3% | 29.7% | IV ≪ realized — borderline window (29.7%, just under 30% tripwire) |

\* Realized 20d, max single-day variance share, and contingency flags from the Dec 1 iv-inputs file (window Nov 2–30), **STALE-labeled**. Yesterday's file ATM IVs (Dec 2 expiry, DTE 1, also stale): AAPL 17.2%, MSFT 28.7%, NVDA 57.3%, TSLA 31.8%; SPY/QQQ were NULL (expiry-day guard, failed closed). Do not compare yesterday's DTE-1 prints to today's DTE-2 prints as a day-over-day move — different tenors. **(FACT)**

### Term structure
- **Front hump at Dec 4 for all six names** (Dec 4 IV > Dec 7 IV everywhere). **(FACT)** The Dec 4 prints are payrolls + Michigan prelim (Dec 4). **(INFERENCE)** The hump is a macro-event premium, not an earnings hump — no watchlist earnings fall inside any of these windows (see below).
- **Dec 9 uptick for single names** (Dec 9 IV > Dec 7 IV: AAPL 21.7% vs 18.4%, MSFT 33.4% vs 28.3%, NVDA 59.3% vs 56.6%, TSLA 45.0% vs 39.3%). **(FACT)** Dec 9 is the FOMC decision date (Desk 7 call: 25bp hike). **(INFERENCE)** The Dec 9 premium is consistent with the FOMC event being priced in; SPY/QQQ Dec 9 not pulled (daily expiries — Dec 9 is a Wednesday, chain exists but was outside the 3-expiry pull).
- **Sanity checks pass:** all IVs positive and finite; front > back only where an event (Dec 4 macro, Dec 9 FOMC) sits in front; no inverted term structure without cause. **(FACT)**

### Elevated-IV flags
- **NVDA 57–68%** — highest absolute IV on the watchlist, but vs its own jump-inflated realized 131.1% it is *below* realized; verdict is **WINDOW-CONTINGENT** (Nov 23 drives 59.0% of 20-day variance; contingent until ~Dec 22). Elevated level is expected, not "rich" — it prices the post-reinstatement governance overhang, not an earnings binary. **(FACT + INFERENCE)**
- **TSLA 39–46%** — elevated in absolute terms; realized 78.3% is Nov 5-driven (29.7% share, just under the tripwire — treat as borderline, not clean). **(FACT)**
- **SPY 10.5–12.5% / QQQ 18–21.5%** — low absolute IV; the gap to realized (32.9% / 49.1%) is a Nov 5 jump artifact, not evidence premium sellers are being paid — the jump is still inside the window. **(INFERENCE)**
- **IV rank: UNVERIFIED.** No free IV-history source is available to this desk, so IV rank / IV percentile cannot be computed — flagged rather than guessed. **(UNVERIFIED)**

### Earnings inside the window — none
Next earnings per Yahoo calendarEvents, pulled today: AAPL **Jan 28, 2027**, MSFT **Jan 27, 2027**, TSLA **Jan 27, 2027**, NVDA **Feb 24, 2027** (SPY/QQQ are ETFs — no earnings). **(FACT, source: Yahoo v10 quoteSummary calendarEvents, Dec 2)** No binary-event premium warning: **no watchlist name has earnings inside any expiry in the table — premium into a binary event is not a factor this week.** The Dec 4 and Dec 9 humps are macro (payrolls/Michigan; FOMC), not earnings. (Note the MSFT one-day disagreement with Desk 1 — Jan 26 vs Jan 27 — carried in §1.)

### Stale-jump screen — what changes and when
- **AAPL / MSFT (WINDOW-CONTINGENT):** Nov 4 up-day drives 46.8% / 39.7% of variance. No clean IV-vs-realized verdict until the Dec 3 pull (Nov 4 drops out) — first clean read is the **Dec 4 run**. **(FACT + INFERENCE)**
- **NVDA (WINDOW-CONTINGENT):** Nov 23 drives 59.0%; contingent until ~Dec 22. **(FACT)**
- **SPY / QQQ / TSLA (not contingent, but jump-flavored):** Nov 5 stays in the 20-day window through the Dec 2 pull and drops out on the **Dec 3 pull**. **Correction carried from Dec 1 (synthesis, binding):** the max shares in the Dec 1 file — SPY 27.2%, QQQ 26.4% — are **Nov 23's**, not Nov 5's (Nov 5: SPY 26.2%, QQQ 25.9%; verified Nov 29 by Yahoo v8 recomputation). Dec 4 is therefore only a **partial** clean read for SPY/QQQ/TSLA: Nov 5 drops out, but Nov 23 (~26–27%) and Nov 20 (~18–20%) stay in-window until ~Dec 22. Only AAPL/MSFT go clean on the Dec 3 pull / Dec 4 run. TSLA at 29.7% is one bad day from tripping the screen. **(FACT)**
- **What would change the verdicts:** the Dec 3 pull (clean window for AAPL/MSFT; partial for SPY/QQQ/TSLA), Dec 4 realized prints, and an IV-history source (would turn IV rank from UNVERIFIED to measurable).

### Parity / Greeks notes
- No parity violation detected in the ATM prints used (call/put IVs averaged at the same strike; both sides quoted with live bid/ask — degenerate-quote guard passed on all six). A full box-parity test across the chain was not run — not claimed. **(FACT)**
- Greeks intuition: short-gamma risk peaks into Friday Dec 4 (macro prints) and Tuesday Dec 9 (FOMC) — theta rent is cheapest in the Dec 7 trough between the two events; long vega into Dec 4/Dec 9 is paying for known, dated events, not mispricing. **(INFERENCE)**

### Sources
- `~/workspace/hedge-desk-research/nightly/2026-12-01-iv-inputs.json` (`as_of` 2026-12-01T14:54:30-07:00)
- Yahoo Finance v7 options chains, query2, cookie+crumb, pulled ~13:35 PT Dec 2, 2026 (live, labeled above)
- Yahoo Finance v10 quoteSummary calendarEvents, pulled Dec 2, 2026
- Technique: `~/workspace/custom-skills/local-cfa-financial-analysis/references/derivatives_options.md` (Greeks intuition, term structure, parity-first, IV sanity checks)

**Desk status: DELIVERED.** No desk failure. One UNVERIFIED item: IV rank / IV percentile (no free IV-history source).

---

## 4. Open Quant/AI Model Lab

**Sweep coverage (FACT, as of 13:30 PT Dec 2):** Dec 2 q-fin listing read at source (14 new + 11 cross-lists); Dec 1 listing fully covered (40 entries); SSRN/search leg via Quant Letter Week-4 + two SSRN searches. The arXiv `submittedDate` range query again missed 5 Dec-2 items and 10 of 14 Nov-30 items — the listing page remains the coverage control, as in prior runs. GitHub leg skipped per the run brief's ban — code links noted, NOT verified. All 32 candidates scored with the repo module (`hedge_desk.research_intelligence.assess_source`), never hand-scored. **Ledger append confirmed:** rows #470–#501 added to `quant-lab-ledger.md` (500 rows total; TEST 8 / WATCH 274 / INTEGRATE 12 / ARCHIVE 206), plus a Dec 2 Jidoka-log entry. No TEST/INTEGRATE movement; run max 60.

### New candidates — WATCH (22)

| # | Candidate | Score | Why it matters |
|---|---|---|---|
| 470 | Zhang — exact finite superhedging on conditional return supports (arXiv:2612.01659) | 60 | First ledgered superhedge result on watchlist ETFs: conditional ranges cut superhedging capital 24.83bp (bounded shorts) / 58.33bp (no shorts) on 361 near-ATM SPY/QQQ/IWM puts. Desk 6 deterministic-bound lane. |
| 471 | Chen/Pu — Real Time vs Replay: lookahead bias in AI predictions (SSRN 7728739) | 60 | Replay Top-20 Carhart alpha 75.1% vs real-time 18.9%; 47–83% of the advantage is lookahead bias. Direct quantification of the failure Build 1 exists to prevent. |
| 472 | Wang — LLM agents around earnings, only memorized edge (arXiv:2611.22177) | 60 | Look-ahead-free benchmark, 598 earnings + 409 bad-news drops, 5 models: no agent beat the simple bets; GPT called 59.2% pre-cutoff vs 53.3% after. Blind-after-cutoff design to copy for any LLM-agent test. |
| 473 | Zhang — pre-registered TA-premises test (arXiv:2612.02302) | 57 | Nothing supported across Fibonacci/channels/ribbons/oscillators/232-cell grid/HMM; one premise passed 9 discovery gates then lost 22bp/session in validation. Build 1 methodology reference. |
| 474 | Cakici/Zaremba — Value of Seeing the Test Sample (SSRN 7753459) | 57 | Seeing the test sample nearly doubles Sharpe ratios across 36 markets, 8 models. Second independent leakage quantification this run (with #471). |
| 475 | Barendse/Cheng — Sharpe Ratio Inference after ML (arXiv:2611.29747) | 57 | Debiased Sharpe estimator accounting for signal-estimation error. Applies to every desk Sharpe claim — including Build 3's TSMOM reads. |
| 476 | Chen et al — Discount Rate News in Earnings Announcements (SSRN 7727559) | 51 | Earnings-day moves are half discount-rate news, half cash-flow news, scaling with duration. Desk 1 + Desk 7 joint relevance. (Finding per ml-quant secondary summary; SSRN abstract page not opened — UNVERIFIED at source level.) |
| 477 | Tao et al — Linguistic Passiveness in Earnings Calls (arXiv:2610.19087) | 51 | Passive-voice share in call Q&A, 105,642 US calls: 4.38%→2.74% announcement-day return across quintiles (positive-surprise firms), fully reversing over the quarter. |
| 478 | Zhang — Crypto ETF options flow weekend null (arXiv:2612.02319) | 48 | Pre-specified null + OSF-frozen forward test; direction right 50%. Crypto subject, but the frozen-forward design is what the premium desk should copy for flow tests. |
| 479 | Scheuch/Voigt — The construction premium (arXiv:2612.01559) | 48 | 23,040 specs × 170 characteristics: top-construction factors earn +3.5%/yr CAPM alpha OOS, absorbed by trading costs. Pairs with #453 (benchmark audit). |
| 480 | Ferreira et al — Nominal earnings surprise anchoring (SSRN 7676359) | 48 | Returns respond more to the same % surprise when earnings are larger in cents. Desk 1 should check its surprise definition for the cents-vs-percent split. (Secondary summary; abstract page not opened.) |
| 481 | Ortiz/Rodrigo — FOMC Deliberation and Growth-at-Risk (arXiv:2611.34423) | 48 | Minutes disagreement (not the vote) cuts growth-quantile OOS loss 4–6%. Desk 7 adjacent. |
| 482 | Quaini — Orthogonal inference for ML forecasts (arXiv:2611.33187) | 48 | Locally-robust scores for forecast comparison under objective mismatch — the test that decides whether one desk model actually beats another. |
| 483 | Wang et al — Report2Alpha-Bench (arXiv:2611.27635) | 48 | LLM research-agent benchmark with a real 2024–25 OOS holdout. Evaluation template for any desk agent trial. |
| 484 | Liu/Zheng — Candlestick charts suffice (arXiv:2611.30584) | 47 | IREF-published negative result: charts alone beat most manual technical indicators (3.36M Chinese A-share samples). |
| 485–491 | End-to-end portfolio gradient starvation (45); Nakajima smile transport (45); Liu vol-of-vol square-root law (45); Deep/Rachev critical transaction cost, code link stated (45); Demiroglu causal-estimator spillover bias, code link stated (45); Rice spurious MI in large markets (45); Fin-RSI LLM-agent library (45) | 45 | All band-floor WATCH; methodology references only. |

### New candidates — ARCHIVE (10, band discipline)
#492 CFTC 16.03 settlement observability (42); #493 NAS-LSTM forecasting (42); #494 portfolio fourth moments (42); #495 Lee diagnostic expectations, SSRN 7706139 (42); #496 Ran data capital, SSRN 7680002 (42); #497 FToken return prediction (42); #498 AI disclosure paradox (39); #499 mean-field hedging games (36); #500/#501 rough Heston/CIR pathwise non-uniqueness, companions (36).

### Updates to logged items
- **#328 (Ranco PINC) — MOVEMENT:** v1→v2 (updated 2026-11-30, submitted to *Results in Physics*). Stays WATCH.
- **Core re-checks, no movement:** #4 (v1), #9 (v2), #13 (v1), #14 (v3), #15 (v1), #20 (v2), #21 (v3, ICAIF'26), #25 (v4, 2026-11-10), #30 (v3), #31 (v3), #257 (v2), #418 (v1). Replacements in-window: zero (28 `lastUpdatedDate` entries, all v1).
- **Triage exclusions (no rows):** Dec-2 — blood donations, production networks, VASP quantum, provincial lines, resource adequacy III/IV, GenAI effort opacity, death-rate gap, China higher ed, AI capability lead, defense war model; Dec-1 recovered — network impedance, entrepreneurship, AI-adoption labor, resource adequacy I/II, AI-query emissions, data/inequality, wage-Phillips ABM. All out of scope.
- **Already ledgered, not re-reported:** Clark #338, Lu #426, Eksi/Roy #427, Backhaus #351, Boucher WP7, "Huge If True," #339 Sanderink epistemic (= Quant Letter's "Epistemic Uncertainty" item), #356 DRL delta-vega hedging, #361 news embeddings, #362 GIDF, #372 dividend review, #343 MaxVar.

### Evidence labels
All candidate findings above are **UNVERIFIED** beyond the abstract (or secondary summary where noted) — source-reported, full papers not read, no code/license verified (GitHub leg banned). Every score is the module's output, not a hand score. No numbers were invented; nothing in this section authorizes a trade or touches Risk of Ruin.

---
## 5. Weather / War / Logistics Futures Events

**Bottom line:** The fresh story is Hormuz, not inventories. Oil jumped ~+4.8% Tue Dec 1 on Strait of Hormuz shipping attacks, added ~+1% Wed morning, then faded after a bearish EIA build. The curve is pricing a persistent-but-not-catastrophic disruption premium, against a fundamental backdrop that is still surplus. No fresh USDA release today; next WASDE is Dec 10.

### 1. FRESH CATALYST — Strait of Hormuz mine strikes (Dec 1–2) — FACT (Iranian claims, NOT independently confirmed)

- **FACT:** Iran's navy said a tanker caught fire early Wed Dec 2 after striking a sea mine in the eastern Strait of Hormuz, having entered a prohibited area with identification/navigation systems switched off; a second tanker caught fire in the same area Tue afternoon. Source: Reuters via gCaptain, Dec 2. https://gcaptain.com/iran-says-tanker-catches-fire-after-hitting-sea-mine-in-strait-of-hormuz/
- **FACT:** Iran's Revolutionary Guards navy said two more tankers struck mines Tue night (one near Oman's port of Khasab, one eastern strait), bringing its claimed Tue total to five (three announced Tue, two announced Wed). Source: Reuters via Offshore Engineer, Dec 2. https://www.oedigital.com/news/544701-two-oil-tankers-hit-sea-mines-in-hormuz-iran-says
- **FACT:** No vessel name, flag, or owner has been named in any report seen, and no independent maritime agency has confirmed a mine was involved. A US official called Iran's earlier strike claims false. **Label the five-strike toll UNVERIFIED as to occurrence/count; the claims themselves are FACT.**
- **FACT:** US CENTCOM said a US aircraft destroyed an Iranian sea drone before it could lay mines. Source: Reuters via Geopolitiki, Dec 2. https://geopolitiki.com/military/revolutionary-guards-two-more-tankers-mines-strait-of-hormuz-five/
- **FACT:** Iran closed the strait after the Israel/US attack in late Feb 2026 and says it will not reopen to normal shipping unless Washington lifts its naval blockade of Iranian ports and ends the war. Source: Reuters, Dec 2 (same links above).
- **FACT:** President Trump said Tue Dec 1 the US "is not looking for an agreement in any way, shape, or form" with Iran and wants a long-term end to the war, not a short-term one. Source: Reuters via FXStreet, Dec 2. https://www.fxstreet.com/news/us-president-donald-trump-says-washington-is-not-looking-for-an-agreement-with-iran-202612020043
- **FACT:** Iran's parliament speaker/chief negotiator Qalibaf said Tue that if Iran cannot export oil, no one else should be able to (Fars news agency, via Reuters). https://www.reuters.com/world/middle-east/gulf-markets-mixed-iran-conflict-maritime-risks-weigh-investors-2026-12-02/
- **FACT (physical flows, tanker-tracking):** UAE crude/condensate exports fell to a 3-month low of 3.15M bpd in Nov vs 3.86M bpd in Oct; Middle East crude supplies ran 75–85% of pre-war levels in Nov (vs 80–90% in Oct) but above the 60–70% needed to keep global markets balanced; IEA: Hormuz crude/fuels flows rose 7% q/q in Q3 to 9.1M bpd, still well below 21.4M bpd a year earlier. Vortexa: crude on stationary tankers ≥7 days fell −14% w/w to 72.86M bbl w/e Nov 27, lowest in 14 months. Source: Barchart, Dec 2, 10:38 CT. https://www.barchart.com/story/news/9104145/concerns-over-supply-disruptions-boost-crude-oil-prices
- **INFERENCE:** The market is pricing disruption risk, not a realized Hormuz closure — flows are impaired, not stopped. **What would change it:** independent confirmation (named vessel/flag, insurer or maritime-agency verification) of mine damage, a further escalation, or conversely a reopening/diplomatic signal.

### 2. FRESH CATALYST — EIA Weekly Petroleum Status Report, released today Wed Dec 2, 10:30 ET (w/e Nov 27) — FACT

- **FACT:** Commercial crude +3.288M bbl to 422.2M bbl, vs Reuters poll +0.363M bbl and vs API −1.191M bbl the prior day — a large build and a sharp API/EIA divergence. Gasoline +1.138M bbl (vs +2.2M expected); distillates +1.193M bbl (vs +1.6M expected); Cushing −0.590M bbl; refinery runs +59k bpd, utilization +0.3 pp; net crude imports −999k bpd. Sources: EIA via Reuters/BOE Report, Dec 2. https://boereport.com/2026/12/02/us-crude-stocks-gasoline-and-distillate-inventories-rise-eia-4/ ; https://oilprice.com/Energy/Crude-Oil/Oil-Prices-Climb-Despite-Crude-Inventory-Build.html
- **FACT:** US crude production rose +0.2% w/w to a record 14.088M bpd. vs 5-yr seasonal averages (Barchart): crude −1.5%, gasoline +0.6%, distillates −9.0%. Active US oil rigs +1 to 470 w/e Nov 27, a 1.5-yr high (Baker Hughes). Source: Barchart link above.
- **FACT:** Oil was "little changed" immediately after the release despite the build, then faded from morning highs (see curve section). **INFERENCE:** The build + record output is the bearish offset to the Hormuz premium; the market so far treats the build as second-order to shipping risk.
- Next EIA petroleum report: Wed Dec 9, 10:30 ET. EIA natural-gas storage report: Thu Dec 3, 10:30 ET. **FACT** (EIA schedule via Barchart/Edge wrap). https://edgeconsultancykw.com/commodities-wrap-1-december-2026/

### 3. FUTURES CURVE READS (levels, basis, as-of stated — intraday, NOT official Wed settles)

| Contract | Level | Change / basis | As-of |
|---|---|---|---|
| WTI Jan-27 (CLF27) | Tue settle $86.41; Wed ~$87.45–87.70 morning, ~$86.70 by 11:45 ET | Tue +4.87% vs Mon; Wed +~1.5% morning, then faded | Reuters/EnergyNow/Morningstar-OPIS, Dec 2 |
| Brent Feb-27 | Tue settle $94.79; Wed ~$95.69–96.30 morning, ~$95.20 by 11:45 ET | Tue +4.81% vs Mon; Wed +~1–1.6% morning | Reuters/EnergyNow/Morningstar-OPIS, Dec 2 |
| WTI term structure | Feb WTI $85.55 vs Jan $86.70 = **−$1.15 backwardation** | Front-month premium = tight prompt / disruption premium, not contango glut | Morningstar-OPIS 11:45 ET Dec 2. https://www.morningstar.com/news/dow-jones/202612025880/nymex-overview-oil-takes-breather-as-us-crude-stocks-increase-opis |
| Brent term structure | Mar Brent $92.50 vs Feb $95.20 = **−$2.70 backwardation** | Steeper Brent backwardation than WTI | Same source/as-of |
| Brent–WTI spread | Tue settles: $94.79 − $86.41 = **$8.38** | — | Reuters via EnergyNow, Dec 2. https://energynow.com/2026/12/oil-prices-extend-rally-as-strait-of-hormuz-shipping-attacks-push-wti-above-87-and-brent-above-96/ |
| Nat gas Jan-27 (NG) | Tue settle $3.485 (+3.02%); Wed ~$3.52 | Yahoo NG=F intraday $3.518, consistent | Yahoo v8 chart pull this session; Edge wrap Dec 1 settles |
| Gold COMEX Dec-26 | Dec 1 settle $3,600.40 (−1.03%); Wed intraday ~$3,649–3,686 | Up ~1.4% intraday Wed; still below $3,700 | Yahoo GC=F intraday $3,686.50 this session; Edge wrap |
| Corn Mar-27 | Close $4.64¾, **+4¼¢** | 5-wk high early; China bought 198,000 t US soybeans overnight | Brownfield close, Dec 2. https://brownfieldagnews.com/news/closing-grain-and-livestock-futures-december-2-2026/ |
| Soybeans Jan-27 | Close $12.73¼, **+2¼¢** | 6-wk high overnight; meal −$3.00, oil +79 pts (crush split) | Brownfield/Pro Farmer, Dec 2. https://www.profarmer.com/news/after-bell/after-bell-feeder-cattle-face-limit-down-day |
| Wheat Mar-27 (SRW) | Close $5.93, **+1¼¢** | Faded from +15¢ overnight; strong dollar ($DXY 1.75-yr high per Barchart) capped gains | Brownfield/Pro Farmer, Dec 2 |

- **Data-quality flag — FACT:** Yahoo's BZ=F quote this session ($92.87) is inconsistent with every Reuters-timed Brent print ($95.20–96.30) and is **disregarded as anomalous/UNVERIFIED**; Brent levels above use Reuters/Morningstar, not Yahoo. Yahoo's grain intraday prints (corn $4.655, wheat $5.9475) were intraday highs, not closes — closes above are the verified settles.
- **UNVERIFIED at run time:** the official Wed Dec 2 NYMEX/ICE crude settles (latest timed levels in hand are late-morning ET; the run is 13:30 PT / 16:30 ET, after the 14:30 ET NYMEX settle, but no settle print was captured in sources checked).
- **INFERENCE (what is priced vs what is new):** Priced — a Hormuz risk premium of roughly +$4–5/bbl since Mon (Tue +4.8% plus Wed morning follow-through), in backwardation, i.e. prompt tightness. New today — the five mine-strike claims + Trump no-deal stance (bullish risk) vs the EIA +3.3M build and record 14.088M bpd US output (bearish, and the reason for the late-morning fade). The IEA's Nov 13 view still frames the fundamental anchor: 2026 demand cut to 102.29M bpd (−90k), global surplus of 2M bpd this quarter, first surplus since the Iran war began (Barchart).

### 4. CARRYOVER — NO FRESH Dec 2 DEVELOPMENT FOUND

- **Section 301 (Nov 25):** USTR determinations vs 14 economies (China, EU, Singapore, Switzerland, Indonesia, Malaysia, Cambodia, Thailand, Korea, Vietnam, Taiwan, Bangladesh, Japan, India); proposed 15% (EU/Japan/Korea/Switzerland/Taiwan) to 35% (Vietnam); China up to 20% (Annex A up to 10%), up to 40% if engagement inadequate. **FACT: nothing is in effect; no effective date set.** Comments due Jan 5, 2027; hearings begin Jan 25, 2027; no determination yet for Mexico/Norway. Sectors named: autos, steel, semiconductors, pharma, chemicals, electronics, solar, textiles/apparel, shipbuilding. Sources: Troutman, Nov 30. https://www.troutman.com/insights/section-301-overcapacity-tariffs-ustr-puts-numbers-on-proposed-duties-for-14-economies/ ; Lexology. https://www.lexology.com/library/detail.aspx?g=c7f2941e-21be-4864-84f2-51e960f28910
- **NVDA / BIS export controls (Nov 19 rule, 91 FR 74970):** License now required for advanced AI chips to Indonesia, Malaysia, Singapore, Thailand, Brazil; remote-access trigger >12M aggregate TPP for D:5/Macau-linked data centers; 90-day grace to **Feb 17, 2027**; in-transit shipments must complete by **Dec 21, 2026**; comments due Jan 19, 2027. FT Nov 26 reported Nvidia told Dell/Supermicro to halt AI-server shipments to the four SE-Asia markets; **Nvidia, Dell and Supermicro have NOT publicly confirmed the halt — whether it is temporary is UNVERIFIED.** No new Dec 2 confirmation found. Huang Senate Banking testimony is reported for Dec 3 — treat as reported/scheduled, confirmation UNVERIFIED. Sources: https://wealthengine.blog/2026/11/27/nvidia-server-shipments-halt/ ; https://latent.tokyo/en/articles/2026-11-28-nvidia-southeast-asia-shipments-sp-creditwatch
- **USDA / WASDE:** No fresh release today. Next WASDE + Crop Production: **Thu Dec 10, 12:00 ET** (USDA calendar). Latest remains WASDE-677 (Nov 10): corn 2026/27 production 15,893M bu, ending stocks 1,758M bu; soybeans 4,574M bu, ending stocks 300M bu (6.5% stocks-to-use); wheat 1,534M bu, ending stocks 743M bu. Dec 10 is also the deadline for non-Title I fuel-use data (Harvest Fuel Relief). Source: USDA. https://www.usda.gov/farming-and-ranching/plants-and-crops/commodity-markets/wasde-report

### 5. OTHER LOGISTICS / GEOPOLITICS — conflicting Red Sea picture, flagged not resolved

- **FACT (Red Sea Tracker, updated Dec 2, source-linked):** No ship has been hit; last Houthi-linked ship attack in its log was Oct 4. Dec 2: Houthi media claim Saudi strikes on Sanaa, Hodeidah, al-Turbah (coalition has NOT confirmed); coalition says it shot down a Houthi drone toward Riyadh and a ballistic missile toward Jazan Dec 2, no damage/casualties; a Houthi strike reportedly killed 60 Yemeni government soldiers overnight into Dec 1 near the Saudi border (AFP via Yemeni military sources; Houthis have not claimed it). Suez Canal Nov revenue $593M (~2× y/y), 1,194 transits (+35%); Maersk/Hapag-Lloyd plan to move their last three Cape-routed Asia–Europe services back to Suez Dec–mid-Jan. https://redseatracker.com/
- **CONFLICT — UNVERIFIED:** A single lower-credibility item (news-brief.com, Dec 1) claims ≥12 Houthi missile/drone attacks on commercial vessels Nov 20–Dec 1, incl. a Nov 30 anti-ship ballistic missile hit on MV *Pacific Horizon*. This directly contradicts the tracker log above; **do not treat as fact — UNVERIFIED, needs a primary/wire source.** https://news-brief.com/gb/news/houthis-intensify-red-sea-campaign-as-un-panel-documents-lebanon-war-crises-20261201191633
- **FACT (Russia/Ukraine energy war, via Barchart):** Ukraine hit 15 Russian refineries in Nov (combined nameplate >3.6M bpd, over half of Russia's capacity); Russian refinery runs 2.6–2.7M bpd as of Mon, halved since Oct 30, lowest in 20+ years (Bloomberg/Rystad). https://www.barchart.com/story/news/9104145/concerns-over-supply-disruptions-boost-crude-oil-prices
- **FACT (OPEC+):** On Sun Nov 30 OPEC+ postponed 2027 quota decisions; capacity review concludes March, decision June or sooner. Reuters Mon: Iraq is considering suspending OPEC membership or exiting after clashing with Saudi Arabia over a capacity review. OPEC Oct output +930k bpd to 22.8M bpd (8-mo high); Saudi Oct +970k bpd to 9.2M bpd. Same Barchart source.
- **INFERENCE:** Red Sea/Suez is normalizing (traffic returning) while Hormuz is deteriorating — the two chokepoints are moving in opposite directions today. **What would change it:** a confirmed Red Sea vessel hit, or a Suez rerouting reversal by Maersk/Hapag-Lloyd.

### Verdict / what to watch

- **Thesis:** Oil's ~$5 two-day rise is a Hormuz war-risk repricing layered on a still-loose fundamental balance (IEA 2M bpd Q4 surplus, record US output, EIA build). Backwardation says prompt fear, not a structural shortage.
- **Evidence:** Tue settles +4.8% both benchmarks; Wed morning +~1% then fade on the EIA build; flows still 75–85% of pre-war; distillates −9% vs 5-yr avg is the one genuinely tight product line.
- **What would change it:** (1) independent confirmation of Hormuz mine damage / a named vessel, or a Hormuz reopening signal; (2) EIA Dec 9 and nat-gas storage Dec 3; (3) WASDE Dec 10 (grain carry, esp. soy 300M bu); (4) BIS Dec 21 in-transit deadline / Feb 17 grace expiry and any Nvidia/Dell/Supermicro confirmation; (5) Section 301 comments Jan 5 / hearings Jan 25, 2027; (6) OPEC+ capacity review in March.
- **For the watchlist:** No direct earnings/dividend read-through from Desk 5 today. The NVDA-relevant item is the BIS halt (still unconfirmed, still temporary-or-not UNVERIFIED) — no new Dec 2 fact changes it.

---

## 6. Box / Parity Observer

**Bottom line: no new parity violation.** Quoted put–call parity in SPX/SPY remains tightly compressed; the items below are settlement-convention and index-methodology notes, not arbitrage. [INFERENCE from sources below; no desk-run parity computation performed today]

- **SPY parity holding, checked Nov 27 close** — Dec 4 expiry: K + C − P implied forward $728.73–$728.76 across strikes 726–730 vs $728.32 close, a 3-cent range. [FACT — EarningsNow, "Put-call parity: the forward is not the price on your screen," Nov 28, 2026, Cboe delayed chain Nov 27 close; https://earningsnow.app/blog/the-strike-where-call-and-put-cost-the-same]
- **Dec 18 dual settlement — watch, not a violation** — Dec 18 is listed under both SPX (AM-settled, opens) and SPXW (PM-settled, closes); at Nov 30 close the 7,350 straddle was 235.25 (AM) vs 239.25 (PM), 4.00 apart (~1.7%), IV 18.29% vs 18.46%. [FACT — EarningsNow, Dec 1, 2026, Cboe delayed chain Nov 30; https://earningsnow.app/blog/dec-18-two-settlements-spx-and-spxw] The gap is a settlement-timing difference (opening vs closing prints), not a parity break — do not compare SPX and SPXW legs as fungible. [INFERENCE]
- **SPXO AM-settled weeklies — Dec 16 expiry ahead** — Cboe listed AM-settled SPX weeklies under SPXO from Nov 9, 2026; first expiries Nov 18 and Dec 16, both aligned to monthly VIX settlement Wednesdays. [FACT — Cboe notice; https://ww2.cboe.com/notices/content/?id=62439] Dec 16 SPXO expiry coincides with VIX settlement — a single opening print resolves both; box/parity checks on that date must use the AM (SET) settlement, not the close. [INFERENCE]
- **S&P style methodology revision — effective Dec 21, 2026** — S&P DJI revises growth/value scoring (drops 12-mo momentum for growth; value adds FCF/price and earnings/price, intangibles-adjusted book/price); pro-forma files Dec 4, 2026. [FACT — reported Oct 24, 2026; https://wisevoter.com/world/us/2026/10/24/sp-indices-revise-style-methodology] Index-composition change only; no parity impact expected, but S&P 500 weights shift at the Dec 21 rebalance. [INFERENCE]
- **Background (not new): OCC now uses box-implied rates in STANS** — SEC approved SR-OCC-2026-005 (Aug 3, 2026): OCC's discount curve now supplements SOFR with SPX box-implied rates, after reported discrepancies in long-dated SPX in-the-money marks. [FACT — SEC Release No. 34-106030; https://www.sec.gov/file/34-105712] Corroborates the desk's standing rule: box-implied financing is the market's own discount rate, and deterministic parity outranks model marks. [INFERENCE]
- **Background (not new): Shin (2026) carry-gap papers** — quoted SPX/RUT parity residuals near zero vs traded futures, but a systematic ~37bp median annualized carry gap (option-implied vs OIS discount factors, >98% positive) — an implementation/funding wedge, not a price-space violation. [FACT — arXiv 2604.19604, Aug 24, 2026; https://arxiv.org/html/2604.19604]

**No action.** No box-spread or parity-violation signal actionable for SPY/QQQ. Next watch dates: Dec 4 (S&P pro-forma files), Dec 16 (SPXO/VIX settlement), Dec 18 (SPX AM / SPXW PM dual settlement), Dec 21 (S&P style methodology live).

---
## 7. Bonds & Rates desk (Desk 7 — consolidated deliverable)

**Status: desk ran clean. Module `rates_environment()` returned REAL_FRED_RATES, pulled ~13:26 PT Dec 2; observations dated Dec 1 (Tuesday close). No new core-indicator print today — the last prints remain Oct PCE (Nov 25), Oct JOLTS (Dec 1), Nov Michigan final (Nov 20). Tally UNCHANGED: 5 HIKE / 0 CUT / 5 NEUTRAL. Call UNCHANGED: 25bp hike on Dec 9. What moved today is the price of the call, not the call: the 10Y broke back above 5.00%, HY OAS reversed off its peak, and January hike odds jumped 10c.**

**F1–F9 status — STILL OPEN, verified this session, not carried:** today's live module output confirms the Sentry findings are unaddressed since Nov 18: `fed_funds_change_over_window` is still the unsigned `"0.01"` with no baseline date/level (F1); no DFEDTARU/L target-range fields exist (F2); `spread_10y_2y_points` is still `"22.00"` with units unlabeled (F3); `data_source` is still hardcoded `"fred-public-csv-http-200"` (F6). **The module's fed-funds change and curve-slope fields are NOT cited anywhere below.** The slope and funding spreads in §1 are my own arithmetic on same-date FRED levels, labeled as such, in basis points — no vintage mix, no module field.

*Module gap, flagged again: `rates_desk` exposes only `rates_environment()` — it does **not** return the 10 core indicators. The indicator table below was built by pulling each FRED series through the module's own `fred_series_rows` helper, same transport. No Yahoo yields were substituted anywhere.*

### 1. Rates table (FRED, `rates_desk.rates_environment()`, pulled ~13:26 PT Dec 2)

| Read | Value | As-of |
|---|---|---|
| EFFR (fed funds effective, DFF) | 3.89% | Dec 1 |
| 2Y Treasury (DGS2) | 4.84% | Dec 1 |
| 10Y Treasury (DGS10) | 5.06% | Dec 1 |
| 2s10s slope (own arithmetic on same-date levels: 5.06 − 4.84) | +22bp, upward-sloping | Dec 1 |
| SOFR | 4.02% | Dec 1 |
| OBFR | 3.88% | Dec 1 |
| SOFR − EFFR funding spread (own arithmetic: 4.02 − 3.89) | +13bp | Dec 1 |

**Direction of change (FACT, dated FRED levels):** vs Nov 30 (2Y 4.74%, 10Y 4.93%, spread +19bp — same module's history rows), the 2Y rose +10bp, the 10Y rose +13bp, and the curve steepened 3bp to +22bp. The 10Y is back above 5.00% for the first time since Nov 19 (5.04%); the 2Y at 4.84% is its highest since Nov 13 (4.88%), with every intervening print at or below 4.83%. Funding is calm: SOFR sits 13bp over EFFR (was +14bp), OBFR 1bp under EFFR — no funding stress. (FACT)

### 2. Core-indicator table (all pulls this session; FRED unless noted; no new prints today)

| Indicator | Trigger rule | Today's read | Signal | Broker POV |
|---|---|---|---|---|
| Core PCE (PCEPILFE, BEA via FRED) | HIKE if y/y > 2.5% or m/m > +0.25% | **Oct: y/y +3.26%, m/m +0.29%** (131.312 vs Sep 130.929; Oct 2025: 127.165). Released Nov 25; no revision this session. | **HIKE** | Anchor the discount rate to the higher regime. The target variable is not softening: y/y +3.26% with m/m +0.29%, both triggers firing. Do not re-anchor on a soft CPI print; PCE is the decision variable. |
| Breakevens (T5YIE / T10YIE) | HIKE if > 2.75% | **2.17% / 2.15%** (Nov 30), unchanged from Dec 1. | NEUTRAL | Anchored market expectations: no credibility crisis in the bond market. Room for 25bp, not a forced 50bp. Tripwire remains a break above 2.75%. |
| Michigan expectations (MICH, U-M) | HIKE if yr-ahead > 3.5% | **3.7% yr-ahead, Nov final** (U-M release Nov 20; prelim 4.3%, Oct 4.7%). FRED MICH still lags at Oct 4.7% — manual marker, as standing. | **HIKE** | Still fires, but only 20bp above the tripwire. A Dec 4 prelim below 3.5% flips this NEUTRAL. The credibility gap vs breakevens (3.7% vs ~2.15%) is the pressure the Fed reads. |
| Payrolls, 3-mo avg (PAYEMS, BLS) | HIKE if > +150k; CUT if < +50k | **3-mo avg +137k** (Aug +186k, Sep +60k, Oct +165k; levels 158,882 / 159,068 / 159,128 / 159,293). No new print — Nov jobs report lands Dec 4. | NEUTRAL | Rule as written: NEUTRAL. The +165k October print does not override the average. |
| Initial claims, 4-wk avg (ICSA, DOL) | CUT if > 300k; NEUTRAL < 250k | **196,000** (w/e Nov 21: 189k; prior three weeks 191k / 202k / 202k). No new print — next release Dec 3. | NEUTRAL | No action. Check every Thursday; a 4-wk average above 300k flips labor to CUT before payrolls confirm. |
| Job openings (JTSJOL, BLS) | HIKE if 3-mo change positive | **7,739k, Oct 2026** (released Dec 1; Sep 7,525k). Jul→Oct **+404k** (7,335k → 7,739k). Highest since May 2024; beat Reuters consensus ~7.45M. No new print today — last pre-meeting read. | **HIKE** | Demand has not rolled over; it accelerated past every estimate. This rules out the "labor is cracking" case for a hold. |
| Real GDP (GDPC1, BEA) | HIKE if > 2.5% annualized | **Q3 +4.3% annualized** (second estimate, Nov 25; levels 24,665.201 vs Q2 24,408.011). Unchanged this session; third estimate Dec 23. | **HIKE** | Above-trend growth removes the "restraint is biting" objection. Growth is the backdrop, not the trigger — the prints that can move the call before Dec 9 are claims (Dec 3) and the Dec 4 jobs report. |
| Housing starts (HOUST, Census) | CUT if −5% over 3 months | **1,309k, Oct** (Sep 1,191k). Jul→Oct **−4.4%**; Sep→Oct +9.9% m/m. Unchanged this session. | **NEUTRAL** | The CUT signal lapsed on the October bounce and stays lapsed. The strongest counter-evidence to a hike remains weakened, which is why the call is 25bp with no CUT vote in the tally. |
| High-yield OAS (BAMLH0A0HYM2) | CUT if > 5.00%; NEUTRAL < 4.00% | **3.51%** (Dec 1), down from 3.60% (Nov 30) and 3.68% (Nov 27); peaked 3.77% Nov 25–26. Still +31bp since Nov 12 (3.20%). | **NEUTRAL** | No stress, and the widening has now reversed: −26bp off the Nov 25–26 peak, −9bp in a day. The +31bp move since Nov 12 is still the one line to watch in this set, but its direction flipped. Tripwire 5.00%. |
| FOMC vote & guidance | HIKE if dissents favor tightening / language turns hawkish | Oct 28: held 3.75–4.00%, 10–2, Cook + Hammack for +25bp. **Nov 18 minutes: "almost all participants judged that… further action to raise the target range… would likely be appropriate"; "a couple" said >25bp could warrant consideration in December if inflation data were unfavorable; the hold itself was a "close call" for some.** (FACT — minutes text via Federal Reserve, prior verified record.) No new vote or guidance this session. | **HIKE** | Weight the minutes above the vote: 10–2 understated the division, and the Committee put a >25bp December move on the record. The Dec 8–9 meeting carries a Summary of Economic Projections — the dots, not just the decision, are the signal. |

**Tally: 5 HIKE (core PCE, Michigan, JOLTS, GDP, FOMC) / 0 CUT / 5 NEUTRAL (breakevens, payrolls, claims, housing, HY OAS).** No change vs Dec 1 or Nov 30. No indicator printed new data today.

### 3. Market pricing vs the indicator read

**Kalshi, direct API pull this session (~13:30 PT Dec 2), Dec-2026 meeting (`KXFEDDECISION-26DEC`):** 25bp hike **$0.94** (bid 0.93 / ask 0.94, prev 0.94); more than 25bp **$0.05** (0.04/0.05, prev 0.06); hold **$0.02** (0.01/0.02, prev 0.02); cut 25bp $0.01; cut >25bp $0.01. Five lasts sum to $1.03 (3-cent over-round). **Total hike $0.99.** (FACT)

**Change vs Dec 1:** 25bp $0.93 → $0.94 (+1c); the >25bp tail $0.06 → $0.05 (−1c). The size crack that opened Dec 1 narrowed a touch — the tail gave back a cent and 25bp recovered it. No prev-field wobble today: the >25bp prev ($0.06) matches Dec 1's last exactly.

**CME FedWatch:** not directly readable (embedded app, no public text API). Secondhand reads dated Dec 2 converge lower than Dec 1's 92–96%: **~88–91.5% for a 25bp hike, ~8.5–11.6% for 50bp** (Barron's 91.5% / 8.5%; gate.com and mtimes 88.9% / 11.1%; CNBC via blacklotus ~91% / ~9%; Hindu BusinessLine 88% / 11.6%; Stocktwits 91.2% / 8.8%). (INFERENCE from convergent secondhand reads; label the FedWatch figure secondhand, not direct.) Direction unchanged — a hike is near-certain — but the 50bp tail is fatter on FedWatch than on Kalshi ($0.05), and it grew from Dec 1's ~4–8% range.

**Disagreements, named:** (1) Indicators vote direction, not size — no rule distinguishes 25bp from 50bp; markets split $0.94 vs $0.05 (Kalshi) and ~90% vs ~10% (FedWatch). (2) **Gov. Waller is the one disconfirming voice:** Nov 10 London speech — "a 50-basis-point hike… should be considered at the December meeting" if October CPI ran hot (it did); Nov 18 CNBC interview — 50bp in December or an explicit signal of a January hike. (FACT, prior verified record.) Waller is one of 12 votes; markets price his 50bp at ~5–10%. (3) **January is the live question — and it moved:** Kalshi Jan-2027 meeting, pulled this session — 25bp hike **$0.65** (prev 0.55, +10c; bid/ask 0.63/0.65), hold **$0.31** (prev 0.42, −11c), >25bp $0.02, cuts $0.05 combined. The prev fields match Dec 1's lasts exactly, so the +10c move is internally consistent, not a wobble. January is now a 2-in-3 hike, not a coin flip — the market is pricing a hiking *path*, not a one-off. (FACT)

### 4. Verdict — thesis / evidence / what would change it

**Thesis:** 25bp hike on Dec 9, target range to 4.00–4.25%. Direction is no longer a judgment call: the target variable (core PCE) sits at +3.26% y/y, the Committee's own minutes say "almost all" expect further hikes, JOLTS removed the last labor-softening argument, and markets price a hike at $0.99 total (Kalshi) / ~88–91.5% for 25bp (FedWatch, secondhand). The new information today is about the path after December: the 10Y back above 5%, the January hike repricing to $0.65, and a 50bp tail that FedWatch puts near 10%. (INFERENCE from the FACTs above.)

**Evidence:** core PCE m/m +0.29% and y/y +3.26% (both triggers fire); JOLTS 7,739k, highest since May 2024; GDP second estimate +4.3%; Nov 18 minutes (close-call hold, >25bp on the record); Kalshi 25bp $0.94, FedWatch ~88–91.5% secondhand; HY OAS reversing (−26bp off peak). Counter-evidence, fairly stated: Michigan at 3.7% is only 20bp above its tripwire; breakevens ~2.15% and flat; HY OAS is still +31bp since Nov 12; the 50bp tail is fatter on FedWatch than Kalshi. None of it reaches a tripwire.

**What would change it:** (a) Nov jobs report Fri Dec 4, 8:30 ET — a sharp payrolls miss plus claims 4-wk avg spiking toward 300k (FactSet consensus +85k, unemployment 4.1% — secondhand via TradingView, prior record); (b) Dec 4 Michigan prelim below 3.5% (flips that indicator NEUTRAL, though the tally would still favor hike); (c) nothing left on the JOLTS leg — the last pre-meeting read printed Dec 1 and went the hawkish way. November CPI lands **Dec 10, 8:30 ET (BLS schedule, FACT)** — after the decision, so it cannot change December; it frames January, where the market now prices a 65% chance of another hike. Q3 GDP third estimate Dec 23.

**Calendar before the decision:** claims Dec 3; Nov jobs + Michigan prelim Dec 4; FOMC Dec 8–9 (decision Dec 9, 14:00 ET, with SEP/dots); Nov CPI Dec 10.

### 5. Graham lens (arithmetic, not opinion)

10Y at **5.06%** (Dec 1) vs 4.93% (Nov 30). At assumed perpetual growth g = 3.00%, Gordon multiple 1 ÷ (r − g): **48.54x** now vs 51.81x on Nov 30 — **−6.3% compression**, the largest one-session multiple move in this set since the Nov 13 snapshot. Duration ≈ 8 puts the +13bp move at ≈ **−1.04%** on a 10-year position (approximation; ignores convexity). The margin of safety is thinner at the same prices: any intrinsic-value estimate carried at the 4.93% anchor overstates value by ~6% on this sensitivity. Re-anchor to 5.06%. The defensive read stands: the bond side pays ~5% on a contractual claim, so equity risk must be compensated from price — a wider required discount, not a chase for yield. Earnings-yield vs bond-yield spread: UNVERIFIED (no S&P earnings yield from a primary source this session; no spread asserted).

**Sources:** `rates_desk.rates_environment()` + `fred_series_rows` pulls, Dec 2 ~13:26–13:30 PT (FRED: DFF/DGS2/DGS10/SOFR/EFFR/OBFR, PCEPILFE, T5YIE, T10YIE, MICH, PAYEMS, ICSA, JTSJOL, GDPC1, HOUST, BAMLH0A0HYM2 — all observations dated Dec 1 or earlier as noted); Kalshi trade API v2, Dec 2 ~13:30 PT (`KXFEDDECISION-26DEC` and `KXFEDDECISION-27JAN`); CME FedWatch via Barron's / gate.com / mtimes / CNBC via blacklotusfg / Hindu BusinessLine / Stocktwits, Dec 2 (secondhand); Federal Reserve Nov 18 minutes (prior verified record, no new read this session); FOMC calendar Dec 8–9, decision Dec 9 14:00 ET (federalreserve.gov, prior record).

**Desk 7 headline for the package:** No new indicator data today and the tally is unchanged (5/0/5, 25bp Dec 9) — but the 10Y broke back above 5.00% (+13bp to 5.06%), HY OAS reversed −26bp off its peak, and Kalshi repriced a January hike to $0.65 from $0.55. The market is now pricing a hiking path, not a one-off, while the 50bp December tail sits at $0.05 on Kalshi against ~9–12% on FedWatch.

---
**Desk status: RAN CLEAN.** No desk failure. Module `rates_environment()` returned REAL_FRED_RATES (observations Dec 1). All 10 core indicators refreshed from FRED pulls this session; none printed new data today. F1–F9 conditional-keep findings still open — module fed-funds-change and curve-slope fields not cited; slope/spread are own arithmetic on same-date levels. Next decisive prints: claims Dec 3, payrolls + Michigan prelim Dec 4.

---

## Run notes

- All seven desks delivered. No desk FAILED. No retries needed.
- One UNVERIFIED item carried: IV rank / IV percentile (Desk 3 — no free IV-history source).
- One correction carried forward from Dec 1 and applied in §3: Dec 4 is only a **partial** clean read for SPY/QQQ/TSLA; only AAPL/MSFT go clean on the Dec 3 pull.
- The Dec 4 read's four-field commitment (W48 §4) still stands for tomorrow's run; no LOO-RV turnover flag rides this package.
- Desk 4's internal exec failures (arXiv `submittedDate` range-query misses) are already described in its coverage note — the listing page was the coverage control, and the ledger append (#470–501) is confirmed.
