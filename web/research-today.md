# Hedge-Desk Daily Research — Sun 2026-11-29 (13:30 PT)

**Package:** research input only — no trades, no Risk of Ruin, no GitHub operations.
**Lens:** value investor — mispricings, intrinsic-value gaps, margin of safety.
**Watchlist:** SPY, QQQ, AAPL, MSFT, NVDA, TSLA.
**Market state:** Sunday; markets closed Thu Nov 26 (Thanksgiving), half-day Fri Nov 27. All prices/option marks are Fri Nov 27 closes unless stated. Globex reopens Sun 18:00 ET — no reopen print existed at run time.
**Government-data rule:** no federal shutdown — CR passed 2026-09-01, funding through Dec 11. No data-blackout framing.

## Decision summary — the 5 items that matter

1. **Desk 7 holds: 5 HIKE / 0 CUT / 5 NEUTRAL — Dec 9 25bp hike call HOLDS.** Kalshi 25bp $0.93 (unchanged), total hike $0.95; FedWatch ~97–98% secondhand. HY OAS 3.77% (+57bp since Nov 12) is still the one line to watch. Fed blackout began Sat Nov 28 — guidance frozen until the decision. [FACT]
2. **Premium: no clean verdict anywhere — wait for the Dec 4 clean window.** IV sits below trailing 20-day RV on all six names, but 4 of 6 windows are WINDOW-CONTINGENT (AAPL/MSFT Nov 4 up-day, NVDA Nov 23, TSLA Nov 5) and SPY/QQQ still carry 26–27% of variance from Nov 5. Sunday's live IV pull is Friday's quotes re-solved (identical √1.5 factor on all six names) — no new Sunday data. Nov 5 drops out on the Dec 3 pull; first clean read is the Dec 4 run. [FACT]
3. **Dec 9 is the earnings day that matters — and its consensus is broken.** AVGO/ADBE report Wed Dec 9 after close; implied moves (±12.4% / ±10.5%) sit above historical averages (±6.9% / ±7.1% over 21 prints). But consensus EPS is a three-way split (AVGO $3.45 vs $3.82 vs $3.18; ADBE $5.11 vs $6.32 vs $4.76) — likely a GAAP/non-GAAP basis split. Do not cite a single AVGO/ADBE consensus as fact. [FACT]
4. **Oil is pricing war risk, not fundamentals.** Brent Jan $95.44, +3.10% w/w, $4.60 backwardation vs Feb, while WTI fell 1.07% and US crude stocks built a third straight week. Jazan refinery strike confirmed (Nov 26); OPEC+ deferred 2027 quotas to June 6, 2027. Next EIA Wed Dec 2, 10:30 ET. [FACT]
5. **NVDA ex-dividend Wed Dec 2 ($0.25, flat) — the only declared in-window ex-date.** SPY Dec 18 and QQQ Dec 21 are scheduled but amounts undeclared. NVDA also carries the Dec 1 Huang testimony and the BIS licensing window into the week. [FACT]

**Contradictions resolved in synthesis:** none material across desks. Desk 7's JOLTS date is corrected to **Tue Dec 1** (not ~Dec 2 as prior packages said) — Desk 5's calendar carries the corrected date. Desk 1's AVGO Sep 2 reaction is corrected to **−2.7%** (not −2.4%). Desk 5's Brent week read uses the Jan contract (+3.10%); a naive Yahoo continuous-series read (−1.87%) is a contract roll, not a price move. Desk 3's live Sunday IV pull is confirmed as Friday quotes re-solved, not new data — the package does not present it as today's data.

**Correction (main-agent, Sun Nov 29 ~13:45 PT — verified by independent Yahoo v8 recomputation this morning):** §3 attributes SPY/QQQ's max single-day variance shares (27.27% / 26.32%) to Nov 5. They belong to **Nov 23** (SPY 27.3% vs Nov 5's 26.2%; QQQ 26.3% vs Nov 5's 25.9%, log returns, Oct 30–Nov 27 window). Nov 5 still holds ~26% and drops out on the Dec 3 pull, but the max-variance day (Nov 23) stays in the window until ~Dec 22, and Nov 20 holds 17.7% / 19.6%. The Dec 4 run is therefore only a **partial** clean read for SPY/QQQ/TSLA — it passes the desk's 30% rule (27.3% < 30%) but the window stays jump-dominated. AAPL/MSFT do go clean on the Dec 2 pull (Nov 4 drops). NVDA stays contingent on Nov 23 until ~Dec 22. The package's own §3 footnote ("treat as provisional, not clean") already hedges in this direction.

---

## 1. Earnings Event desk

**Verdict: No watchlist earnings Nov 29 – Dec 13, 2026 — verified afresh, not carried forward.** [FACT] Nasdaq earnings calendar API queried for every date in the window — each returned 200 with rows for other companies and zero watchlist symbols. Yahoo `quoteSummary` (v10, live cookie+crumb pull today) confirms the next reports are all late January / February. NVDA reported Tue Nov 17 after close (rev $115.84B, EPS $2.68) — not re-reported as upcoming. No release exists in-window, so no statement teardown was possible.

*As-of: all pulls Sun Nov 29, 2026, 13:27–13:30 PT. Underlying prices / option marks are the Fri Nov 27 close.*

### Next watchlist reports (all beyond the window — estimates, UNVERIFIED until company-confirmed)

| Symbol | Next report | Timing | Consensus EPS (Yahoo) | Revenue est. |
|---|---|---|---|---|
| MSFT | Wed Jan 27, 2027 | TBA | $4.85 (range $4.82–$4.97) | $96.70B |
| TSLA | Wed Jan 27, 2027 | TBA | $0.50 (range $0.36–$0.88) | $29.28B |
| AAPL | Thu Jan 28, 2027 | TBA | $2.91 (range $2.83–$3.18) | $156.43B |
| NVDA | Tue Feb 24, 2027 (per TipRanks/Zacks — Yahoo shows no Feb date yet) | After close | $2.88 | ~$130.80B |

Sources: Yahoo `quoteSummary` calendarEvents, live pull today; NVDA Feb 24 "estimated / TBA (Not Confirmed)" — UNVERIFIED.

### Adjacent prints in window (the actual earnings risk)

Implied move = nearest-Friday-expiry ATM straddle mid ÷ price, Yahoo v7 options, Fri Nov 27 close marks. The straddle spans the report plus extra days to Friday expiry, so it slightly **overstates** the pure earnings-day move — read as the through-expiry move. Fresh pulls today reproduced Nov 28 exactly on the three spot-checked names (MRVL, CRM, AVGO), confirming the marks.

| Date | Symbol | Timing | Nasdaq consensus EPS (# ests) | Implied move (expiry) | ATM IV |
|---|---|---|---|---|---|
| Mon Dec 1 | MRVL | After close | $0.79 (12) | **±13.7%** (Dec 4) | ~134% |
| Mon Dec 1 | OKTA | After close | $0.43 (10) | **±15.8%** (Dec 4) | ~141–145% |
| Mon Dec 1 | MDB | After close | $0.08 (9) | **±16.5%** (Dec 4) | ~148–151% |
| Mon Dec 1 | NTAP | After close | $2.14 (8) | not computed | — |
| Tue Dec 2 | CRM | After close | $2.41 (13) | **±10.6%** (Dec 4) | ~103–104% |
| Tue Dec 2 | SNOW | After close | ($0.32) (11) | **±14.6%** (Dec 4) | ~130–134% |
| Wed Dec 3 | KR | Pre-market | $1.17 (9) | **±5.9%** (Dec 4) | ~57–59% |
| Wed Dec 3 | DG | Pre-market | $1.40 (13) | **±8.8%** (Dec 4) | ~84–88% |
| Wed Dec 3 | ULTA | After close | $5.64 (12) | **±8.9%** (Dec 4) | ~84–86% |
| Wed Dec 3 | VEEV | After close | $1.68 (7) | **±12.1% (Dec 18 expiry)** — see note | ~65% |
| Mon Dec 7 | TOL | After close | $4.89 (7) | not computed | — |
| Tue Dec 8 | SNPS | After close | $3.09 (6) | **±10.9%** (Dec 11) | ~69–71% |
| Wed Dec 9 | AVGO | After close | $3.45 (10) — basis conflict, see below | **±12.4%** (Dec 11) | ~81–84% |
| Wed Dec 9 | ADBE | After close | $5.11 (12) — basis conflict, see below | **±10.5%** (Dec 11) | ~67% |
| Thu Dec 10 | COST | After close | $4.89 (11) | **±4.7%** (Dec 11) | ~30–33% |
| Thu Dec 10 | CIEN | Pre-market | $1.77 (8) | **±19.5%** (Dec 11) | ~117–126% |

Dec 4 and Dec 11 carry only small caps with no watchlist read-through [FACT, Nasdaq calendar]. Dec 12–13: zero rows (weekend) [FACT].

**VEEV note:** VEEV has no Dec 4 weekly expiry — earliest listed expiry is Dec 18 [FACT, Yahoo options chain]. The ±12.1% is a Dec 18 straddle ($32.80 on $271.60), spanning 15 days past the report; it overstates the pure earnings move more than the Dec 4 names and is **not comparable** to them. [INFERENCE]

### Historical average earnings-day move — now VERIFIED for AVGO and ADBE

New source verified this run: ChartRow earnings history (Twelve Data), first settled close that could trade on the report vs prior close, 21 prints each [FACT, https://chartrow.com/quote/avgo/earnings and https://chartrow.com/quote/adbe/earnings].

| Name | Avg absolute move, all 21 | Last 8 | Last 4 | Last print | Implied move vs history |
|---|---|---|---|---|---|
| AVGO | **±6.9%** | **±9.9%** | **±7.9%** | Sep 2, 2026: **−2.7%** (beat, $3.03 vs $2.83 est.) | Implied ±12.4% sits **above** the last-8 average — options price a bigger-than-usual reaction |
| ADBE | **±7.1%** | **±6.4%** | **±4.5%** | Sep 10, 2026: **+1.4%** (miss, $4.75 vs $4.86 est.) | Implied ±10.5% sits **above** the last-8 average — same pattern |

Direction: AVGO 14 up / 7 down over 21 prints; ADBE 6 up / 15 down (signed average −4.4%) [FACT, computed from the ChartRow tables]. Historical average move for all other flagged names: **UNVERIFIED** — no free source verified this run; not guessed.

**Correction to the Nov 28 package:** AVGO's Sep 2 reaction was **−2.7%**, not −2.4%. ChartRow shows its arithmetic: $357.16 ÷ $367.24 − 1 = −2.74% (Sep 3 close vs Sep 2 close) [FACT]. The −2.4% figure is superseded.

### AVGO / ADBE consensus-basis conflict — unresolved, now a THREE-WAY split

| Name | Nasdaq / ChartRow | Zacks / MarketBeat / TipRanks | Longbridge | Gap (Nasdaq vs Zacks/MB) |
|---|---|---|---|---|
| AVGO (Dec 9) | **$3.45** (10 ests) | **$3.82–$3.83** (rev $34.90B) | **$3.18** | 11% |
| ADBE (Dec 9) | **$5.11** (12 ests) | **$6.32–$6.33** (rev $6.83B) | **$4.76** | 24% |

[FACT — Nasdaq re-pulled today; Zacks/MarketBeat/TipRanks/Longbridge via web search today.] Zacks calls ADBE's Dec 9 date **confirmed** [FACT], while MarketBeat/TipRanks still label both dates estimated. The most likely explanation is a GAAP vs non-GAAP basis split [INFERENCE]: the same gap shows in reported history — AVGO Sep 2 was reported as $3.32 adjusted / $2.68 GAAP (MarketBeat) vs $3.03 (ChartRow/Twelve Data), and ADBE's last print was $6.13 (Zacks) vs $4.75 (ChartRow). Until the basis is pinned, **do not cite a single AVGO or ADBE consensus EPS as fact** — quote the range and the source. What would resolve it: the company's own release / 8-K on Dec 9, or a vendor that states its basis explicitly.

**What would change the verdict:** a company-confirmed watchlist report date inside Dec 13 (none exists today); a Dec 9 release that pins the AVGO/ADBE consensus basis; Monday Nov 30 trading, when fresh option marks replace the Fri Nov 27 straddles.

**Sources:** Nasdaq earnings calendar API (`https://api.nasdaq.com/api/calendar/earnings?date=YYYY-MM-DD`, pulled Nov 29 for Nov 30–Dec 13, all 200); Yahoo v10 `quoteSummary` (calendarEvents), cookie+crumb, pulled Nov 29; Yahoo v7 options chains, cookie+crumb, pulled Nov 29 (Dec 4 / Dec 11 / Dec 18 expiries); ChartRow earnings history (Twelve Data).

**Desk status: COMPLETE.** No source failures.

---

## 2. Dividend Opportunity desk

**Question:** Which watchlist names go ex-dividend in the next 4 weeks (Nov 29–Dec 27, 2026), and has anything been raised, cut, or special-declared? **Answer: one routine declared ex-date (NVDA, Dec 2, flat $0.25); two scheduled-but-undeclared ETF distributions (SPY Dec 18, QQQ Dec 21). No increases, cuts, or specials announced for any watchlist name in the window.** [FACT]

*As-of: Sun Nov 29, 2026, ~13:30 PT. Prices are Yahoo v8 chart closes for Fri Nov 27, 2026.*

### Upcoming ex-dividend dates (4-week window)

| Symbol | Ex-date | Amount | Pay date | Status |
|---|---|---|---|---|
| NVDA | **Wed Dec 2, 2026** | $0.25/qtr | Dec 23, 2026 | **FACT — declared Nov 17, 2026**, flat vs prior quarter |
| SPY | **Fri Dec 18, 2026** | UNVERIFIED | Jan 29, 2027 | Date **FACT — State Street 2026 distribution schedule**; amount not yet declared |
| QQQ | **Mon Dec 21, 2026** | UNVERIFIED | Jan 11, 2027 (scheduled) | Date **FACT — Invesco schedule**; amount/pay date conflicted (see below) |
| AAPL | none in window | — | — | Last ex-date Nov 12, 2026 ($0.27, paid Nov 16); next expected ~Feb 2027 [INFERENCE from quarterly cadence] |
| MSFT | none in window | — | Dec 10, 2026 (payment only) | Ex-date passed Nov 19, 2026 ($0.98); first payment at new rate Dec 10 |
| TSLA | none — pays no dividend | — | — | [FACT — Yahoo chart dividend events empty; no declaration] |

**NVDA — the only declared in-window ex-date.** [FACT — Nasdaq `/api/quote/NVDA/dividends`: ex-date 12/02/2026, $0.25 cash, declared 11/17/2026, record 12/02/2026, payable 12/23/2026; corroborated by Yahoo v8 chart events and stockanalysis.com / marketbeat.com.] The Nov 17 declaration is a **flat re-declaration, NOT a new increase** — do not report it as a raise. The actual increase was May 20, 2026 ($0.01 → $0.25, +2,400%). Capture requires owning shares before the Dec 2 open; the payment is $0.25 on a ~$150 stock — no capture edge at a 0.66% forward yield [INFERENCE].

**SPY — Dec 18 is scheduled, amount undeclared.** [FACT — State Street 2026 distribution schedule via dividendvision.com and worldmoneyroadmap.com: ex-date Fri Dec 18, 2026, payable Fri Jan 29, 2027; multiple aggregators confirm "not yet announced."] The declaration lands ~Dec 17. Amount is **UNVERIFIED** — do not carry the ~$1.889 estimate (last quarter's amount) as a fact. **Watch item:** the same State Street schedule lists a **potential Dec 31, 2026 excise distribution** (payable Jan 29, 2027) — scheduled as a possibility, not declared; amount UNVERIFIED.

**QQQ — date scheduled, amount and pay date conflicted.** [FACT — Invesco schedule via wallstreethorizon.com and financialregulationcourses.com: ex-date Mon Dec 21, 2026, pay date Mon Jan 11, 2027, amount not declared as of Nov 13.] **Conflict flagged:** dripcalc.com claims the Dec 21 dividend is "declared" at $0.7941 payable Dec 28, 2026 — but $0.7941 is exactly the Dec 2025 amount ($0.79408), Nasdaq's own QQQ dividends endpoint shows no Dec 2026 row, and dividendmax.com lists it as a forecast with declaration Dec 18; divtrkr.com gives yet another pay date (Jan 7, 2027). **Amount: UNVERIFIED. Pay date: UNVERIFIED** (Jan 11 per Invesco schedule vs Dec 28 / Jan 7 per aggregators). Buy-by close is Fri Dec 18 for the Dec 21 ex-date [FACT — T+1 settlement arithmetic on a Monday ex-date].

### Increases, cuts, specials

**No increases, cuts, or specials announced for any watchlist name in the window.** [FACT — Nasdaq dividends calendar sweep weeks of Nov 30, Dec 7, Dec 14, Dec 21 (no watchlist rows); Nasdaq per-symbol dividend histories; news sweep Nov 29.]

- **MSFT — increase already in effect, not new:** Sep 15, 2026 board raise $0.91 → $0.98 (+$0.07, +7.7%), payable Dec 10, 2026 to holders of record Nov 19, 2026. [FACT — Microsoft newsroom, Sep 15, 2026.]
- **AAPL — increase already in effect, not new:** $0.26 → $0.27 (+3.8%), declared Apr 30, 2026, first paid May 14, 2026. [FACT — Nasdaq AAPL dividend history.]
- **NVDA — flat declaration** (see above). StockDecider's "largest payers raised" table (Nov 22, 2026) corroborates the 2026 raises: AAPL +3.8%, MSFT +7.7%, NVDA +2,400% — all pre-window.
- **No watchlist name cut or suspended** in 2026; the 36 US cutters/stoppers year-to-date (StockDecider, to Nov 20) were concentrated in food/restaurants and include no watchlist name. [FACT — secondary study; watchlist absence cross-checked against Nasdaq histories.]

### Consecutive-increase counts (desk standard: announcement-date counting)

| Symbol | Count | Basis |
|---|---|---|
| MSFT | **24 consecutive annual increases** | [FACT — desk standard `~/workspace/hedge-desk-research/dividend-count-standard.md`; streak incl. Sep 15, 2026 raise to $0.98; initiated 2003.] Two third-party write-ups this week say "25-year streak" — a different counting methodology, not a new fact; the desk does not drift. Next raise expected Sep 2027. |
| AAPL | **14 consecutive years** | [INFERENCE — increases announced every year 2013–2026; latest $0.26 → $0.27, May 2026. Corroborated by financecharts.com and the Nasdaq payment history. Full 2013–2026 run NOT re-verified against Apple IR this run; screeners have disagreed before (12 vs 14 vs 15).] Next raise expected May 2027. |
| NVDA | **1 year** | [FACT per desk standard — only one increase announced in the run: May 20, 2026 ($0.01 → $0.25). $0.01 flat through 2025. The Dec 2 declaration is a hold, not a second increase.] |
| SPY / QQQ | N/A | ETF distributions, not issuer raises — streak counting does not apply. |
| TSLA | N/A | Pays no dividend. |

### Yields at Nov 27 closes (computed by this desk)

| Symbol | Nov 27 close* | Annualized / TTM payout | Yield |
|---|---|---|---|
| SPY | $728.32 | $7.583 TTM (Mar 1.797 + Jun 1.904 + Sep 1.889 + Dec 2025 1.993) | **1.04%** |
| QQQ | $650.99 | $3.092 TTM (0.733 + 0.813 + 0.751 + 0.794) | **0.47%** |
| MSFT | $492.85 | $3.92/yr ($0.98 × 4) | **0.80%** |
| NVDA | $150.49 | $1.00/yr ($0.25 × 4) | **0.66%** |
| AAPL | $358.54 | $1.08/yr ($0.27 × 4) | **0.30%** |
| TSLA | $400.00 | $0 | 0% |

\* [FACT — Yahoo v8 chart closes, Nov 27, 2026.] Yields are this desk's arithmetic from the two named inputs (payout ÷ close). Vendor closes differ trivially (dripcalc prints SPY $728.78 / QQQ $650.76) — under 0.1%, no yield changes at two decimals.

**Verdict — thesis:** No dividend-capture opportunity of note — one routine declared ex-date in the window (NVDA, Dec 2, flat $0.25) and two scheduled-but-undeclared ETF distributions (SPY Dec 18, QQQ Dec 21). **Evidence:** Watchlist yields run 0.30–1.04%; none is an income opportunity at current prices — the dividend signal here is balance-sheet strength, not margin of safety [INFERENCE]. MSFT's 24-year raise streak remains the only durable dividend-quality signal, and its capture window closed Nov 19; its $0.98 payment lands Dec 10. **What would change it:** an SPY declaration (~Dec 17) or QQQ declaration (~Dec 18) with an amount; any new raise/cut/special announcement; a declared SPY Dec 31 excise distribution.

**Sources:** Nasdaq dividends calendar API (weeks of Nov 30 / Dec 7 / Dec 14 / Dec 21, 2026); Nasdaq per-symbol dividend histories; Yahoo v8 chart (`events=div`); Microsoft newsroom, Sep 15, 2026: https://news.microsoft.com/source/2026/09/15/microsoft-announces-quarterly-dividend-increase-7/ ; State Street 2026 distribution schedule via https://www.dividendvision.com/dividends/spy-dividend-calendar ; Invesco QQQ schedule via https://wallstreethorizon.com/qqq-dividend-calendar ; desk standard `~/workspace/hedge-desk-research/dividend-count-standard.md`.

**UNVERIFIED by name:** SPY Dec 18 distribution amount; SPY potential Dec 31, 2026 excise distribution (existence and amount); QQQ Dec 21 distribution amount; QQQ Dec 21 pay date; AAPL 14-year count (full run not re-verified vs Apple IR); NVDA "3 consecutive years" screener figures.

**Source-failure log:** Nasdaq `/api/quote/SPY/dividends?assetclass=etf` returned 0 rows (endpoint gap, not data absence) — SPY history verified via Yahoo v8 chart events instead. Nasdaq dividends calendar weeks Nov 30–Dec 21 returned rows but no watchlist names — expected (SPY/QQQ distributions scheduled but not yet declared; NVDA's Dec 2 declaration postdates the calendar's coverage); cross-checked via per-symbol histories and issuer schedules.

**Desk status: COMPLETE.**

---

## 3. Overnight Premium desk (IV)

**Question:** Is option premium rich or cheap vs trailing realized vol on the watchlist, and is any premium sale into a binary event? **Answer in one line:** IV sits below trailing 20-day realized vol on all six names, but the realized leg is jump-polluted on four of them and still carries the Nov 5 crash day on the other two — no clean "cheap premium" verdict and no rich-premium sell signal anywhere; no earnings inside either window.

### Freshness and the Sunday re-solve check (read first — it governs everything below)

- **IV-inputs file:** `~/workspace/hedge-desk-research/nightly/2026-11-28-iv-inputs.json`, `as_of` **2026-11-28T14:54:29-07:00** — **~22.5h old at run start (13:26 PT), WITHIN the 26h guard — usable, labeled STALE (Friday-close data)**. [FACT — file read this session]
- **Live Yahoo supplement pulled this session** (Sun 13:27–13:28 PT, same hardened cookie+crumb recipe, output `/tmp/iv-live/2026-11-29-iv-inputs.json`): nearest expiry **2026-11-30, DTE 1, still alive** (dies Mon 16:00 ET) — **the post-expiry guard does NOT trip today**; the Nov 27 expiry died Fri 16:00 ET and is correctly absent. [FACT]
- **The live pull is NOT new Sunday data — it is Friday's quotes re-solved.** Every name's live ATM IV scales off the Nov 28 file by the identical factor **≈1.2247 = √1.5** (SPY 1.2245, QQQ 1.2246, AAPL 1.2249, MSFT 1.2250, NVDA 1.2248, TSLA 1.2246). Six names, one factor = the same Friday quotes at a shorter DTE, exactly the Sentry W48 artifact. Realized vol is byte-identical between the two files (no new closes — market closed). **Authoritative IV levels below are therefore the Nov 28 file's Friday-close solves; the live pull is reported only as confirmation that quotes are unchanged.** [FACT — computed from both files this session]
- **Failover note:** both files carry `_failover: repo hedge_desk.data.options_failover unavailable (clone on a branch without it); legacy Yahoo-only options pull used`. Yahoo-only chain, no CBOE cross-check — a data-quality caveat, not a failed read. [FACT]

### IV snapshot — Friday Nov 27 close (STALE, ~22.5h) + Dec 18 term point (live Yahoo pull, same Friday quotes)

| Symbol | Spot (Fri close) | Fri day move | ATM IV Nov 30 (DTE 2) | ATM IV Dec 18 (DTE 19) | Term shape | RV20 (Oct 30–Nov 27) | IV/RV front | IV/RV Dec 18 | Max 1-day var share | Window |
|---|---|---|---|---|---|---|---|---|---|---|
| SPY | 728.32 | +1.62% | 16.53% | 21.63% | up | 32.81% | 0.50 | 0.66 | 27.27% | not contingent* |
| QQQ | 650.99 | +2.69% | 25.25% | 31.69% | up | 49.07% | 0.51 | 0.65 | 26.32% | not contingent* |
| AAPL | 358.54 | +0.83% | 18.18% | 24.12% | up | 28.51% | 0.64 | 0.85 | 45.37% | **WINDOW-CONTINGENT** |
| MSFT | 492.85 | +0.60% | 27.06% | 37.72% | up | 39.35% | 0.69 | 0.96 | 37.28% | **WINDOW-CONTINGENT** |
| NVDA | 150.49 | +0.80% | 58.64% | 71.79% | up | 130.67% | 0.45 | 0.55 | 59.02% | **WINDOW-CONTINGENT** |
| TSLA | 400.00 | +5.22% | 39.92% | 53.58% | up | 77.38% | 0.52 | 0.69 | 30.39% | **WINDOW-CONTINGENT** |

Sources: ATM IVs Nov 30 + RV20 + variance shares from the Nov 28 iv-inputs file; Dec 18 ATM IVs from live Yahoo v7 options `?date=` pulls this session (Yahoo's `?date=` response omits `expirationDate`, so ATM IV was computed directly from the returned chain: mean of call/put `impliedVolatility` at the strike nearest spot); spots/day moves from Yahoo v8 chart, last close 2026-11-27. [FACT]
\* SPY/QQQ are below the 30% rule threshold, so **not** window-contingent by the desk rule — but Nov 5 still drives 27.3%/26.3% of 20-day variance, more than a quarter from one day. Treat the "IV < RV" read as provisional, not clean. [INFERENCE]

### Stale-jump screen — what pollutes each window

- **SPY / QQQ:** Nov 5 crash day, 27.3% / 26.3% of variance. Below the 30% tripwire, but the day stays in the window through the **Dec 2 pull** and drops out on the **Dec 3 pull**; first clean-read run is **Dec 4**. [FACT — file + standing calendar]
- **AAPL / MSFT:** Nov 4 up-day, 45.4% / 37.3% — WINDOW-CONTINGENT. No clean IV-vs-RV verdict until the window rolls. [FACT]
- **NVDA:** Nov 23 (reinstatement week), 59.0% — WINDOW-CONTINGENT, and the most polluted window on the desk. NVDA's 130.67% RV20 is dominated by that one day; the 0.45 IV/RV ratio says nothing clean about whether 58.6% front IV is rich or cheap. [FACT]
- **TSLA:** 30.4%, just over the line — WINDOW-CONTINGENT (Nov 5). [FACT]

### Term structure

Upward-sloping (contango) on all six names: Dec 18 IV runs 1.22×–1.39× the Nov 30 IV. No front-month hump, which is consistent with **no earnings inside either window** — elevated front IV is not event IV. [FACT for the levels; INFERENCE for the no-hump reading]

### Straddle cross-check (CFA: convert the quoted straddle to IV before publishing a verdict)

Dec 18 ATM straddle (last-trade prices) inverted at r = 4%, T = 19/365, vs Yahoo per-option mean IV: SPY +2.8%, AAPL +1.3%, MSFT −2.4%, NVDA +3.2%, TSLA +2.8% — agreement. **QQQ is the exception: straddle-IV 34.8% vs per-option 31.7% (+9.8%).** The QQQ straddle's last trades (call 19.50 / put 21.71 at the same 651 strike) imply a $2.21 put-call parity gap vs S−K ≈ −$0.01 — but these are **last-trade prints, not live bid/ask quotes**, so the gap is a stale-print artifact, not a tradable parity violation; parity math still outranks the model, and on this data the model (Yahoo solver IVs) is the read while the straddle check is marked **INCONCLUSIVE for QQQ, agreement for the other five**. [FACT for the numbers; INFERENCE for the stale-print attribution]

### IV rank

**UNVERIFIED for all six names.** No free source of IV history was available to this run; no rank is published and none is guessed. Flag by absolute level only: NVDA front IV 58.6% / Dec 71.8% and TSLA 39.9% / 53.6% are elevated in absolute terms vs the rest of the watchlist — but both sit below their own (jump-inflated) trailing realized vol, so "elevated" is not "rich." [UNVERIFIED for rank; FACT for levels]

### Earnings inside the window

**None.** `next_earnings` is null for all six names in both the Nov 28 file and today's live pull, and Yahoo v7 quote `calendarEvents.earningsDate` returned empty for all six this session. No premium-into-a-binary-event avoid flag. Next earnings dates are the Earnings desk's calendar (expected late Jan for AAPL/MSFT/TSLA, late Feb for NVDA — **UNVERIFIED here, do not use**). [FACT for the two Yahoo reads; UNVERIFIED for the expected dates]

**Verdict — thesis:** No actionable premium edge today. IV < trailing RV everywhere, but the RV leg is not a clean benchmark on any name: four names are formally WINDOW-CONTINGENT and the other two still carry >26% of variance from Nov 5. A "cheap premium / buy vol" read would be built on a jump, not on a regime. **Evidence:** table above; √1.5 re-solve check proving no new Sunday data; straddle cross-check agreeing 5/6. **What would change it:** (1) the Dec 3 pull, when Nov 5 drops out of the 20-day window — the Dec 4 run is the first clean IV-vs-RV read for SPY/QQQ/TSLA; (2) a fresh vol regime (realized ex-jump printing above front IV for several sessions); (3) IV rank becoming verifiable from a sourced history. **Premium-selling note (value lens):** nothing is rich enough to sell into — front IV is below trailing realized on every name, and the names where the gap looks widest (NVDA, TSLA) are the ones where the realized leg is most polluted. No avoid-flag on earnings. Desk stance: **wait for the clean window; no new premium position is supported by today's read.** [INFERENCE]

**Source failures (classified):** Yahoo `?date=` Dec 18 fetch, first attempt: `RuntimeError: requested-expiry chain not in payload` on all six names — **transient/parse issue, not a dead end**: Yahoo's `?date=` response omits the top-level `expirationDate` field the hardened script keys on, while returning a full chain (262–413 calls). Retried with direct ATM-IV computation from the returned chain; succeeded 6/6. Note for the pull script: the pull-switch rollover path (`_pull_switch_rollover` → `_atm_iv_from_yahoo_res`) would trip on this same missing field if ever exercised live. [FACT] CBOE failover unavailable (repo branch lacks `hedge_desk.data.options_failover`) — **dead end for this run**, Yahoo-only. [FACT] IV history for IV rank: no free source found — **dead end**, marked UNVERIFIED. [FACT]

**Sources:** Yahoo v7 options (cookie+crumb): `https://query1.finance.yahoo.com/v7/finance/options/{SPY,QQQ,AAPL,MSFT,NVDA,TSLA}` and `?date=` variants, pulled Sun 2026-11-29 ~13:27–13:28 PT; Yahoo v8 chart, last close 2026-11-27; `~/workspace/hedge-desk-research/nightly/2026-11-28-iv-inputs.json` (as_of 2026-11-28T14:54:29-07:00); live-pull scratch artifact `/tmp/iv-live/2026-11-29-iv-inputs.json`; technique: `~/workspace/custom-skills/local-cfa-financial-analysis/SKILL.md` + `references/derivatives_options.md`.

**Desk status: DELIVERED — all six names covered, no desk failure. One open item: IV rank UNVERIFIED; QQQ Dec-18 straddle cross-check INCONCLUSIVE on stale last-trade prints.**

---

## 4. Open Quant/AI Model Lab

**Coverage (FACT, as of ~13:27–14:00 PT today):** arXiv q-fin has STILL posted no new announcement — the listing page and `/list/q-fin/new` both still top at Thu 26 Nov (10 new + 4 cross + 11 replacements, all accounted for in the Nov 26–28 runs); the API `submittedDate` range Nov 27–29 returns 0 q-fin submissions, and the newest q-fin submission overall is still 2611.34771 (2026-11-25T17:36:04Z) — the Thanksgiving lull continues into the weekend. Next run re-covers the Nov 26–30 window (Mon 30 Nov announcement). GitHub leg SKIPPED per the run brief's ban on GitHub operations — no new-repo discovery, no repo re-checks, no repo contents/license verification. All 5 new candidates scored with the repo module (`hedge_desk.research_intelligence.assess_source`, never hand-scored). All findings below are abstract-level (source-reported, UNVERIFIED beyond the abstract) per the evidence standard; no full papers were read.

### New candidates

| # | Candidate | Score | Disp. | Why |
|---|---|---|---|---|
| 425 | Alexiou/Bevilacqua/Hizmeri — "Uncovering the asymmetric information content of high-frequency options" (JBF 188, 107720, early online 2 May 2026, publ. Jul 2026; DOI 10.1016/j.jbankfin.2026.107720) | 56 | WATCH | **Run's top score.** Option realized semivariances + signed jumps from high-frequency option returns: negative (positive) semivariance and signed jump of OTM calls (puts) predict future variance, variance risk premia, and excess monthly returns; OOS vol-timing strategies gain up to 206bp/yr for risk-averse investors; SPY + 15 individual equities. Directly premium-desk relevant as a variance/VRP signal — but needs high-frequency options data the desk does not have free; no code link found. Scorer-run: PEER_REVIEWED, signal 4 / data 3 / impl 2 / risk 3 / cred 4, reproducible False. *What would change it: code/data release → test whether a signed-jump proxy built from daily chains (desk-feasible?) carries any of the paper's signal.* |
| 428 | Woitschig/West — "Bayesian Dynamic Modeling of Realized Volatility in Financial Asset Price Forecasting" (arXiv:2605.12099v1, 12 May 2026) | 53 | WATCH | RV-DLMs: dynamic gamma-process RV model inside Bayesian DLMs for prices/returns; conjugate-form sequential filtering, leverage/feedback via RV proxies; applied to S&P sector ETFs vs classical SV-DLM under strict sequential forecasting. A Bayesian sequential alternative to HAR for the desk horse race; sector-ETF application maps to SPY/QQQ. No code link in API record. Scorer-run: PREPRINT, signal 3 / data 3 / impl 2 / risk 3 / cred 4, reproducible False. *What would change it: code release → RV-DLM vs HAR on watchlist RV in the horse race.* |
| 427 | Eksi/Roy — "Stock Return Predictability of Realized-Implied Volatility Spread and Abnormal Turnover" (SSRN 5234112, posted 7 May 2025, rev 17 May 2026) | 51 | WATCH | RVol–IVol (VRP) predictability is biased in stocks with abnormal turnover: transitory order-flow shocks inflate realized vol without moving IV; replacing the martingale RV assumption with a mean-reverting RV model cuts the bias and lifts VRP-strategy returns +42%. Directly premium-desk relevant: the desk's IV-vs-realized verdicts rest on the same martingale RV proxy — abnormal-turnover days (e.g. NVDA Nov 23) are exactly where the verdict contaminates. No code link. Scorer-run: PREPRINT, signal 4 / data 3 / impl 2 / risk 3 / cred 3, reproducible False. *What would change it: full paper read — mean-reverting RV estimator spec; test whether turnover-flagging changes any current watchlist verdict.* |
| 426 | Lu — "Navigating IV: Options Trading Strategy in Earnings Season" (SSRN 6710818, posted 4 May 2026) | 48 | WATCH | 30 stocks, Q1 2020–Q4 2025: short-vol beats long-vol around earnings; short strangles strongest on total/average PnL, win rate, Sharpe; IV filters, spread limits, clustering improve long-vol; LEAPS and capped-risk weak. Noted 2026-11-19, first ledgered today. Earnings-desk relevant — but note the tension: it says short strangles win *on average* across 30 stocks, while the desk's stance is about single-name watchlist risk into a binary event. No code link. Scorer-run: PREPRINT, signal 3 / data 3 / impl 2 / risk 3 / cred 3, reproducible False. *What would change it: full paper — entry/exit rules + regime conditioning; does the edge survive the desk's own window-contingent screen?* |
| 429 | Wang/Jin/Wang — "Volatility Persistence and Multi-Horizon Expected Shortfall: KL-Constrained Risk Bounds" (Entropy 28(12), 1289, published 22 Nov 2026) | 43 | ARCHIVE | Two-state Student-t regime model vs GARCH-t/GJR-GARCH-t on 12 US industry portfolios: 1- and 5-day gains over independent Student-t mixture survive BY adjustment; 10-day 99% ES rises 13.95% → 14.23%/14.68% under KL budgets 0.01/0.05 nats. Risk-measurement paper: multi-horizon tail capital under vol persistence, no desk input (no vol forecast, no premium signal, no earnings/dividend transfer). CORRECTION vs first read: the Zenodo record 23697620 (Data_Code.zip) surfaced in search is a DIFFERENT single-author working paper ("Stochastic Ordering and Sensitivity Bounds…", Wang only — verified via Zenodo API: title, creators, files) — not this paper's code deposit; reproducibility NOT established for this article. Scorer-run: PEER_REVIEWED, signal 2 / data 3 / impl 2 / risk 3 / cred 2, reproducible False. *What would change it: nothing short of a desk-usable transfer — archived on band discipline.* |

**Verdict:** No TEST/INTEGRATE movement (run max 56). The most decision-relevant item is #427: the desk's IV-vs-realized verdicts use the same martingale RV proxy the paper shows is biased on abnormal-turnover days — worth a full-paper read before the next verdict on a turnover-contaminated name. #425 is the strongest new signal (peer-reviewed, SPY, 206bp OOS) but is blocked on high-frequency options data the desk does not have free.

### Replacements & re-checks
- Replacements (same 11 as Nov 28): #209 still v3, #330 still v2, #343 still v3 — no movement, all confirmed via arXiv API `id_list`; 2611.20589 WITHDRAWN (already recorded Nov 27). No other replacement touches a ledgered item.
- Re-checks via arXiv API `id_list` (two batches, ~40 items): #4 (v1), #9 (v2), #13 (v1), #14 (v3), #15 (v1), #20 (v2), #21 (v3), #25 (v4, 2026-11-10), #30 (v3), #31 (v3), #255 (v2, 2026-11-20), #257 (v2, 2026-11-12), #312 (v1), #331 (v1), #332 (v1), #333–#337 spot set (all v1), #339–#342/#344–#351 (all v1), #352–#357 (all v1), #361–#368 spot set (all v1), #410 (v1), #416 (v2, 2026-11-25), #417 (v2, 2026-11-25), #418 (v1) — **zero version movement**, all stay WATCH/ARCHIVE as recorded.

### Triage exclusions (no ledger rows)
- Lee et al SSRN 7576359 (hybrid-GNN RV forecasting) — secondary summary only, abstract not read at source; follow up.
- Peng/Abdelfattah sector-vol paper — primary source STILL not verified after a third search (bioengineer.org summary only, no venue/ID/date); follow up, no row.
- Tinbergen "Option Pricing of Earnings Announcement Risks" — DP identity/date still not verified at source this run.
- JBF vol-spread paper — already excluded 2026-11-27.
- Parrella/Wu #418, Ammon/Heinz #410, Konstantinidis #421 re-surfaced by search — already ledgered, not duplicates.

### Ledger state
Rows #425–#429 appended and verified on disk; Jidoka log entry appended. Ledger now ends at #429: dispositions TEST 8 / WATCH 232 / INTEGRATE 11 / ARCHIVE 176 (428 rows; pre-existing gap #246 still missing, not renumbered).

**Sources:** arXiv listing `https://arxiv.org/list/q-fin/recent` and `/list/q-fin/new` (read at source, still Thu 26 Nov); arXiv API `https://export.arxiv.org/api/query` (submittedDate range + id_list batches); SSRN abstract pages 6710818, 5234112 (read at source); Edinburgh Research Explorer + RePEc for JBF 188/107720 (DOI 10.1016/j.jbankfin.2026.107720); MDPI Entropy 28(12) 1289 (read at source); Zenodo API record 23697620 (verified: different title/authorship). As-of: Sun 2026-11-29 ~13:27–14:00 PT.

**Desk status: COMPLETE.**

---

## 5. Weather/War/Logistics Futures Event desk

**Run time ~13:26 PT (16:26 ET). Markets closed; no Nov 26 trade (Thanksgiving). Globex reopens Sun 18:00 ET — not yet open at run time, so no Sunday reopen print exists yet.**

### Futures snapshot — Friday Nov 27 closes (Yahoo Finance v8 chart, UA-only pull, this session)

| Series (contract) | Fri Nov 27 | Fri Nov 20 | Week chg* | Fri day move† |
|---|---|---|---|---|
| Brent, Jan 2027 (ICE) | $95.44 | $92.57 | **+3.10%** | −1.17% (vs Thu $96.57) |
| WTI, Jan 2027 (NYMEX) | $83.08 | $83.98 | **−1.07%** | −0.72% (vs Wed $83.68) |
| Nat gas (NYMEX) | $3.491 | $3.41 | **+2.38%** | +6.79% (vs Wed $3.269) |
| Gold (COMEX) | $3,668.50 | $3,515.40 | **+4.36%** | +3.75% (vs Wed $3,535.80) |
| E-mini S&P (ES=F) | 7,308.25 | 6,935.00 | **+5.38%** | — |
| E-mini Nasdaq (NQ=F) | 26,765.00 | 25,126.50 | **+6.52%** | — |

\* Simple % change, (new − old)/old, same contract, Fri-to-Fri closes named above. † No Thursday session (Thanksgiving); "Fri day move" is vs the last traded close (Wed Nov 25 for WTI/nat gas/gold, Thu Nov 26 for Brent — Brent traded Thu while US markets were closed).

**Basis trap — read before using any screen:** Yahoo's `BZ=F` continuous series already rolled to the **February** contract: its Nov 27 close prints $90.84, and a naive Yahoo week read shows Brent "−1.87%" (92.57 → 90.84). That is a contract change, not a price move. The **January** contract — the one that settled Friday — closed $95.44, **+3.10%** on the week. January expires Mon Nov 30; from Tuesday most screens quote February ($90.84 Fri). Term structure: Jan $95.44 vs Feb $90.84 = **$4.60 backwardation** — the prompt contract carries a steep war-risk premium. Brent–WTI spread (Jan–Jan): **$12.36**. [FACT — Yahoo v8 chart closes + CNBC/Reuters via Barron's/FinanceFeeds]

**Wrong-base corrections in weekend roundups (do not carry forward):** one commodities weekly printed WTI −0.16%, Brent −1.24%, nat gas +6.82%, gold −0.46% — all use wrong base closes (Nov 19 or Wed Nov 25 instead of Fri Nov 20). Recomputed Fri-to-Fri above supersedes them.

### Catalyst triage

| # | Catalyst | Fact vs inference | Futures-curve read | Desk relevance |
|---|---|---|---|---|
| 1 | **OPEC+ met Sun Nov 29 (virtual), postponed 2027 quotas** — seven members (Saudi, Russia, Iraq, Kuwait, Kazakhstan, Algeria, Oman) kept official targets in place until the **June 6, 2027** meeting; capacity-assessment consultations run to end-March, final 2027 levels decided in June "or earlier." Iraq rejects consultants' <5.0M b/d assessment, claims 5.2M b/d. UAE left OPEC+ May 1. OPEC+ output 27.16M b/d in Oct vs 28.63M in Feb (pre-Iran-war). [FACT — Barron's, Sun Nov 29, incl. RBC's Helima Croft and Rystad's Jorge Leon] | FACT: targets held, decision deferred to June. INFERENCE: deferral = no supply surprise for Q1; the June decision is the next real supply event. | Curve agrees: steep $4.60 Jan–Feb backwardation prices near-term tightness/risk, not a Q1 glut. A rollover was the expected outcome, so Monday's open turns on the statement's wording on capacity, not the hold itself. | Energy-cost input to equities; no direct watchlist earnings link. Watch Feb Brent at the Mon open for the market's verdict on the deferral. |
| 2 | **Houthi strikes on Saudi energy infrastructure, Nov 25–26** — projectile hit Aramco's **Jazan refinery** (400k b/d, Red Sea coast) Nov 26: 1 Nepalese worker killed, several wounded, some operations temporarily halted, fire brought under control (Saudi Energy Ministry via Reuters/Al Jazeera). Houthis claimed a Ras Tanura strike Nov 25; coalition says 4 drones intercepted there, refinery hit unconfirmed. Houthis also hit East-West Pipeline pumping stations Nov 17 (pipeline moves ~4M b/d to Yanbu, bypassing Hormuz). IRGC claims 2 tankers hit mines near Hormuz Nov 26, incl. a supertanker with 2M+ bbl. **No major new attack reported since Nov 26** (sourced log, Nov 29). [FACT — Saudi Energy Ministry/Reuters via Al Jazeera; Ras Tanura hit = UNVERIFIED, claim vs interception only] | FACT: Jazan hit + casualty + partial halt. INFERENCE: the $89.37 → $96.57 Mon→Thu Jan-Brent run (+8.1%) was the market pricing Red Sea-export risk, since the strikes hit the Hormuz-bypass route itself, not just Gulf shipping. SPECULATION: whether attacks escalate to Yanbu loadings — no evidence either way this weekend. | Brent +3.10% w/w while WTI −1.07% w/w: the premium is Brent-specific (Atlantic/Gulf risk), not a global demand signal. Backwardation confirms prompt-risk pricing. | Direct read-through to crude-linked inflation pressure and to the Dec 9 Fed decision backdrop (Desk 7). No watchlist name is directly exposed except via energy costs and NVDA's Gulf-adjacent supply chain (see #4). |
| 3 | **Strait of Hormuz still choked** — Iran closed the strait Feb 28 after US–Israeli strikes; IRGC claims tankers hit mines daily in November on the southern corridor; Windward counted **3 vessels crossing on Nov 20** (1 inbound, 2 outbound). OPEC+ Sun statement stressed "safeguarding international maritime routes" and said shipping/insurance disruption costs are ~**one-third of the commodity's value**. Love&Peace PortWatch week 22 (Nov 13–19) showed 1.69% recovery, 344,598 tonnes, 14 transits — still a trickle vs the 2.91M t/day baseline. [FACT — Windward via trade press; OPEC+ statement via Barron's; PortWatch = prior desk record] | FACT: flows remain severely restricted. INFERENCE: the blockade, not OPEC+ quotas, is the binding oil variable near-term (RBC Croft: "we do not envision an imminent end to the Iran war… more consequential… than OPEC+ decisions"). | Persistent backwardation + Brent–WTI $12.36 spread price a durable Gulf disruption premium. | Watchlist link is macro: sustained $95 Brent + disrupted shipping = inflationary headwind into Dec 4 payrolls/Michigan and the Dec 9 FOMC. |
| 4 | **Ukraine peace track — Zelenskyy rejects US deal terms, Abu Dhabi talks start Tue Dec 1** — Zelenskyy told Al Jazeera Sun Nov 29 he rejects the US-mediated proposal as making Ukraine "pay for Russia's war," but offered a ceasefire along current front lines. Two-day talks open Tue in Abu Dhabi (US, Ukraine, EU, NATO, Germany, France, Italy, UK; France representing Europe). Russia escalated strikes meanwhile: 115 missiles, ~1,900 guided bombs, 3,000+ drones this week per Zelenskyy; ISW assesses Moscow's delegation (Medinsky, Ushakov et al.) is built to stall. [FACT — multiple secondary reports of the Al Jazeera interview and the talks schedule; primary Al Jazeera text not directly read this session] | FACT: rejection + counter-offer + talks date. INFERENCE: no ceasefire premium to price out of energy Monday; a front-line freeze would be the first de-escalation signal. SPECULATION: whether Moscow accepts a freeze — no evidence. | No Ukraine-risk relief priced in: Brent held $95.44 into the weekend. A freeze headline Tue–Wed would be the first reason to expect prompt Brent to soften. | Energy/grain curves (wheat, nat gas) are the transmission; no direct watchlist earnings link. |
| 5 | **EIA Weekly Petroleum Status Report, released Wed Nov 25 (week ended Nov 20)** — commercial crude **+1.1M bbl to 418.9M bbl**, third straight weekly build; gasoline +1.7M, distillates +0.7M; Cushing **−0.5M to 25.6M** (draw while national built); SPR **−2.9M to 273.5M**. Stocks ~3% below the 5-yr average. [FACT — EIA via Morningstar/Dow Jones, WSJ, Rigzone; cross-checked across 4 outlets] | FACT. Note a **conflict, not a consensus**: the build was reported as "below expectations of ~2M" in one outlet and "vs Reuters poll 1.5M" in another, while the Dow Jones forecast table printed **1.1M — exactly as reported**. Do not carry a single "missed expectations" number as FACT. INFERENCE: the build did not move the market — geopolitics overrode a soft fundamental print. | Futures ignored the build: Brent rallied into the weekend on strike news. Curve still backwardated — fundamentals (rising US stocks) vs geopolitics (Gulf risk) point opposite ways; geopolitics is winning. | Next EIA: **Wed Dec 2, 10:30 ET**. |
| 6 | **USDA: next WASDE Thu Dec 10, 12:00 ET** (with Crop Production). Last WASDE Nov 10: world corn ending stocks 281.94 Mt, wheat 280.82 Mt, soybeans 123.50 Mt; US corn 15.89B bu @ 179.6 bu/acre, soybeans 4.57B bu @ 53.3 bu/acre. Nothing new this weekend. [FACT — usda.gov schedule; Nov 10 figures per USDA WASDE-677] | FACT (date + last print). | Grain curves quiet into Dec 10; no fresh catalyst this run. | Calendar item only. |
| 7 | **NVDA overhang — carried background, no fresh weekend development found.** FT-reported halt of AI-server shipments to Malaysia/Singapore/Thailand/Indonesia under the Nov 19 BIS rule (90-day licensing window to ~Feb 17; whether temporary = UNVERIFIED); Huang testifies **Dec 1**; S&P NVDA AA on CreditWatch Negative (likely one notch to AA−, 90 days). [FACT — prior verified record; no new source this session] | No new fact this weekend; do not re-trade it until Dec 1 testimony or a BIS/Dell/Supermicro statement lands. | NQ +6.52% w/w says the market has so far treated this as governance noise, not a demand break — INFERENCE, and fragile into Dec 1. | NVDA is the watchlist name most exposed to this desk's catalysts (export controls + testimony). |
| 8 | **Section 301 tariff determinations vs 14 economies (Nov 25)** — carried background; no fresh weekend development found. [FACT — prior record] | — | — | Watch for retaliation headlines into the Mon open. |

### Monday-open setup

- **Globex reopens Sun 18:00 ET** — first prints to watch: Feb Brent (new front month after Jan expires Mon Nov 30), WTI, ES/NQ. At run time no reopen print exists; do not quote one.
- **Jan Brent last trading day Mon Nov 30** — contract-roll noise possible on screens quoting Jan vs Feb.
- **Calendar ahead:** EIA Wed Dec 2 10:30 ET; JOLTS **Tue Dec 1** (corrected date); claims Dec 3; payrolls + Michigan prelim Dec 4; NVDA/Huang testimony Dec 1; Abu Dhabi Ukraine talks Tue–Wed Dec 1–2; WASDE Thu Dec 10 12:00 ET; OPEC+ next decision June 6, 2027.
- **Equity futures context (Fri closes):** ES +5.38% / NQ +6.52% w/w — a sharp rebound week off the Nov 20 lows, led by the NVDA governance reversal. The desk's catalysts cut against that tape only via energy: crude risk premium rising while US stocks build is a stagflationary tint, not a growth signal.

**Verdict — thesis:** The oil market is pricing war risk, not fundamentals — Brent +3.10% w/w and $4.60 backwardation against a third straight US inventory build and a deferred OPEC+ decision. **Evidence:** Jazan strike (confirmed, with casualty) + Hormuz at ~3 transits/day + OPEC+ punting 2027 quotas to June; EIA build ignored by the curve. **What would change it:** (a) a front-line freeze agreed in Abu Dhabi Tue–Wed → prompt Brent softens, backwardation narrows; (b) a new strike on Yanbu loadings or the East-West Pipeline → Brent breaks above the $96.57 Thu high; (c) Dec 2 EIA showing a draw vs the 5-yr-average draw of ~2.2M bbl → fundamentals join geopolitics on the tight side. A quiet Monday (rollover + no new attack) leaves the $92.57–$96.57 range intact. **Desk relevance to the watchlist:** no direct earnings catalyst; the live wires are NVDA (Dec 1 testimony + BIS licensing window) and the energy-inflation read into the Dec 9 FOMC. Nothing in this desk's coverage argues a premium-selling opportunity or a watchlist entry — the only tradeable signal is the crude backwardation itself, which is a futures-market fact, not a watchlist setup.

**Sources (all accessed Sun Nov 29, 2026, ~13:26–13:45 PT unless noted):** Yahoo v8 chart (query2.finance.yahoo.com), UA-only pull this session — BZ=F, CL=F, NG=F, GC=F, ES=F, NQ=F daily closes Nov 17–27; Barron's, "OPEC Meets But Delays Setting 2027 Production Goals" (Nov 29) — https://www.barrons.com/articles/opec-oil-2027-production-goals-d57a2fe5 ; FinanceFeeds, "Brent Crude Price $95.44" (Nov 29) — https://financefeeds.com/brent-crude-oil-price-95-44-sunday-opec-plus-set-to-hold-q1-2027-output-bull-98-bear-92-57/ ; Strategic Energy Map sourced log (Nov 29) — https://strategicenergymap.org/events/ ; EIA Weekly Petroleum Status Report via Morningstar/Dow Jones (Nov 25, 11:25 ET) — https://www.morningstar.com/news/dow-jones/202611255350/us-crude-oil-stockpiles-rise-for-third-straight-week ; Rigzone — https://www.rigzone.com/news/usa_crude_oil_stocks_rise_week_on_week-27-nov-2026-185190-article/ ; USDA WASDE schedule — https://www.usda.gov/about-usda/general-information/staff-offices/office-chief-economist/commodity-markets/wasde-report ; Ukraine: WSNext (Nov 29) — https://wsnext.com/zelenskyy-rejects-us-backed-peace-deal-over-war-costs/ .

**Source failures / gaps:** None material: Yahoo chart pull succeeded for all six series; all news sources returned. Two items flagged, not failed: (1) EIA "expectations" conflict (2M vs 1.5M vs 1.1M forecast) — reported as a conflict, no single number labeled FACT; (2) the Al Jazeera Zelenskyy interview is carried from multiple secondaries — primary text not directly read; if the parent needs it as a headline FACT, open Al Jazeera directly. Ras Tanura refinery hit remains UNVERIFIED (Houthi claim vs coalition interception claim only).

**Desk status: COMPLETE.**

---

## 6. Box/Parity Observer

**Bottom line: nothing material and new this week — parity is holding in listed index options, and no new index-methodology announcement has landed since Oct 23. Two watch items carry forward (both previously known, with dated milestones ahead).**

### 1. Parity status: holding — no violation reported

- **FACT:** Saxo's daily Options Briefs (Nov 2–6, 2026) checked put-call parity on the 18 Nov VIX/SPX options each day and found it in line with the VIX futures settlement every time (e.g. Nov 5: parity-implied 17.73 vs 17.74 settlement; Nov 6: 24.55 vs Thursday's settlement — "the series has not rolled"). No parity break was reported in any of the four briefs.
  - Sources: https://www.home.saxo/en-sg/content/articles/options/a-day-priced-like-a-month---options-brief---2-november-2026-02112026 ; https://www.home.saxo/content/articles/options/blue-wave-meets-a-one-day-premium---options-brief---4-november-2026-04112026 ; https://www.home.saxo/en-sg/content/articles/options/vote-premium-drains-from-the-front---options-brief---5-november-2026-05112026 ; https://www.home.saxo/content/articles/options/eight-times-the-priced-move---options-brief---6-november-2026-06112026
- **FACT:** An independent SPX box-spread measurement (Solvinc, data pulled Nov 12, 2026 from CBOE's free delayed feed, 31,016 contracts) found box-implied financing rates of **3.86% at the short end** rising to **5.16% at 435 days**, vs ~5.39% first-tier Interactive Brokers margin — a thin, orderly term structure, not a dislocation. Its naive box scan first produced impossible rates (−95.66% to +186% APR), which the author traced to stale delayed quotes and fixed with a put-call-parity regression — i.e. apparent "violations" were measurement artifacts, consistent with the desk rule that parity math outranks the screen.
  - Source: https://blog.solvinc.io/posts/box-spread-financing-spx-rate-scanner/
- **INFERENCE:** No actionable parity violation exists for the watchlist (SPY, QQQ, AAPL, MSFT, NVDA, TSLA) this week. Per the technique standard, any screen that disagrees with C − P = S − PV(K) should be treated as a data/quote error until proven with live quotes.
- **UNVERIFIED:** No fresh (Nov 27–29) box-rate print was pulled this run; a live box-rate page (Frenzy Capital) shows 3-mo 4.71% / 6-mo 4.88% / 1-yr 5.02% / 2-yr 5.06% but with no visible as-of timestamp in the fetched text, so those levels are not carried as FACT. Source: https://www.frenzycap.com/box-spreads

### 2. Index methodology: no new announcement — Dec 4 / Dec 21 milestones ahead

- **FACT:** S&P Dow Jones Indices announced Oct 23, 2026 (not new this week) a Growth/Value methodology overhaul for the S&P U.S. Style Indices, effective before the open **Mon Dec 21, 2026** at the annual reconstitution: growth drops 12-month price momentum (now 3-yr EPS change + 3-yr sales growth only); value moves to intangibles-adjusted book-to-price, blended trailing + forward-1yr earnings-to-price, sales-to-price retained, and adds free-cash-flow-to-price (excluded for real estate, banks, insurers and certain financials). **S&P 500 parent admission criteria are unchanged.** Pro-forma constituent files reach clients **Fri Dec 4, 2026**. Bloomberg Intelligence's James Seyffart estimated ≥$375B in passive funds track the affected gauges.
  - Sources: https://www.tradingview.com/news/benzinga:b353d12e7094b:0-s-p-changes-the-rules-here-s-new-value-vs-growth/ ; https://www.tradingview.com/news/cnbctv:efc13bb28094b:0/ ; https://www.nextfin.ai/en/news/growth-value-stocks-reshuffle-sp-new-rules-cef5ee6160
  - Caveat: corroborated by multiple independent secondary reports citing the Oct 23 S&P DJI release; the primary S&P DJI release itself was not opened directly this run.
- **INFERENCE:** Watchlist relevance is indirect but real: AAPL, MSFT, NVDA, TSLA are S&P 500 growth-leaning names, so the Dec 21 reconstitution can shift style-ETF holdings (IVW ~$77B, SPYG ~$57B, IVE ~$50B per Benzinga) and year-end rebalancing flows — a flow event to watch, not a parity event. No action for this desk before the Dec 4 pro-forma files.
- **FACT (reported, secondary):** FTSE Russell is separately consulting on its growth/value 50/50 split, with that consultation closing **Dec 11, 2026**; no decision announced. Source: https://www.tradingview.com/news/benzinga:b353d12e7094b:0-s-p-changes-the-rules-here-s-new-value-vs-growth/

### 3. Published parity analysis — background, not new

- **FACT:** "The Cost of a Free Lunch: Evidence from U.S. Derivatives Markets" (Useong Shin, Sogang; Aug 24, 2026) finds quoted put-call parity residuals vs traded futures near zero in SPX/RUT options, but a systematic option-implied carry gap vs OIS (sample median ≈37bp, >98% positive) — an implementation/funding wedge, not an exploitable price-space violation. No new edition since August; noted for the record, not a fresh signal. Source: https://arxiv.org/html/2604.19604
- Crypto-only parity scans (OptionsLab, Jul 13, 2026 scan) show median PCP edge negative after crossing the spread — parity tight; out of scope for this equity watchlist. Source: https://www.optionslab.ai/research/two-leg-vs-put-call-parity-arbitrage

**Verdict — thesis:** Listed index parity is intact; the only methodology event on the calendar is the already-announced S&P style overhaul. **Evidence:** Four consecutive Saxo parity checks in line with settlement; orderly Nov 12 SPX box curve (3.86%–5.16%); no new S&P DJI or Nasdaq-100 methodology release in the Nov 23–29 window (searched). **What would change it:** a parity residual vs futures settlement outside the bid-ask band on SPX/SPY options, a new S&P DJI / Nasdaq methodology release, or the Dec 4 pro-forma files showing a large watchlist-name style migration. **Disconfirming evidence checked:** searched for Nov 27–29 parity/box-spread news and for new index-methodology docs; nothing material surfaced beyond the items above.

**Desk status: COMPLETE.**

---

## 7. Bonds & Rates desk (Desk 7)

**Tally: 5 HIKE / 0 CUT / 5 NEUTRAL — unchanged from Fri Nov 27. Dec 9 25bp hike call HOLDS.**

**Sunday session — no new FRED prints beyond Fri Nov 27.** Latest data as-of: yields/SOFR Nov 25, DFF/HY OAS Nov 26, breakevens Nov 27 (FRED). Markets closed Thu Nov 26 (Thanksgiving); Fri Nov 27 half-day. No new indicator print since the Nov 28 package; every read below was re-pulled this session and verified unchanged.

### Sentry W48 F1–F5 status — STILL OPEN, checked in source this session

All five findings remain open in the code (`rates_desk.py:383` still emits the unsigned `str(ff − ff_earliest)` with no baseline date/level in the output; no `DFEDTARU/L` fetch anywhere in the module; `candidates.py:278` still reads `treasury_10y_yield`, a key the module never writes; `as_of` still defaults to wall clock — today's output says `2026-11-29` while observations end Nov 25/26; `curve_slope`/`spread_10y_2y_points` still carry the unit mix). **However, this week every affected number is independently verifiable from direct FRED pulls, so nothing below is laundered from the module:**

- **Fed-funds change (F1/F2):** DFF is flat **3.88% every day Sep 25 → Nov 26** [FACT — direct FRED pull this session]. Signed change over the 60-day window = **0.00pp, baseline Sep 30 3.88%** — verified arithmetic, not the module's unsigned string. Target-range cross-check (mine, not the module's — F2): **DFEDTARU 4.00% / DFEDTARL 3.75%** [FACT, FRED], EFFR 3.88% sits mid-range; no policy move, no drift to distinguish. DFF vs EFFR cross-check (F7, mine): both 3.88% — agree.
- **Curve slope (F3):** module `curve_slope` "0.030000" is **NOT cited**. It equals (4.85 − 4.61) ÷ 8 = 0.03 **pp per year of tenor** — a slope, not the spread. Module `spread_10y_2y_points` "24.00" is basis points mislabeled "points". The 2s10s spread below is **arithmetic: +24bp**, label corrected.
- **F5** has no desk impact this run (macro-feed candidate drop is a pipeline matter, not a rates number); **F4** manifests as `as_of` 2026-11-29 vs data Nov 25/26 — the run-date label is not the data date.

### Rates table (module pull this session, every value cross-checked against direct FRED CSV pulls — all match exactly)

| Series | Level | As-of | Change |
|---|---|---|---|
| Fed funds (DFF) / EFFR | 3.88% / 3.88% | Nov 26 / Nov 25 | Flat all week (3.88% Nov 23–26); flat since Sep 25 — FACT (FRED) |
| 2Y (DGS2) | 4.61% | Nov 25 | −2bp vs Nov 24 (4.63%) — FACT |
| 10Y (DGS10) | 4.85% | Nov 25 | −6bp vs Nov 24 (4.91%) — FACT |
| **2s10s slope** | **+24bp** | Nov 25 | **Narrowed 4bp** vs +28bp Nov 24 — bull-flattening into the holiday — FACT (arithmetic, FRED) |
| SOFR | 3.95% | Nov 25 | vs EFFR 3.88% → **+7bp funding spread**, widened from +4bp Nov 23, +6bp Nov 24 — FACT |
| 13W bill (^IRX, Yahoo) | 4.15% | Nov 27 | Flat (4.17% Nov 24) — front-end anchor, labeled 13W not 2Y — FACT |

**Friday cross-check (Yahoo v8 chart, verified in-session Nov 28; no new print Sunday):** ^TNX (10Y) closed Fri Nov 27 at **4.94%**, +9bp vs Wed Nov 25 (4.85%) — FACT, as-of Nov 27. FRED DGS has not printed Nov 27, so no mixed-date slope is computed; if the 2Y held, Friday's move re-widens the slope — UNVERIFIED until a Nov 27 2Y print lands. ^FVX (5Y, never 2Y) 4.75% Nov 27 vs 4.66% Nov 25.

### Core-indicator table (10 indicators, trigger-scored — all reads re-pulled this session, none changed since Nov 28)

| Indicator | Today's read (source + as-of) | Signal | Broker POV — discount rate / margin of safety |
|---|---|---|---|
| Core PCE (PCEPILFE, BEA via FRED) | **Oct: y/y +3.26%, m/m +0.29%** (131.312; Sep revised 130.929; Oct-25 base 127.165) — FACT, FRED pull this session | **HIKE** | Hotter, not softer: y/y up from Sep's +3.14% (revised). Anchor the discount rate to the higher regime; the target variable is moving away from 2%, not toward it. |
| Breakevens (T5YIE / T10YIE, FRED) | **2.16% / 2.15%** Nov 27 (vs 2.13%/2.12% Nov 25) — FACT | NEUTRAL | Anchored; no credibility crisis. Room for 25bp, not a forced 50bp. Tripwire stays 2.75%. |
| Michigan expectations (MICH, U-M) | **Nov final 3.7%** yr-ahead (manual U-M read, verified Nov 24; FRED MICH still lags at Oct 4.7% — FACT on the lag) | **HIKE** | Only 20bp above the 3.5% tripwire. A Dec 4 prelim below 3.5% flips this NEUTRAL — the single most flippable HIKE line. |
| Payrolls 3-mo avg (PAYEMS, BLS via FRED) | **+137k** (Aug +186k, Sep +60k, Oct +165k; levels 158,882 / 159,068 / 159,128 / 159,293) — FACT | NEUTRAL | Rule as written: below the +150k HIKE line. One +165k print is noise; the average is the signal. Next print Dec 4. |
| Initial claims 4-wk avg (ICSA, DOL via FRED) | **196k** (w/e Nov 21: 189k; Nov 14: 202k; Nov 7: 202k; Oct 31: 191k) — FACT | NEUTRAL | No deterioration; the fast labor signal is quiet. Watch line is 300k. Next print Dec 3. |
| Job openings (JTSJOL, BLS via FRED) | **7,523k, Sep 2026** (Jul 7,335k → Sep +188k over 3 mo) — FACT, no new print | **HIKE** | Demand has not rolled over; rules out the "labor is cracking" hold case. Oct JOLTS **Tue Dec 1** (see correction below). |
| Real GDP (GDPC1, BEA via FRED) | **Q3 +4.3% annualized** (24,665.201 vs Q2 24,408.011) — FACT, Nov 25 revision confirmed | **HIKE** | Above-trend growth removes the "restraint is biting" objection. Backdrop, not trigger. |
| Housing starts (HOUST, Census via FRED) | **Oct 1,309k, +9.9% m/m** (Sep 1,191k revised, Aug 1,280k, Jul 1,369k); **Jul→Oct −4.4%** — FACT | NEUTRAL | **Borderline hold of the Nov 18 flip:** the −4.4% 3-mo change sits just 60bp inside the −5% CUT tripwire, and Oct rebounded hard. A weak Nov print or a downward Oct revision flips this back to CUT — the hold argument's only live evidence. |
| HY OAS (BAMLH0A0HYM2, ICE BofA via FRED) | **3.77% Nov 26** (flat vs Nov 25; 3.72% Nov 24) — FACT | NEUTRAL | **The line to watch, unchanged:** still +57bp since Nov 12 (3.20%). No stress yet (tripwire 5.00%), but the drift is the only credit deterioration in the set. |
| FOMC vote & guidance | Oct 28: held 3.75–4.00%, **10–2, Cook + Hammack dissenting for +25bp**; "Inflation remains elevated" — FACT. **Fed blackout began Sat Nov 28, runs through Dec 10** — no new guidance can arrive before the decision [FACT, search-verified this session] | **HIKE** | Weight the vote above any single print: two dissents for an immediate hike is the Committee stating its lean. Final pre-decision guidance stands: Nov 18 minutes (almost all participants saw further hikes appropriate; two officials suggested >25bp in Dec), Waller Nov 20 (50bp "should be considered"), Williams Nov 23 ("inflation simply too high"), Jefferson Nov 19 (AI buildout pressuring demand). The guidance line is now frozen until Dec 9. |

**Correction carried forward — JOLTS date:** Oct JOLTS lands **Tue Dec 1, 10:00 ET**, not ~Dec 2 as prior packages said [FACT — BLS release schedule, bls.gov, verified this session]. Claims Dec 3 (Thu, weekly); Nov payrolls + Michigan prelim Dec 4 (Fri 8:30 ET); Nov CPI Dec 10 (after the decision — cannot change December).

### Market pricing vs the indicator read

- **Kalshi, DIRECT API pull this session** (`api.elections.kalshi.com/trade-api/v2/markets?event_ticker=KXFEDDECISION-26DEC`, Sun Nov 29 ~13:35 PT): 25bp hike **$0.93** (bid/ask 0.93/0.94, prev 0.93 — unchanged vs Nov 28); >25bp **$0.02** (prev 0.03, −1¢); hold **$0.04** (prev 0.04); cuts $0.01 each. **Total hike $0.95** (vs $0.96 Nov 28) — 1¢ softer, entirely the tail. Sum of lasts $1.01 (1¢ over-round) — FACT.
- **CME FedWatch: UNVERIFIED by direct read** (embedded app, no public text API). Secondhand reads converge at **~97–98% for 25bp**: 98.1% (Stocktwits, ~Nov 26, up from 93.5% a week earlier), 97.8% (Odaily, Nov 25), 98.6% tracker (Nov 28). **Disagreements named:** futures price the exact 25bp outcome ~5pp hotter than Kalshi's $0.93, and imply ~0% for a 50bp move vs Kalshi's $0.02 tail — both agree on direction (hike), neither prices a hold above 4% or any cut above 1%. Beyond December, futures price **64% odds the range is at least 50bp higher (4.25–4.50%) after the Jan 27, 2027 meeting** — the pace question, not the December direction, is where the market's real debate sits. No indicator rule distinguishes 25bp from 50bp, and the market's 50bp tail ($0.02) agrees — size is the open question, not direction.
- **Indicators vs markets: agree.** 5 HIKE / 0 CUT / 5 NEUTRAL, Kalshi total hike $0.95, futures ~98% — direction consensus, size unresolved.

### Verdict

- **Thesis:** 25bp hike Dec 9. The target variable (core PCE, y/y 3.26%, m/m +0.29%) is hot and getting hotter; labor shows no deterioration on any kept read (claims 196k, payrolls +137k, openings +188k over 3 mo); growth runs 4.3%; the Committee already has two dissents for an immediate hike and its minutes record two officials open to more than 25bp; guidance is now frozen by blackout. Markets price it at $0.93–0.98.
- **Evidence:** the tables above — every number pulled this session with source + as-of; no new print since Nov 28 moved any line. The two fresh facts since Nov 28 are both non-numerical: Kalshi's tail ticked down 1¢, and the blackout froze the guidance line.
- **What would change it:** (1) Michigan prelim Dec 4 below 3.5% — flips a HIKE line to NEUTRAL; (2) claims 4-wk avg above 300k (Dec 3 print) — the fast labor signal turning; (3) Oct JOLTS **Dec 1** rolling over hard (Sep→Oct negative 3-mo change); (4) Nov starts (mid-Dec) re-flipping housing to CUT; (5) HY OAS breaking 5.00%. Nov CPI lands Dec 10, after the decision — cannot change December.
- **Graham lens (arithmetic, not opinion):** at g = 3.00%, the Gordon multiple 1 ÷ (r − g) is **54.1x at the Nov 25 10Y of 4.85%**, up from 50.5x at the Nov 10 anchor of 4.98% — the market re-priced the same earnings stream ~7% richer as the long rate fell. Friday's Yahoo 10Y close (4.94%) would put it at ~51.5x. Duration ≈ 8 puts the Nov 10→25 −13bp move at about +1.0% on a 10-year position. The margin of safety is thinner than at the Nov 10 anchor on the Friday read — re-anchor to the live print, not the Wednesday one.
- **Next decisive prints:** Oct JOLTS **Tue Dec 1** (corrected date); claims Dec 3; Nov payrolls + Michigan prelim Dec 4.

**Sources:** `rates_desk.rates_environment()` (REAL_FRED_RATES, run Sun Nov 29 ~13:30 PT); FRED CSV direct pulls this session — DFF, DGS2, DGS10, SOFR, EFFR, OBFR, DFEDTARU/L, PCEPILFE, T5YIE, T10YIE, PAYEMS, ICSA, JTSJOL, GDPC1, HOUST, BAMLH0A0HYM2, MICH (fred.stlouisfed.org/graph/fredgraph.csv); Kalshi trade API v2 (`api.elections.kalshi.com`, event `KXFEDDECISION-26DEC`); BLS JOLTS release schedule (bls.gov); CME FedWatch via Stocktwits/Odaily secondhand reads; Fed blackout via Webull/EuropeSays search results (Nov 28–29). U-M Michigan Nov final 3.7% carried from the Nov 24 verified manual read (FRED MICH lags at Oct 4.7%).

**Desk status: COMPLETE. No failures.** Module ran clean (REAL_FRED_RATES); all 10 indicators scored from this session's FRED pulls (all unchanged vs Nov 28); Kalshi direct; FedWatch secondhand only (labeled). Module defects F1–F5 verified still open in source, but the affected values this week were independently verified from direct FRED pulls (DFF flat 3.88% since Sep 25; slope recomputed as +24bp arithmetic; target range pulled directly) — nothing is cited on module authority alone. No federal shutdown; no data blackout (CR through Dec 11).

---

## Run log

- All 7 desks delivered; no desk FAILED. No retries needed (no desk agent returned empty or errored).
- IV inputs file `2026-11-28-iv-inputs.json` as_of 2026-11-28T14:54:29-07:00, ~22.5h old at run start — within the 26h guard, used and labeled STALE (Friday-close data).
- Quant-lab ledger rows #425–#429 appended and verified on disk by the Quant Lab agent.
- Package verification: file re-read from disk after writing; size and all seven desk sections confirmed (see run log entry in ~/memory/2026-11-29.md).
