# Hedge-desk daily research — Thu 2026-12-03

**Run:** Thu Dec 3, 2026, 13:30 PT. Research and input only — no git, no PRs, no code changes. Watchlist: SPY, QQQ, AAPL, MSFT, NVDA, TSLA. Labels: FACT = primary source + as-of; INFERENCE = stated logic from FACTs; SPECULATION = untested; UNVERIFIED = looked, could not confirm.

**IV inputs:** `nightly/2026-12-02-iv-inputs.json`, `as_of` 2026-12-02T14:54:29-07:00 — ~22.6h old at run start, **inside the 26h guard**; all Dec 2-file figures are **STALE-labeled** below. Live supplement this session: `nightly/2026-12-03-iv-inputs.json`, `as_of` **2026-12-03T13:27:08-08:00** (verified on disk). ATM IV null 6/6 in the Dec 2 file (expiry-day guard — Dec 2 expiry died 16:00 ET).

**Dec 3 closes (FACT — Yahoo v8 chart, pulled this session ~13:27–13:47 PT):** SPY **$739.18** (+0.04% vs Dec 2 $738.86), QQQ **$672.16** (+0.89% vs $666.26), AAPL **$346.85** (−1.17% vs $350.95), MSFT **$467.11** (−1.98% vs $476.54), NVDA **$150.57** (−0.76% vs $151.72), TSLA **$424.76** (+0.04% vs $424.59). All % recomputed from the two closes named. (SPY printed $739.27 on a 13:40 PT fetch, revised to $739.18 by 13:47 PT — $739.18 used; the move rounds to +0.04% either way.)

## Headline — the 5 most decision-relevant items

1. **Desk 7: tally unchanged (5/0/5, 25bp Dec 9) — but today's only new print strengthens the labor leg.** [FACT] Initial claims w/e Nov 28: **181,000**, 4-wk avg **194,000** — the lowest weekly print in the 8-week window, 106k below the CUT tripwire. 10Y 5.07% (Dec 2 FRED, above 5.00% a second straight close); 2s10s +21bp (own arithmetic, narrowed 1bp); SOFR–EFFR +10bp (narrowed 3bp). Kalshi Dec 25bp **$0.95**, total hike **$1.00** (from $0.99); Jan 25bp $0.62, total hike $0.65 unchanged. Housing starts flipped to NEUTRAL on the Oct rebound (Jul→Oct −4.4%, inside the −5% tripwire by 0.6pp). Next decisive prints: **payrolls + Michigan prelim Fri Dec 4, 8:30 ET**. [Desk 7]
2. **Premium: AAPL/MSFT went CLEAN — the first clean IV-vs-realized reads this week, and IV ≈ realized (fair, no edge).** [FACT] AAPL front IV 18.31% vs trailing 20d realized 19.57%; MSFT 27.51% vs 26.47%. The week-long "IV ≪ realized" story on these two names was an artifact of the Nov 4 jump, which dropped out of the window on this pull — not cheap vol. NVDA (59.0%) and TSLA (30.1%) are WINDOW-CONTINGENT; SPY/QQQ are jump-dominated even under the tripwire (three days = ~73%/71% of variance). Dec 4 hump + Dec 9 FOMC uptick on all six names; same-expiry IVs eased vs Dec 2 on all six. [Desk 3]
3. **NVDA governance: Huang's Senate testimony Dec 3 went badly for credibility — and it is now a multi-month probe, not a news cycle.** [FACT] First public admission under oath that Nvidia chips are being smuggled to China; Warren accused Huang of lying "to the American people, lied to his investors and perhaps lied to government regulators"; Ricketts: "I don't believe a single word that you say." Records-preservation order: preserve back to Jan 1, 2023, confirm by **Dec 10**; possible subpoena of the full 11-member board. S&P CreditWatch Negative unchanged (AA, decision within 90 days). NVDA closed $150.57, **−38.1%** from the Oct 6 high ($243.37). No guidance change; Q4 $130B guide stands; next print Feb 24. [Desk 1 + Desk 5]
4. **Dividend: SPY ex-date correction — the safe exercise deadline for Dec ITM SPY calls moves a day earlier, to Wed Dec 16.** [FACT] A Dec 2 State Street filing summary puts the filing-convention ex-date at Thu Dec 17 (record Dec 18, pay Jan 29) — the September precedent (SGX filing: record Sep 18 / ex Sep 17) confirms the one-day convention gap vs vendor dates. **MSFT declared its next dividend Dec 2: $0.98, UNCHANGED**, ex Feb 18, 2027, pay Mar 11, 2027; Dec 10 payment stands. QQQ Dec amount/pay date are four-way conflicting — UNVERIFIED until Invesco declares. [Desk 2]
5. **Futures: the Hormuz spike reversed.** [FACT] WTI Jan-27 $84.28 intraday (−3.12% vs Wed close $86.99); Brent Feb-27 $90.09 (−5.50% vs $95.33) — on profit-taking plus the 4th straight EIA crude build (+3.288M bbl) and record US output (14.088M bpd). The two-day spike is now mostly (WTI) or fully (Brent) given back. Natgas went the other way: EIA storage drew −24 Bcf (bigger than every consensus print) and Jan gas settled +3.0% ($3.659). Gold +2.29% ($3,763.60) while equities were flat-to-up. The only independently verified vessel attack this week is the LNG carrier *Glasgow*; the IRGC's claimed 6th tanker mine strike is UNVERIFIED. [Desk 5]

**Cross-desk notes (synthesis, not stapling):** Desk 1 and Desk 3 agree there are no watchlist earnings in any expiry window. The MSFT date split resolves to a **working date of Jan 27, minority Jan 26** — Desk 1's evidence shifted the balance (Nasdaq's populated Jan 26 list omits MSFT; the Jan 26 camp is one Finnhub-derived feed family on a different estimate vintage); exact day still UNVERIFIED. Desk 2's SPY ex-date correction supersedes the Dec 2 package's Thu Dec 17 exercise deadline — **Wed Dec 16** is now the safe day; Desk 3's SPY/QQQ Dec 18 parity check is dividend-confounded, consistent with the correction. **Clean-read calendar corrected (do not regress):** "Nov 5 drops out on the Dec 3 pull" was wrong on return dating — the Dec 3 pull's window (closes Nov 4–Dec 2) still contains Nov 5's return. Nov 5 drops out on the **Dec 4 pull**: TSLA goes clean on the Dec 4 pull / Dec 5 run; SPY/QQQ lose Nov 5 on Dec 4 but keep Nov 23/Nov 20 until ~Dec 22 (partial clean read only); NVDA stays contingent until ~Dec 22. **Process flag for the nightly owner:** the Dec 3 iv-inputs pull did **not** fail closed on the dead expiry — the file lists SPY ATM IV 1.49% / QQQ 4.54% at Dec 3 expiry, DTE 0, pulled 16:27 ET after expiry died; these are solver residuals, do not use (Desk 3's live Dec 4 prints supersede them). No code changed (research-only). Desk 4 flags SSRN 7705802 (excluded Nov 12, re-confirmed Nov 25) as bearing on Desk 7's Kalshi-odds reads if that exclusion is ever revisited (Polymarket prices move 39% / Kalshi 23% more than the uncertainty they resolve; 4–5× in 90+ day markets) — watch item, no change. Desk 7's January repricing and Desk 3's Dec 9 IV uptick agree: the FOMC is priced as a hiking path, not a one-off. Desk 5's oil reversal weakens the Dec 2 inference of a sustained crude rise feeding core PCE with a lag — no Desk 7 tally change implied. **Tomorrow (Dec 4):** payrolls + Michigan prelim 8:30 ET; TSLA goes clean on the Dec 4 pull; SPY/QQQ lose Nov 5. The Dec 4 read's four-field commitment (W48 §4) still stands for tomorrow's run; no LOO-RV turnover flag rides this package.

## 1. Earnings Event desk

**Verdict: No watchlist earnings in the next 2 weeks — nothing material. The one item that moved today is NVDA governance (see below).**

**Window:** Thu Dec 3 – Thu Dec 17, 2026. Nasdaq earnings calendar API returned live rows on all 11 dates checked (235 rows total) and **zero watchlist symbols on any of them**. [FACT — Nasdaq earnings calendar API, live pull Thu 2026-12-03 ~13:30 PT] SPY and QQQ are ETFs and report no earnings. No options-implied expected move or historical earnings-day move exists inside the window; both are not applicable, not estimated.

### Next report per watchlist name (all outside the window; all estimates, not company-confirmed)

| Symbol | Next report | Timing | Consensus EPS | Implied move | Note |
|---|---|---|---|---|---|
| MSFT | **Jan 27, 2027** (lead; Jan 26 minority) | After close (est.) | $4.85–4.86; rev ~$96.7B | ±4.5% (ApexVol, Dec 3) | Date split persists — see below |
| AAPL | Jan 28, 2027 | After close (est.) | $2.91 (range 2.83–3.18); rev ~$156.4B | UNVERIFIED | Yahoo: estimate flag false; Nasdaq Jan 28 calendar not yet populated (0 rows — a gap, not a contradiction) |
| TSLA | Jan 27, 2027 | After close (est.) | $0.50 (Yahoo) vs **$0.24 (Nasdaq)** — basis conflict | UNVERIFIED | TipRanks minority says Feb 3 |
| NVDA | Feb 24, 2027 | After close (est.) | $2.88 (2.80–3.11); rev ~$130.8B | UNVERIFIED | Revenue consensus sits at the top of the $130B ±3% Q4 guide |

Sources for dates/consensus: Yahoo Finance v10 calendarEvents (cookie+crumb handshake, pulled this session Dec 3 — all four dates carry `isEarningsDateEstimate: false`); Nasdaq earnings calendar API (MSFT + TSLA rows on Jan 27; Jan 26 list populated with 75 rows, no MSFT; Jan 28 / Feb 24 return 0 rows). **All four dates remain UNVERIFIED as company-confirmed** — no 8-K / IR notice confirms any of them.

### MSFT date: Jan 26 vs Jan 27 — balance shifted to Jan 27, not settled
[FACT — sources checked this session] **Jan 27 camp (now the lead):** Yahoo calendarEvents (Jan 27, non-estimate flag); Nasdaq calendar (MSFT row on Jan 27, $4.86, 14 ests; absent from the populated Jan 26 list); arincen (Jan 27 after close, EPS $4.86, rev $96.66B); earningshub (Wed Jan 27); ApexVol (Wed Jan 27 after close); TrendSpider, TheStreet, walnutinvest, bigearnings (Jan 27, 4pm ET, "not confirmed by the company"). **Jan 26 camp:** FXEmpire, gngresearch, sync2cal, qpos, stockcircle, OptionScout — all Finnhub-calendar-derived, showing EPS $4.96 / rev $98.63B, a *different estimate vintage* from the Jan 27 camp's $4.85–4.86 / $96.7B. Finviz / tenetinvesting outlier: Jan 28. [INFERENCE] The Jan 26 camp looks like one stale feed family (Finnhub) against Yahoo + Nasdaq + majority; Nasdaq's populated Jan 26 list omitting MSFT is the strongest single datum for Jan 27. Carry **Jan 27 as the working date, Jan 26 as the live minority**; exact day still UNVERIFIED until Microsoft IR confirms. **What would settle it:** a Microsoft IR earnings notice or 8-K.

### Last watchlist print — most recent earnings-day move, verified from Yahoo v8 chart closes this session
Simple return, report-day close → next-session close. (A 4-quarter average is **UNVERIFIED** — prior report dates not re-verified at source this run; only the most recent print per name is verified below.)

| Symbol | Reported | Result | Next-session move |
|---|---|---|---|
| AAPL | Mon Nov 2, 2026, after close [FACT — Apple Newsroom + Form 8-K, Nov 2] | Rev $114.5B (+12% YoY) vs ~$113.3B expected; EPS $2.10 (+14%) vs ~$1.99, incl. $0.05 tariff-refund benefit; record iPhone rev $57.58B (+17%); CEO transition Cook → Ternus Sep 1 | **−1.90%** ($338.32 → $331.90) |
| MSFT | Wed Oct 28, 2026, after close [FACT — Yahoo call date + qpos/walnutinvest] | EPS $4.89 vs $4.82 est; revenue $92.28B vs $92.51B est (slight miss) | **−0.16%** ($531.01 → $530.14) — flat |
| NVDA | Tue Nov 17, 2026, after close [FACT — carried, re-verified] | Rev $115.84B vs ~$109.28B; EPS $2.68 vs ~$2.49; $130B Q4 guide (±3%) | **−2.89%** ($155.46 → $150.96) |
| TSLA | Wed Oct 21, 2026, after close [FACT — Tesla 8-K, Oct 21] | Non-GAAP EPS $0.48 vs $0.45 est; rev $28.05B vs $28.06B; GAAP EPS $0.22 incl. ~$1.0B unrealized SpaceX gain + CA tax-reserve release (operating income only $398M — quality flag); deliveries 486,532 | **−3.08%** ($386.47 → $374.58; arincen −3.1% corroborates) |

No statement teardown this run: no watchlist release exists in the window to read; the Nov 2 AAPL and Oct 21 TSLA releases above were verified at the issuer/SEC source for date and headline figures only.

### NVDA — governance follow-through: Senate testimony done Dec 3, credibility damaged, probe widens
[FACT — USA Today live coverage + CoinTelegraph, Dec 3, 2026; Senate Banking Committee hearing, 10am, Dirksen 106, "Protecting America's AI Advantage: Oversight of U.S. Export Controls," ~3 hours, public]
- Huang admitted under oath, for the first time publicly: *"Regretfully, I do believe that computers are being smuggled with our chips in it"* — reversing prior denials. He denied lying previously, denied selling restricted chips to customers he believed were diverting them, and denied believing Megaspeed diverted chips or that Alice Huang was a Chinese intelligence asset.
- Bipartisan attack on credibility: Sen. Warren (D-MA) accused Huang of lying "to the American people, lied to his investors and perhaps lied to government regulators"; Sen. Ricketts (R-NE): "I don't believe a single word that you say"; Sen. Kennedy (R-LA) questioned his naivety about the affair. Warren said if crimes were committed Huang "should be prosecuted to the full extent of the law."
- New compliance steps named by Huang: three new posts (chief compliance officer, chief security officer, VP global intelligence); board-level national security/export-control committee (formed earlier); Fleet Intelligence deployment for chip-location verification. Nvidia's Nov 30 announcement (non-US neocloud providers must use Fleet Intelligence for BIS audits) stands.
- **Records-preservation order:** Chairman Tim Scott directed Nvidia to preserve all records back to Jan 1, 2023 (export licenses, due diligence, internal investigations, comms with government officials and Megaspeed/Supermicro reps) and confirm by **Dec 10** that routine deletion is suspended, incl. board records back to Oct 15, 2026. Investigation continues past the Jan 3 party switch; possible subpoena of the full 11-member board. Huang + general counsel Tim Teter answered a combined 25 hours of congressional questions this week (Nvidia statement).
- Dec 1 closed-door House session (Foreign Affairs + China Select, ~12h, under oath): lawmakers called Huang's account unconvincing ("willful blindness," Chair Mast); Huang admitted "serious mistakes," admitted some chips were diverted to China, said he regularly deleted correspondence (incl. with the president) but will preserve going forward; White House gave guidance on his testimony; $25M ballroom donation questioned. Transcript expected by Dec 3 — **not yet confirmed published; UNVERIFIED**.
- **S&P CreditWatch: no change.** AA on CreditWatch Negative since Nov 25; decision within 90 days (~by Feb 23, 2027); likely cut at most one notch to AA-, governance modifier cut positive→neutral. No new S&P action reported Dec 3. [FACT — Tikr / multiple outlets, Dec 1–3]
- [FACT — Yahoo v8 chart, pulled this session] NVDA closed Dec 3 at **$150.57 (−0.76% vs Dec 2 $151.72; Dec 2 itself −3.16% on the ex-div day)**. No relief rally after either testimony day. From the Oct 6 high ($243.37) NVDA is **−38.1%**. [INFERENCE — value lens] The governance overhang is now a multi-month congressional probe with a live downgrade clock, not a one-week news cycle; it does not change Q4 fundamentals ($130B guide stands, no guidance update given), but it is a standing discount-rate / key-man risk input into any NVDA margin-of-safety read until the board announces succession/oversight reforms or S&P resolves the watch.
- **What would change it:** S&P resolution (cut to AA- vs affirm); board reforms or succession plan; Dec 10 preservation confirmation; House transcript release; any DOJ/SEC action (none reported); a Q4 guide update (none — next print Feb 24).

### Adjacent (outside watchlist, in window — verified at the Nasdaq feed this run)
| Date | Symbol | Timing | Consensus EPS (Nasdaq) | Note |
|---|---|---|---|---|
| Wed Dec 9 | AVGO | After close | $3.45 (10 ests; last yr $1.61) | Week's anchor print; basis conflict with MarketBeat/TipRanks ($3.83) unresolved since Nov 27 |
| Wed Dec 9 | ADBE | After close | $5.11 (12 ests; last yr $4.55) | Same evening as AVGO; same basis conflict ($6.33 elsewhere) |
| Thu Dec 17 | MU | After close | $37.95 shown (8 ests; last yr $4.61) — **implausible, likely feed error; do not carry** | ACN ($3.90) and NKE ($0.34) also report Dec 17–18 |

### Implied-move data-quality flag
ApexVol's MSFT ±4.5% (±$21.69, Jan 27 after close, as of Dec 3) is the only usable earnings implied-move read pulled; it is third-party computed, not independently recomputed. OptionScout's MSFT ±12.8% is a Feb-19 straddle price ($61.1 on ~$477 spot) expressed as % of spot — **not** an earnings implied move; do not carry it.

**What would change the verdict:** a watchlist company confirming (8-K / IR notice) or advancing a report date into Dec 3–17; a Nasdaq calendar update adding a watchlist symbol to any date in the window; an NVDA guidance update or S&P resolution; Microsoft IR settling Jan 26 vs Jan 27. The late-January cluster (MSFT / AAPL / TSLA) enters the 2-week window around Jan 12–13, 2027.

**Sources (pulled/checked this session, Dec 3, 2026):** Yahoo Finance v10 quoteSummary calendarEvents (cookie+crumb; query2.finance.yahoo.com) + v8 chart closes; Nasdaq earnings calendar API (api.nasdaq.com/api/calendar/earnings?date=YYYY-MM-DD, 11 dates Dec 3–17 + Jan 26/27/28 + Feb 24); Apple Newsroom "Apple reports fourth quarter results" (Nov 2, 2026) + Form 8-K (SEC, 0000320193-26-000024); Tesla 8-K Q3 2026 Update (Oct 21, 2026, ir.tesla.com / SEC); USA Today Senate hearing takeaways + live updates (Dec 3, 2026); CoinTelegraph Senate report (Dec 3, 2026); WNCW/NPR + Le Monde House testimony reports (Dec 1–2, 2026); CASRAI hearing notice (Dec 3, 10am, Dirksen 106); Tikr + outlets on S&P CreditWatch (Nov 25 action, Dec 1–3); ApexVol MSFT expected-move page (Dec 3); arincen / MarketBeat / TipRanks / earningshub / Finviz / tenetinvesting / gngresearch / FXEmpire / qpos / stockcircle / OptionScout / TrendSpider / walnutinvest / bigearnings / portevo / atlas-stocks (MSFT/TSLA date and estimate cross-checks).

**Desk status: RAN CLEAN.** No desk failure.

## 2. Dividend Opportunity desk — Thu Dec 3, 2026

### Headline
**Two items today. (1) NEW — Microsoft declared its next dividend Dec 2: $0.98, UNCHANGED, ex-date Feb 18, 2027, payable Mar 11, 2027.** The Dec 10 payment of $0.98 (ex Nov 19) still stands. **(2) CORRECTION FLAG — SPY's December ex-date is now in conflict: a Dec 2 State Street filing summary puts the ex-date at Thu Dec 17 (record Dec 18), not Fri Dec 18 as this desk carried yesterday.** The September precedent supports the filing reading, so the safe early-exercise deadline for Dec ITM SPY calls moves a day earlier, to **Wed Dec 16** — flag to the Premium desk. NVDA went ex-dividend yesterday (Dec 2, $0.25, flat). No increase, cut, or special was announced anywhere else on the watchlist.

### Upcoming ex-dividend dates — next 4 weeks (window Dec 3–31, 2026)

| Ticker | Ex-date | Record | Payable | Amount | Change flag | Forward/TTM yield* |
|---|---|---|---|---|---|---|
| **SPY** | **Thu Dec 17, 2026 — CONFLICT, see below** (vendors still say Fri Dec 18) | Dec 18, 2026 | Jan 29, 2027 | **UNVERIFIED — not yet declared** (ref: Dec 2025 $1.993; Sep 2026 $1.889) | n/a — ETF distribution | ~1.03% TTM |
| **QQQ** | Mon Dec 21, 2026 | — | **UNVERIFIED — conflicting** (Dec 28 / Jan 7 / ~Jan 3 / Jan 11 all cited) | **UNVERIFIED — conflicting** ($0.7941 claimed declared vs $0.75 vs not announced) | n/a — ETF distribution | ~0.46% TTM |
| **MSFT** | — (next: Feb 18, 2027, declared Dec 2) | Feb 18, 2027 | Mar 11, 2027 | $0.98/qtr | **UNCHANGED** — declared Dec 2, 2026 | 0.84% |

\* Yields computed from Yahoo Finance v8 chart Dec 3, 2026 closes pulled this session: SPY $739.27, QQQ $672.16, AAPL $346.85, MSFT $467.11, NVDA $150.57, TSLA $424.76. SPY TTM $7.58 / $739.27 = 1.03%; QQQ TTM $3.09 / $672.16 = 0.46%; MSFT $3.92 / $467.11 = 0.84%; AAPL $1.08 / $346.85 = 0.31%; NVDA $1.00 / $150.57 = 0.66%. (SPY close revised to $739.18 after the yield calc — 1.03% unchanged at 2dp.)

### Nothing in the next 4 weeks

| Ticker | Last ex-date | Last amount | Next expected | Status |
|---|---|---|---|---|
| NVDA | **Dec 2, 2026 (yesterday)** | $0.25 (payable Dec 23) | ~Mar 2027 (not declared) | Ex-div done; between quarters |
| AAPL | Nov 12, 2026 | $0.27 (paid Nov 16) | ~Feb 11, 2027 (est.; DivTrkr says Feb 12 — date UNVERIFIED) | Between quarters |
| TSLA | — | — | — | Pays no dividend (FACT — Yahoo v8 chart, 1-yr range, zero dividend events) |

### SPY — ex-date conflict (the item that matters this week)
- **FACT:** State Street's published 2026 schedule still shows SPY Dec 18 → Jan 29, amount not yet declared, issuer-scheduled (DividendVision State Street page, updated Dec 3, 2026; SPY row: "Dec 18 → Jan 29 | Not yet declared | Issuer-scheduled | Sep 18 · $1.8888").
- **FACT (new):** TipRanks, Dec 2, 2026, summarising a State Street filing ("AI-generated from the company's official filing"): "The record date is December 18, 2026, the ex-date is December 17, and payment is scheduled for January 29, 2027; the gross and net per-share rates remain to be announced."
- **FACT (precedent, resolves which reading is filing-true):** For the Sep 2026 distribution the issuer's own SGX corporate-action filing lists Record Date 18/09/2026 and **Ex Date 17/09/2026** — ex-date one business day before record date — while US vendors (stockanalysis, Yahoo, TipRanks history) label Sep 18 as the ex-date. The two conventions differ by exactly one day, every quarter. The Dec 2 package (and this desk's standing flag) used the vendor convention.
- **INFERENCE / fail-closed call:** The filing-convention ex-date is Dec 17, so a holder must own SPY at the close of **Wed Dec 16** to capture the distribution, and Dec ITM call holders should treat **Wed Dec 16 as the last safe exercise day** — one day earlier than the Dec 17 deadline carried yesterday. Exercising a day early costs at most a day of time value; missing the ex-date costs the ~$1.89 distribution. The Dec 18 date still matters: it is the record date and the Dec monthly options expiry.
- **UNVERIFIED:** The Dec amount (declare ~Dec 17–18); which convention a given broker/options clearinghouse applies to Dec 17 exercises. **What would change it:** State Street's declaration (expected ~Dec 17) or an OCC/broker notice confirming the Dec 17 ex-date.
- **WATCH ITEM (unchanged):** State Street's schedule also lists a *potential* excise distribution with ex-date Thu Dec 31, 2026, payable Jan 29, 2027 — **SPECULATION** whether it occurs; no new evidence today; verify against State Street before Dec 31.

### QQQ — amount and pay date now four-way conflicting
- **FACT:** Ex-date Mon Dec 21, 2026 is agreed across sources (pattern: Monday after the third Friday; last ex Sep 21, 2026, $0.751, paid Oct 8).
- **UNVERIFIED (conflict — do not carry any single figure):** Dripcalc and Dividend-Wealth claim $0.7941 "declared," payable Dec 28, 2026; DivTrkr lists $0.75, payable Jan 7, 2027, as "Confirmed"; Dividend101 says the amount "hasn't been announced yet," pay ~Jan 3, 2027 (est.); the Dec 2 package carried pay Jan 11, 2027. No Invesco primary source confirming $0.7941 was found this session (Invesco site search returned no December distribution notice). Ref: Dec 2025 paid $0.794; Sep 2026 $0.751.
- **What would change it:** An Invesco distribution notice declaring the amount and pay date, expected ~Dec 18–21.

### MSFT — new declaration Dec 2, flat at $0.98
- **FACT:** Microsoft Newsroom, Dec 2, 2026: board declared a quarterly dividend of $0.98 per share, payable Mar 11, 2027, to shareholders of record Feb 18, 2027; ex-dividend date Feb 18, 2027. **UNCHANGED** from the Sep 15, 2026 raise ($0.91 → $0.98, +7.7%) — no increase announced.
- **FACT:** The $0.98 dividend declared Sep 15, 2026 (ex Nov 19, record Nov 19) is payable **Thu Dec 10, 2026** — confirmed again this session (Microsoft Newsroom Sep 15; Yahoo v8 chart shows the Nov 19 $0.98 event).
- **Consecutive-increase count (per ~/workspace/hedge-desk-research/dividend-count-standard.md): 24 years**, unchanged — no raise was announced in calendar 2026 after September, and this Dec 2 declaration is a flat re-declaration, not a raise. The next raise, if any, is typically announced September 2027, which would make the count 25. (Note: MarketBeat's "23 Years" track-record field disagrees with the desk standard's announcement-year definition; do not drift — the standard anchors 24 incl. the Sep 2026 raise.)
- **What would change it:** A September 2027 raise announcement (count → 25); a February 2027 declaration deviating from $0.98.

### NVDA — ex-div done Dec 2, flat; AAPL quiet
- **FACT:** NVDA went ex-dividend Wed Dec 2, 2026, $0.25, payable Dec 23, 2026 to holders of record Dec 2 — third straight quarter at $0.25. Verified three ways this session: Yahoo v8 chart dividend events (Dec 2, 2026 $0.25; prior $0.25 Jun 4 and Sep 10, 2026), Nasdaq dividends calendar (no new NVDA row since), Motley Fool Dec 1–3 ("next payment of $0.25 … Dec. 23, to shareholders of record on Dec. 2"). No new declaration since the Nov 17, 2026 Q3 FY27 release.
- **FACT:** Last NVDA increase was the May 20, 2026 raise ($0.01 → $0.25, +2,400%); the prior rate was held flat at $0.01 through all of 2025.
- **Consecutive-increase count (per standard): 1 year** — 2025 had no announced increase, so the streak reset at the May 2026 raise. Third-party "3 consecutive years" framings count payment-year totals, not announcement years; do not carry them. **SPECULATION (not a declaration):** Motley Fool Dec 1 suggests "another drastic dividend increase in the new year" given the $235B buyback authorization — no board action supports it.
- **FACT (AAPL):** Apple Investor Relations dividend history: declared Nov 2, 2026, record Nov 12, 2026, payable Nov 16, 2026, $0.27 Regular Cash; prior raises: Apr 30, 2026 $0.26 → $0.27 (+3.85%). Next ex-date ~Feb 11, 2027 is an **estimate** (Dividend101/Dripcalc; DivTrkr says Feb 12) — **UNVERIFIED** as a date.
- **Consecutive-increase count (AAPL): 14 years** per the desk standard (announced increases in calendar years 2013–2026). Third-party counts range 12–15 by methodology; 14 matches the standard — do not drift.
- **INFERENCE (value lens):** None of these dividends moves margin-of-safety math — NVDA 0.66%, AAPL 0.31%, MSFT 0.84% are token yields; the signal value is streak durability (MSFT 24 yrs, AAPL 14 yrs) and NVDA's capital-return mix (buybacks $22.1B in the Oct quarter vs ~$6B dividends — buybacks remain the story).

### Nasdaq calendar check
- **FACT:** Nasdaq dividends calendar API returned live rows (rCode 200) for Dec 3, 4, 10, 11, 18, 21, 23, 31 — **zero watchlist symbols on any of them**. The SPY/QQQ December dates rest on issuer schedules, not the Nasdaq calendar (same gap as Dec 2); the Dec 2 NVDA ex-date was on the calendar and has now passed.

### Verdict
**No dividend action this week.** The two things to carry forward: (1) **SPY Dec ITM call exercise deadline is now Wed Dec 16, not Thu Dec 17** (filing-convention ex-date Dec 17 — verify against State Street's declaration ~Dec 17); (2) **MSFT's next dividend is declared and flat** — $0.98, ex Feb 18, 2027, pay Mar 11, 2027; the Dec 10 payment is unchanged. QQQ's December amount and pay date are unresolved (four conflicting figures) — carry as UNVERIFIED until Invesco declares. **What would change it:** (1) State Street's SPY declaration ~Dec 17–18 confirming ex-date and amount; (2) an Invesco QQQ notice declaring $0.7941 or another amount with a pay date; (3) any AAPL/MSFT February declaration deviating from $0.27 / $0.98; (4) confirmation or denial of the SPY Dec 31 excise distribution.

### Sources (pulled/checked this session, Thu Dec 3, 2026, ~13:30 PT)
- Yahoo Finance v8 chart (`query1.finance.yahoo.com/v8/finance/chart/{SPY,QQQ,AAPL,MSFT,NVDA,TSLA}?range=1y&events=div`, UA-only) — full 2026 dividend histories; Dec 3 closes above; TSLA zero events.
- Nasdaq dividends calendar API (`api.nasdaq.com/api/calendar/dividends?date=YYYY-MM-DD`, 8 dates) — rCode 200, zero watchlist rows.
- Microsoft Newsroom, "Microsoft announces quarterly dividend," Dec 2, 2026 — https://news.microsoft.com/source/2026/12/02/microsoft-announces-quarterly-dividend-30/ ; Sep 15, 2026 raise — https://news.microsoft.com/source/2026/09/15/microsoft-announces-quarterly-dividend-increase-7/
- TipRanks, "SPDR S&P 500 ETF Trust Announces Interim Distribution Schedule," Dec 2, 2026 — https://www.tipranks.com/news/company-announcements/spdr-sp-500-etf-trust-announces-interim-distribution-schedule (record Dec 18, ex Dec 17, pay Jan 29, rates TBD)
- SGX corporate action, SPY Sep 2026 distribution (record Sep 18 / ex Sep 17, $1.888834, pay Oct 30) — https://links.sgx.com/1.0.0/corporate-announcements/GL0NRKEBKYTVFWBY
- DividendVision, State Street upcoming distributions (updated Dec 3, 2026) — https://www.dividendvision.com/assets/issuers/state-street/distributions ; SPY calendar — https://www.dividendvision.com/dividends/spy-dividend-calendar
- Apple Investor Relations, Dividend History — https://investor.apple.com/investor-relations/dividend-history/default.aspx
- NVIDIA Q3 FY27 release / Seeking Alpha declaration (Nov 17, 2026) — carried from Dec 2 verified package; re-confirmed via Yahoo events + Motley Fool Dec 1–3.
- QQQ conflict sources: https://www.dripcalc.com/dividends/qqq/ ($0.7941, pay Dec 28) · https://www.divtrkr.com/dividends/QQQ ($0.75, pay Jan 7) · https://www.dividend101.com/stocks/QQQ (not announced, pay ~Jan 3 est.) · https://fihandbook.com/etfs/qqq/ (~$0.751 est.)
- Dividend-count standard: ~/workspace/hedge-desk-research/dividend-count-standard.md (MSFT 24, incl. Sep 15, 2026 raise to $0.98; AAPL 14; NVDA 1).

### Items NOT verified this run (stated plainly)
- SPY Dec amount; SPY Dec 31 excise distribution (SPECULATION, no new evidence); QQQ Dec amount and pay date (four-way conflict, no Invesco primary source found); AAPL Feb 11 vs Feb 12, 2027 ex-date (estimator disagreement).

**Desk status: RAN CLEAN.** No desk failure.

## 3. Overnight Premium desk (IV) — Thu Dec 3, 2026

**Question:** Is front-week implied vol rich or cheap vs trailing realized, on windows clean enough to trust — and is any premium priced into a binary event?

**IV-inputs freshness guard (FACT):** `~/workspace/hedge-desk-research/nightly/2026-12-02-iv-inputs.json`, `as_of` **2026-12-02T14:54:29-07:00** — ~22.6h old at the 13:30 PT run start, **inside the 26h guard**. Values verified by reading the file (match the brief): realized 20d window Nov 3–Dec 1 — SPY 33.08%, QQQ 49.59%, AAPL 27.08%, MSFT 37.37%, NVDA 131.28%, TSLA 78.55%; ATM IV null 6/6 on the Dec 2 expiry-day guard. All Dec 2-file figures are **STALE-labeled** below.

**Live supplement (LIVE, labeled):** fresh pull run this session, `nightly/2026-12-03-iv-inputs.json`, `as_of` **2026-12-03T13:27:08-08:00**, plus a term-structure pull ~13:47 PT Dec 3 (cookie+crumb, `User-Agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)`; Yahoo v7 options + v8 chart). Dec 3 closes: SPY **$739.18** (+0.04% vs Dec 2 $738.86), QQQ **$672.16** (+0.89% vs $666.26), AAPL **$346.85** (−1.17% vs $350.95), MSFT **$467.11** (−1.98% vs $476.54), NVDA **$150.57** (−0.76% vs $151.72), TSLA **$424.76** (+0.04% vs $424.59). All % recomputed from the two closes named. Footnote: SPY printed $739.27 on a 13:40 PT fetch, revised to $739.18 by 13:47 PT — $739.18 used; the move rounds to +0.04% either way.

**Process flag (FACT):** the Dec 3 iv-inputs file lists SPY ATM IV **1.49%** and QQQ **4.54%** at expiry Dec 3, DTE 0 — pulled 16:27 ET, after the Dec 3 expiry died at 16:00 ET. These are post-expiry solver residuals, not tradeable IV (QQQ call IV 1.04% vs put IV 8.03% is internally inconsistent; ATM call/put IVs agree within ~2pp on every live expiry). The pull script took nearest expiry without a dead-expiry check, so unlike the Dec 2 run it did **not** fail closed — **do not use these two prints**. The term-structure pull below supersedes them with live Dec 4 prints. Script gap noted for the nightly owner; no code changed (research-only).

### IV table — live ATM IV by expiry (FACT, Yahoo v7 options, pulled ~13:47 PT Dec 3)

| Symbol | Close | Dec 4 (DTE 1) | Dec 7 (DTE 4) | Dec 9 (DTE 6) | Dec 18 (DTE 15) |
|---|---|---|---|---|---|
| SPY | 739.18 | 12.02% | 10.74% | 13.10% | 15.21% |
| QQQ | 672.16 | 20.00% | 18.25% | 21.49% | 23.90% |
| AAPL | 346.85 | 18.31% | 17.51% | 21.08% | 23.09% |
| MSFT | 467.11 | 27.51% | 25.58% | 30.40% | 33.57% |
| NVDA | 150.57 | 59.16% | 51.21% | 57.01% | 58.26% |
| TSLA | 424.76 | 44.23% | 37.30% | 43.20% | 45.95% |

- **Dec 4 hump on all six** (Dec 4 IV > Dec 7 IV everywhere) — payrolls + Michigan prelim, tomorrow Dec 4. **(FACT; INFERENCE: macro-event premium, not earnings — no watchlist earnings in any window, see below.)**
- **Dec 9 uptick on all six** (Dec 9 IV > Dec 7 IV everywhere, incl. SPY/QQQ this time — Dec 2 only pulled Dec 9 for single names). Dec 9 is the FOMC decision. **(FACT; INFERENCE: FOMC premium priced in.)**
- **Same-expiry IV eased vs Dec 2 on all six:** SPY Dec 4 12.5%→12.02%, QQQ Dec 4 21.5%→20.00%, AAPL Dec 9 21.7%→21.08%, MSFT Dec 9 33.4%→30.40%, NVDA Dec 9 59.3%→57.01%, TSLA Dec 4 45.6%→44.23% and Dec 9 45.0%→43.20%. **(FACT)** Mild easing into the events on a day AAPL/MSFT fell 1–2% — no vol spike. **(INFERENCE)**
- **Sanity checks pass:** all IVs positive and finite; call/put IVs agree within ~2pp on every live expiry; front > back only where an event (Dec 4 macro, Dec 9 FOMC) sits in front. **(FACT)**

### Stale-jump screen + IV-vs-realized verdicts (realized 20d from the Dec 3 file, window Nov 4–Dec 2, LIVE)

| Symbol | Realized 20d | Max-day share | Driver day | Window | Front IV (Dec 4) vs realized | Verdict |
|---|---|---|---|---|---|---|
| SPY | 32.40% | 28.0% | Nov 23 (+4.60% log) | Not contingent* | 12.02% ≪ 32.40% | No clean verdict — jump-influenced |
| QQQ | 49.43% | 26.1% | Nov 23 (+6.76% log) | Not contingent* | 20.00% ≪ 49.43% | No clean verdict — jump-influenced |
| AAPL | 19.57% | 21.1% | — | **CLEAN** | 18.31% vs 19.57% | Roughly fair, slightly under |
| MSFT | 26.47% | 21.3% | — | **CLEAN** | 27.51% vs 26.47% | Roughly fair, slightly over |
| NVDA | 131.25% | 59.0% | Nov 23 (+27.37% log) | **CONTINGENT** | 59.16% ≪ 131.25% | **WINDOW-CONTINGENT — no verdict** |
| TSLA | 77.25% | 30.1% | Nov 5 (−11.40% log) | **CONTINGENT** | 44.23% ≪ 77.25% | **WINDOW-CONTINGENT — no verdict** |

Driver days recomputed this session from Yahoo v8 closes (log returns, 19 returns over 20 closes Nov 4–Dec 2). **(FACT)**

- **AAPL/MSFT went CLEAN** (49.4%→21.1%, 40.2%→21.3%) — their driver was the Nov 4 up-day, which dropped out of the window on this pull, as predicted. **First clean IV-vs-realized reads this week: front IV sits within ~1pp of trailing realized on both — roughly fair, no rich/cheap edge.** The week-long "IV ≪ realized" story for these two names was an artifact of the Nov 4 jump, not cheap vol. Dec 7 (non-event) IVs confirm it: AAPL 17.51% vs 19.57%, MSFT 25.58% vs 26.47% — both just under realized. **(FACT + INFERENCE)**
- **TSLA flipped TO contingent** (29.3%→30.1%) — its driver is **Nov 5**, not Nov 23 (Nov 23 is second at 27.3%). Dropping Nov 4's return shrank total variance while Nov 5 stayed, pushing its share over the 30% tripwire. **(FACT)**
- **\*SPY/QQQ "not contingent" needs its qualifier:** Nov 23 (28.0%/26.1%) + Nov 5 (26.9%/25.7%) + Nov 20 (18.2%/19.5%) = ~73% of SPY's and ~71% of QQQ's 19-day variance in three days. The window is jump-dominated even under the tripwire. **(FACT)**
- **Correction to the Dec 1 correction (do not regress):** "Nov 5 drops out on the Dec 3 pull" was wrong on return dating — the Dec 3 pull's window (closes Nov 4–Dec 2) still contains Nov 5's return. Nov 5 drops out on the **Dec 4 pull**. Revised clean-read calendar: **TSLA goes clean on the Dec 4 pull / Dec 5 run** (Nov 23 alone at 27.3% is under the tripwire); **SPY/QQQ** lose Nov 5 on the Dec 4 pull but keep Nov 23/Nov 20 until ~Dec 22 — only a **partial** clean read on Dec 4, full clean ~Dec 23; **NVDA** stays contingent until ~Dec 22 (Nov 23 at 59.0%). **(FACT, recomputed)**
- **Note appended Thu Dec 3 ~13:45 PT (main agent): the calendar above is CORRECT — verified against the Dec 3 file on disk (AAPL max share 21.07%, MSFT 21.32%, matching the file's own Nov 4–Dec 2 window) and recomputed from Yahoo closes (AAPL Nov 4–Dec 2 max share 0.2107). Two of my own corrections were WRONG and are retracted in the files that carry them (Dec 2 nightly brief 21:05 append; Dec 3 premarket sweep 07:05 append): the error in both was counting closes instead of returns — a 20-close window holds 19 returns, and the return dated D leaves when D−1's close leaves, not when D's own close leaves. Nov 4's return (Nov 3→Nov 4) left on the Dec 3 pull; Nov 5's return (Nov 4→Nov 5) leaves on the Dec 4 pull. One phrasing fix here: there is no Dec 5 run (Saturday) — the Dec 4 pull's file is first used by the Dec 7 run. The Dec 4 read's four-field commitment (W48 §4) still stands for tomorrow's run; no LOO-RV turnover flag rides this package (fourth run without it).

### Earnings inside the window
**None.** Nasdaq 45-day calendar scan in the Dec 3 file (Dec 4–Jan 17) returned zero watchlist rows; `next_earnings` null for all six. Next reports sit in late Jan (AAPL) / Jan 26–27 (MSFT, exact day UNVERIFIED per Dec 2 cross-desk note) / ~Feb (NVDA) — outside every expiry pulled. SPY/QQQ are ETFs and report no earnings. **Premium-into-binary-event avoid: NOT triggered.** **(FACT)**

### Elevated-IV flags
**None flaggable — IV rank is UNVERIFIED** (no free IV-history source; unchanged). NVDA 59% and TSLA 44% front IVs are high in absolute terms but sit far *below* their (contaminated) trailing realized vols — that is not an elevated-rank signal. **(UNVERIFIED)**

### Parity checks (deterministic math outranks the screen)
- **Pass within spread/noise:** AAPL Dec 4 (C−P −0.58 vs S−K −0.65), MSFT Dec 4 (0.00 vs −0.35 after discounting), NVDA all four expiries (e.g. Dec 4: C−P 0.41 vs S−PV(K) 0.55). **(FACT)**
- **Flagged, not a violation:** TSLA Dec 9 ATM C−P mid exceeds S−PV(K) by ~$2.20 (0.5% of spot) while call/put IVs still agree (43.5% vs 42.9%) — most likely stale post-close marks on one leg, not tradeable alpha; the Dec 9 TSLA IV print stands, but build no verdict on its price level. **(FACT + INFERENCE)**
- **No verdict:** SPY/QQQ Dec 18 parity is dividend-confounded (December distributions undeclared — Desk 2), so C−P cannot be closed against S−PV(K). **(UNVERIFIED as a parity check)**
- No parity violation is claimed anywhere; no box/parity arbitrage is asserted. **(FACT)**

### Verdict
- **Thesis:** Front-week IV sits below trailing 20d realized on all six names, but only AAPL/MSFT are readable — and there IV ≈ realized (fair, no edge). Every other "cheap vol" read this week is jump-contaminated or window-contingent.
- **Evidence:** clean-window AAPL 18.31% vs 19.57% and MSFT 27.51% vs 26.47%; NVDA 59.0% and TSLA 30.1% contingent; SPY/QQQ three jump days = ~73%/71% of variance; Dec 4 hump + Dec 9 uptick on all six; same-expiry IVs eased vs Dec 2.
- **What would change it:** (1) Dec 4 pull — TSLA clean, SPY/QQQ lose Nov 5; (2) ~Dec 22 pull — NVDA clean; (3) a verifiable free IV-history source — IV rank stays UNVERIFIED until then; (4) the Dec 4 payrolls/Michigan print — if the hump realizes as a large move, front IV was cheap; a quiet print confirms the hump was fairly priced event premium.

**Sources:** Yahoo Finance v7 options (cookie+crumb) + v8 chart, pulled this session ~13:27–13:47 PT Dec 3, 2026 — `https://query1.finance.yahoo.com/v7/finance/options/{SYM}` (+`?date=` per expiry), `https://query1.finance.yahoo.com/v8/finance/chart/{SYM}`; `~/workspace/hedge-desk-research/nightly/2026-12-02-iv-inputs.json` (STALE-labeled, `as_of` 2026-12-02T14:54:29-07:00); `~/workspace/hedge-desk-research/nightly/2026-12-03-iv-inputs.json` (LIVE, `as_of` 2026-12-03T13:27:08-08:00); Nasdaq earnings calendar API via the pull script (45-day scan, zero watchlist rows). Raw term-structure pull: `/tmp/desk3_term_structure_2026-12-03.json`.

**Items that could not be verified:** IV rank (no free IV-history source — UNVERIFIED, as before); SPY/QQQ Dec 18 parity (December distribution amounts undeclared); the exact MSFT next-earnings day (Jan 26 vs 27 — UNVERIFIED, carried from Dec 2); SPY/QQQ nearest-expiry IVs in the Dec 3 file (1.49%/4.54%, DTE 0 — failed closed as post-expiry residuals, superseded by live Dec 4 prints).

**Desk status: RAN CLEAN.** No desk failure. (Process flag on the Dec 3 iv-inputs pull — dead-expiry check missing — noted above for the nightly owner.)

## 4. Open Quant/AI Model Lab — Thu 2026-12-03

**Coverage (FACT, as of 2026-12-03):** arXiv q-fin Thu 3 Dec listing — 14 new + 10 cross + 10 replacements — read at source; all 24 new/cross abstracts opened individually. Note: the arXiv API returned HTTP 429 on the batch query and was **not** retried; no API coverage check was possible this run. SSRN/search leg run; GitHub leg skipped per the run brief's ban (no repo discovery/verification; code links noted, not verified). **22 new candidates, all scored with the repo module** (`hedge_desk.research_intelligence.assess_source`, never hand-scored). Run max **60** — no TEST, no INTEGRATE.

### Most decision-relevant (top 3, tied at 60 → WATCH)

1. **#503 Khan — "Does It Actually Run?" (SSRN 7677538, 60).** Reproducibility Attrition Ladder on 459 arXiv q-fin ML papers advertising code: only **1.5% execute to completion and emit output** (0 under the stricter rule); 180/432 cloned repos ship no dependency spec. The desk's rule — a code link is not reproducibility — now has a measured base rate. The ladder instrument itself is released as an installable package.
2. **#504 Zhang — Pre-registered audit of 91 LLM trading papers (arXiv:2611.18934, 60).** 51% of trading tests deduct no costs, 9% model costs from data; median window 12 months; of 51 papers whose test window may precede the model's training cutoff, **98% neither test after the cutoff nor evaluate live**; only 5 papers combine costs + leakage control + trial count. Directly usable as the desk's six-line reporting gate.
3. **#502 Nejatbakhsh et al — Valid inference with AI-generated covariates (arXiv:2612.02996, 60).** Earnings-call/filing-derived covariates: unweighted rectifier bias +0.0970 under informative validation; IPW removes it; temporal contamination collapses regression-calibration coverage 0.943 → 0.001 while label-anchored rectifiers stay centered. Any Desk 1 text covariate needs this treatment.
4. **#507 Pellathy — Gamma Capture vs Black-Scholes for 0-DTE (SSRN 7742798, 57, posted 2 Dec, revised today).** Skellam/barrier-crossing model; on SPX 2024–2025 closer than BSM to intrinsic at the close on most sessions from the same VIX1D reading. Direct Desk 3 challenger — worth a full-paper read and a desk replication.
5. **#506 Wang et al — S2E-Search point-in-time verifier (arXiv:2612.02480, 57).** 30.3% of registered raw-field observations are unavailable at the decision cutoff — operationalizes the desk's point-in-time doctrine and corroborates #471.

### New candidates (all abstracts read at source, 2026-12-03)

| # | Candidate | Score | Disp. | Why it matters |
|---|---|---|---|---|
| 502 | Nejatbakhsh et al — AI-generated covariates, clustered panels (2612.02996) | 60 | WATCH | Desk 1 text-covariate rectifier + leakage treatment |
| 503 | Khan — "Does It Actually Run?" reproducibility ladder, 459 papers (SSRN 7677538) | 60 | WATCH | 1.5% of q-fin ML artifacts execute; ladder instrument released |
| 504 | Zhang — Audit of 91 LLM trading papers (2611.18934) | 60 | WATCH | 51% no costs, 98% no leakage control; six-line gate |
| 505 | Wołyniak/Ślepaczuk — Forecast error → trading outcomes, hourly BTC (2612.03609) | 57 | WATCH | Honest null; decision-layer + cost accounting to copy |
| 506 | Wang et al — S2E-Search, point-in-time verifier (2612.02480) | 57 | WATCH | 30.3% of fields unavailable at cutoff |
| 507 | Pellathy — Gamma Capture vs BSM, 0-DTE SPX (SSRN 7742798) | 57 | WATCH | 0-DTE challenger; SPX 2024–25 |
| 508 | Che et al — Observable-augmented MOT, multi-asset exotics (2612.02887) | 54 | WATCH | Robust bounds narrow 47–66% (SPX/NDX autocallable) |
| 509 | Yadav/Petrat — Spectral pricing, two-asset knockouts (2612.03885) | 54 | WATCH | 0.002% vs FD; implementation accompanies paper |
| 510 | Levy/Merchant — Scaling past memorization (2612.03106) | 54 | WATCH | Corroborates #472; headline results "very likely memorized" |
| 511 | Gupta — Contract rolls change futures persistence benchmark (2612.04031) | 54 | WATCH | Roll-aware benchmarks: −1.59% RMSE (17 markets) |
| 512 | Gheidi/Jeon/Li — News-Implied Credit Risk (SSRN 7727818) | 54 | WATCH | Downgrades/defaults 1–12mo; Desk 7 HY OAS angle |
| 513 | Luo — Disclosure frequency/coverage/timing and returns (SSRN 7710239) | 54 | WATCH | Declining-DFC −58.7bp/mo (95% CI −81.5 to −35.9) |
| 514 | Asante et al — RNN variance-dependent SDF option pricing (SSRN 6553098) | 54 | WATCH | SPX options fit gains deep OTM/short-dated |
| 515 | Andreev/Howden — Cramér–Rao ceiling on IR from breadth (SSRN 7718718) | 54 | WATCH | IR ceiling 0.063–0.068/rebalance; own book nulls |
| 516 | Chen/Dávila — Geometric centering in CRR trees (2612.02489) | 51 | WATCH | Phase-gap coefficient test for tree pricer |
| 517 | Valeyre — Diffusion of the correlation matrix (2612.04096) | 51 | WATCH | Factor-vol model beats Wishart/Wright-Fisher |
| 518 | Chen/Lin/Omori — Tail risk, scale-mixture skew-t, Brent VaR/ES (2612.02999) | 51 | WATCH | Desk 5 Brent tail-risk method |
| 519 | Valeyre — Factor loadings linear in the rank (2612.04009) | 48 | WATCH | 9/14 characteristics rank-linear (large US) |
| 520 | Atchade/Bybee — Change-point Gaussian graphical models, S&P 500 (1707.04306, 2017) | 45 | WATCH | Band floor; newly cross-listed, not new research |
| 521 | Dhan/Natarajan — VolSDEFactor symbolic vol factors (2612.03947) | 45 | WATCH | Band floor; Chinese universes only — needs US replication |
| 522 | Rosaler et al — RL active weights (2612.04137) | 42 | ARCHIVE | 11-ETF PoC, no costs — band discipline |
| 523 | Taleb — Maximum ignorance probability, rare events (2612.03869) | 42 | ARCHIVE | Conceptual only, no desk lane |

All findings above are FACT per the abstract read at source (arXiv/SSRN, 2026-12-03); any desk use is INFERENCE until replicated. No code link in any candidate was verified (GitHub leg skipped).

### Movement / corrections
- **#476 Chen et al — Discount Rate News in Earnings Announcements: VERIFIED at source.** SSRN abstract (7727559) opened today: discount-rate shocks at earnings are as large as cash-flow shocks, scaling with shock persistence and firm duration (Chen/Singal/Whitelaw, 45pp, posted 24 Nov 2026). The Dec 2 UNVERIFIED flag is lifted; score 51 / WATCH unchanged. Desk 1 + Desk 7 joint relevance stands.
- **#343 Valeyre MaxVar: v3 → v4** (revised 2 Dec 2026; title extended with "a review"); same method/figures (risk-parity Sharpe 1.28/1.24/1.17); stays WATCH.
- **SSRN 7705802 (Adrian et al — excess volatility in prediction markets) NOT re-logged:** already excluded per 2026-11-12, re-confirmed 2026-11-25. Flag for the parent: its finding (Polymarket prices move 39% / Kalshi 23% more than the uncertainty they resolve; 4–5× in 90+ day markets) bears on Desk 7's Kalshi-odds reads if that exclusion is ever revisited.
- **Backlog found:** the ml-quant SSRN list was never triaged — Dec 2 used it only as a secondary summary. Seven backlog items were logged today; 18 more desk-adjacent titles (Deep Calibration of Exotic-consistent Models, TSMOM in the ETF Era, Fed dot plot as focal point, Sub-fill Fragmentation, Regime-Dependent Extreme Value on S&P 500 option portfolios, Backtested Profit Is Signal?, Hidden Sharpe Ratio, Code-Paper Consistency, and others) are recorded untriaged in the run note for a later run.
- Triage exclusions (no rows): 2612.02510, 2612.02530, 2612.02801, 2612.03200, 2612.03647, 2612.03801, 2612.04239, 2612.03133, 2612.03978 — all out of scope.

### Ledger confirmation
Appended **#502–#523** (22 rows) to `quant-lab-ledger.md`, verified on disk: 522 rows, max #523, no duplicates; dispositions **TEST 8 / WATCH 294 / INTEGRATE 12 / ARCHIVE 208**. #476 status updated (verified, flag lifted); #343 updated (v4); full 2026-12-03 run note appended. No TEST/INTEGRATE movement; run max 60.

**Desk status: RAN CLEAN.** No desk failure. (arXiv API 429 on the batch query, not retried — no API coverage check possible this run; listing read at source instead.)

## 5. Weather / War / Logistics Futures Events — Desk 5, Thu Dec 3, 2026

**Bottom line:** The Hormuz spike reversed. Oil opened Thu at a third straight gain (Brent $95.53, WTI $87.16 at 02:05 GMT) then fell hard all session — Brent −5.50%, WTI −3.12% vs Wed closes — on profit-taking plus the 4th straight EIA crude build and record US output. The two-day spike is now mostly (WTI) or fully (Brent) given back. Natgas went the other way: EIA storage drew −24 Bcf (bigger than every consensus print) and Jan gas settled +3.0%. Gold +2.29% while equities were flat-to-up — a commodity-specific day, not broad risk-off.

### 1. Catalyst triage

| Catalyst | Status | Evidence label |
|---|---|---|
| Hormuz — IRGC claims 6th tanker mine strike Thu Dec 3 (southern exit route) | Claim only; vessel unnamed, no independent confirmation | FACT that the claim was made (Reuters via keepthetale, Dec 3); occurrence/count UNVERIFIED |
| Hormuz — UKMTO-verified attack on LNG carrier *Glasgow* (Liberia-flagged, ADNOC-managed, ex-*GasLog Glasgow*); crew safe; crude tanker *Leader* drone-targeted Tue, crew safe | First independently verified vessel attack of the week — distinct from Iran's unverified mine claims | FACT (UKMTO verified report; India's shipping minister via gCaptain/thedailycontext, Dec 3) |
| Hormuz — Iran armed-forces chief Abdollahi threatened regional energy infrastructure if Iranian facilities are attacked (Wed) | Threat on the record; no strike reported | FACT (Reuters, Dec 2–3) |
| Houthi cruise missile at Riyadh intercepted Thu ~02:00 local; debris hit Olaya office tower, 4 injured | Escalation widening beyond Hormuz | FACT (Saudi Civil Defence via tradingnews, Dec 3) |
| EIA natgas storage, Thu Dec 3, 10:30 ET (w/e Nov 27): −24 Bcf to 3,834 Bcf | Slightly larger draw than consensus (WSJ survey −21, Reuters poll −14, NatGasWeather 21–23); well below 5-yr avg draw of 40 Bcf; +2.6% vs 5-yr avg, −2.3% y/y | FACT (EIA via WSJ/Seeking Alpha, Dec 3). Consensus range spans three surveys — no single "consensus" |
| EIA crude (carried from Wed Dec 2): +3.288M bbl to 422.2M bbl, 4th straight weekly build; output record 14.088M bpd, 6th straight weekly record | The bearish anchor for Thu's oil reversal | FACT (EIA via Reuters/BOE Report, Dec 2) |
| Section 301 (Nov 25 determinations, 14 economies) | No fresh follow-through Dec 3. Next dated items: Brazil hearing-appearance requests due Dec 7; Brazil comments Dec 30; general comments Jan 5, 2027; hearings Jan 25, 2027 | FACT (Foley, Dec 3; Legal 500, Dec 3) |
| OPEC+ posture | 2027 output decisions pushed to June; no new meeting | FACT (tradingnews, Dec 3) |
| USDA | Weekly export sales due Thu 8:30 ET — actuals NOT verified (see below). Next WASDE Thu Dec 10, 12:00 ET | Expectations only: corn 0.75–1.75 MMT, soy 0.75–1.6 MMT, wheat 0.35–0.6 MMT (Reuters survey via FarmProgress, Dec 3) |
| Huang Senate Banking hearing, Thu Dec 3, 10:00 ET | Held (>3 hrs, public). Huang acknowledged belief Nvidia chips are being smuggled to China; bipartisan grilling; board subpoena floated; Senate authorized subpoena for Commerce Sec. Lutnick. NVDA −1.3% Thu afternoon (intraday; close −0.76% — see Desk 1) | FACT (Reuters takeaways; USA Today live blog, Dec 3). Export-control/BIS overhang persists; no new company confirmation on the Dell/Supermicro halt |

### 2. Futures levels (as-of stated; Thu prints are intraday electronic, NOT official settles)

| Contract | Level | Change (recomputed from named closes) | As-of |
|---|---|---|---|
| WTI Jan-27 (CLF27) | $84.28–84.29 | **−3.12%** vs Wed close $86.99; **+2.28%** vs Mon $82.40 | Yahoo v8 chart, Thu 16:16 ET |
| Brent Feb-27 | $90.09–90.19 | **−5.50%** vs Wed close $95.33; ≈ flat vs Mon Feb-contract ~$90.44 (implied base — see basis note) | Yahoo v8 chart, Thu 16:16 ET; nabdmal corroborates $90.19, day range $90.06–93.02 |
| Natgas Jan-27 (NGF27) | Settled $3.659; $3.691 electronic | **+3.01%** vs Wed settle $3.552 (WSJ settle); Yahoo 16:16 ET +3.91% on same base | WSJ, 15:58 ET; Yahoo v8, 16:16 ET |
| Gold Feb-27 (GC=F) | $3,763.60 | **+2.29%** vs Wed $3,679.50 | Yahoo v8 chart, Thu 16:16 ET |
| Brent–WTI spread | $5.81 | Narrowed from $8.34 Wed — Brent fell harder than WTI | Computed from closes above |
| Term structure (OPIS, ~11:59 ET) | WTI Feb $84.37 vs Jan $85.54 = **−$1.17**; Brent Mar $91.07 vs Feb $93.80 = **−$2.73** | Backwardation intact, shape ~unchanged from Dec 2 (−$1.15 / −$2.70) | Morningstar/OPIS, Dec 3 11:59 ET |

**Basis note (CFA — reconcile before comparing):** Yahoo's BZ=F rolled series shows Mon Nov 30 $95.66 → Tue $94.79 (−0.91%), but that spans the Jan→Feb contract roll. The Dec 2 package's Tue Brent move (+4.81%) was computed on the Feb-27 contract alone (implied Mon Feb close ~$90.44). Second basis for the ~$90 Feb level: Equiti notes Brent "climbed from $90.00 to $95.33" over the five sessions to Dec 2. I carry the Dec 2 package's +4.81% on its Feb-contract basis and do **not** overwrite it with the rolled-series −0.91%. The Feb-contract Monday base itself is UNVERIFIED from a direct quote in my sources.

**Session path (FACT):** Early Thu (02:05 GMT) Brent $95.53 / WTI $87.16 — the "third straight day of gains" headlines. By 15:18 GMT Brent $93.18 / WTI $84.88; by 16:16 ET Brent $90.09 / WTI $84.28. Morning headlines are stale; the day was a reversal, not a continuation. Driver per Reuters/Oilprice/Ship&Bunker: profit-taking in thin trade + the EIA build/record output + rising global-supply forecasts outweighing shipping risk. BofA view (single basis, analyst claim): governments replenishing war-depleted reserves could add a $10–20/bbl premium next year.

**Physical flows (FACT, Reuters):** Gulf loadings averaged 18.4M b/d in Nov, >83% of pre-war levels; Hormuz crude/fuel flows >80% of pre-war in Nov. AP: tankers shuttle at night with AIS off, offloading in the Gulf of Oman — the improvised system keeping flows moving; prices ~30% above pre-war. Asian spot LNG ~$28.40/MMBtu, +173% vs late Feb; European gas storage ~65% full, ~18 pts below seasonal average (single basis: Kpler/Global Energy Flow via Reuters as carried by keepthetale).

**Natgas read (FACT + INFERENCE):** The −24 Bcf draw beat consensus but is seasonally light (5-yr avg −40 Bcf); surplus still growing, with the next two EIA reports expected much lighter than normal (NatGasWeather via WSJ). The rally driver per WSJ/Barchart: steady supply/demand, record LNG feedgas (19.9 Bcf/d Dec-to-date vs Nov record 19.6), near-record fund shorts covering, cooler Dec 7–10 model runs. [INFERENCE] This is a positioning/weather-model rally on a still-bearish winter fundamental (2-wk HDD outlook 293 vs 10-yr norm 330; El Niño mild) — not a storage-scarcity move.

**Equity context (FACT, Yahoo v8):** SPY $739.27 (+0.06% vs Wed $738.86 — Desk 5's fetch; Desk 3's later fetch revised the close to $739.18, +0.04%); QQQ $672.16 (+0.89% vs $666.26). Equities did not follow oil down — no broad risk-off read.

### 3. What the curves appear to be pricing

[INFERENCE] Oil: a disruption-risk premium that is deflating, not compounding — prompt backwardation persists (fear premium in the front month) but the market now treats the Hormuz attacks as a shipping-cost/floor story, not a supply-loss story, with the 4th straight US build and record output as the counterweight. Floor watch: Dec 1 lows (~$91.60 Brent / ~$83.30 WTI per tradingnews). Natgas: a short-covering + LNG-export floor under a mild-winter cap — upside needs a colder model run, not another light draw. Gold: a haven bid (+2.29%) decoupled from oil's fall, consistent with geopolitical headline risk rather than inflation.

### 4. Desk 7 read-through (INFERENCE, not Desk 7's tally)

The Dec 2 package's inference — a *sustained* crude rise would feed core PCE with a lag — is weakened by today's reversal: WTI is +2.28% vs Monday and Brent Feb is roughly flat vs Monday on its own contract. No sustained-rise signal today; no Desk 7 tally change implied from this desk.

### 5. What would change it

Named-vessel confirmation (or refutation) of the mine strikes; a confirmed Hormuz flow cut or closure; OPEC+ moving its June 2027 decision forward; EIA builds reversing into draws; a colder turn in the Dec 7–10 weather models for natgas; USDA export-sales actuals (UNVERIFIED — see below).

### 6. UNVERIFIED items (fail-closed)

- **USDA weekly export sales actuals (due Thu 8:30 ET):** not obtained. Search returned only pre-release expectations and a stale aggregator page whose "last week" corn figure (1.29 MMT) contradicts FarmProgress's verified prior-week print (1.928 MMT) — that page is not today's report and its numbers are not carried.
- **Official Thu Dec 3 oil settles:** not verified from a wire at write time (16:26 ET). All Thu oil levels above are intraday electronic prints as of 16:16 ET.
- **IRGC's claimed 6th tanker strike (Thu) and the five claimed Dec 1–2 strikes:** occurrence/count UNVERIFIED — no vessel name, flag, or owner named; no independent maritime-agency confirmation. The *Glasgow* LNG-carrier attack is the only independently verified vessel incident this week.
- **Feb-27 Brent Monday close (~$90.44):** implied from the Dec 2 package's +4.81%, not directly quoted in my sources.

### Sources
Yahoo Finance v8 chart (CL=F, BZ=F, NG=F, GC=F, SPY, QQQ — pulled Thu Dec 3 ~16:16–16:26 ET); Reuters via Euronext (Dec 3, oil falls/rises); Oilprice.com (Dec 3); Ship & Bunker (Dec 3, 15:18 GMT); Morningstar/OPIS Nymex Overview (Dec 3, 11:59 ET); WSJ natgas (Dec 3, 15:58 ET) and Seeking Alpha EIA natgas (Dec 3, 10:30 ET); thedailycontext.com (Dec 3, Glasgow/Leader identification); tradingnews.com (Dec 3, oil + natgas); FarmProgress morning market review (Dec 3, export-sales expectations); Foley (Nov 30) and Legal 500 (Dec 3) on Section 301; Reuters takeaways + USA Today live blog (Dec 3, Huang hearing); Dec 2 package §5 (EIA crude print, Hormuz claims, WTI Tue settle $86.41).

**Desk status: RAN CLEAN.** No desk failure.

## 6. Box / Parity Observer

**Bottom line: no new parity violation.** No new index-methodology doc or published parity-violation analysis surfaced today; the items below are a fresh box-rate print and one execution-plumbing approval not previously logged — neither changes a parity read. [INFERENCE from sources below; no desk-run parity computation performed today]

- **SPX box-implied financing curve, Dec 2 print (new)** — Haven SPX Box Rate, published Dec 2, 2026 from Dec 1 session data: 1M **4.55%**, 3M **4.63%**, 6M **4.79%**, 1Y **5.01%**, 2Y **5.08%**. 1M up 14bp vs Nov 30 (4.41%); 1Y up 7bp vs Nov 30 (4.94%). Curve still upward-sloping and above the Nov 12 Solvinc long-end read (5.16% at 435 days was the prior print's long end; today's 2Y is 5.08%) — no negative-rate or inverted-box signal, i.e. no arbitrage. [FACT as a reported vendor measurement — single source, indicative rates derived from executed SPX box trades via OPRA/Databento, not executable quotes; https://haven.finance/rates]
- **Cboe stop-limit complex orders approved, Nov 19 (catch-up — not previously logged)** — SEC granted accelerated approval of SR-CBOE-2026-024, allowing stop-limit complex orders and a new Stop-Limit Complex Order Auction (SCOA). [FACT — SEC Release No. 34-106945, Nov 19, 2026; http://www.sec.gov/files/rules/sro/cboe/2026/34-106945.pdf] Execution plumbing for multi-leg (incl. box/spread) orders, not a parity-rule change; no parity impact expected. [INFERENCE]
- **Watch item, unchanged: S&P style pro-forma files due tomorrow, Dec 4** — ahead of the Dec 21, 2026 growth/value methodology effective date (already covered Dec 2). No new development today. [FACT — as reported Oct 24, 2026; https://wisevoter.com/world/us/2026/10/24/sp-indices-revise-style-methodology]
- **Nothing else material.** No new Cboe/SEC parity-relevant filing today; SR-CBOE-2026-085 (SPXO fee surcharge, QCC fees) remains open for comment through Dec 9, 2026 with no parity implication. [FACT — SEC Release No. 34-106897; http://www.sec.gov/files/rules/sro/cboe/2026/34-106897.pdf]

**Verdict:** thesis — quoted SPX parity remains tight, box-implied financing is the market's own discount rate; evidence — Dec 2 box curve prints a normal upward slope with no inversion; what would change it — a Haven/box print showing an inverted or negative implied rate, or a new Cboe/OCC methodology filing touching SPX settlement or box treatment.

**Desk status: RAN CLEAN.** No desk failure.

## 7. Bonds & Rates desk (Desk 7 — consolidated deliverable)

**Tally UNCHANGED: 5 HIKE / 0 CUT / 5 NEUTRAL. Call UNCHANGED: 25bp hike on Dec 9** (FOMC Dec 8–9, decision Dec 9, 14:00 ET, with SEP/dots). Today's only new print — initial claims w/e Nov 28 — strengthens the labor leg rather than changing it. Every number below is from a pull run this session unless labeled carried.

### Rates table — FRED daily, observations Dec 2 (Tue close)

Module `rates_desk.rates_environment()` returned `REAL_FRED_RATES`, `as_of` 2026-12-03, source `fred-public-csv-http-200`. [FACT — repo module pull this session]

| Series | Dec 2 | Dec 1 | Change |
|---|---|---|---|
| Fed funds effective (DFF) | 3.89% | 3.89% | 0bp — flat third straight print (Nov 30, Dec 1, Dec 2 all 3.89%) |
| 2Y Treasury (DGS2) | 4.86% | 4.84% | +2bp |
| 10Y Treasury (DGS10) | 5.07% | 5.06% | +1bp — above 5.00% for a second straight close |
| SOFR | 3.99% | 4.02% | −3bp |
| OBFR | 3.88% | 3.88% | 0bp |

**2s10s slope — my own arithmetic on same-date levels** (per conditional-keep F1–F9, the module's slope/change fields are NOT cited): Dec 2: 5.07 − 4.86 = **+21bp**; Dec 1: 5.06 − 4.84 = **+22bp**. Slope **narrowed 1bp**, still upward-sloping; the curve flattened because the front end (+2bp) outran the long end (+1bp). [FACT — arithmetic on the FRED levels above]

**Funding spread — my own arithmetic on same-date levels:** Dec 2: SOFR 3.99 − EFFR 3.89 = **+10bp**; Dec 1: 4.02 − 3.89 = **+13bp**. Spread **narrowed 3bp**. No funding stress: SOFR easing while EFFR is pinned, and the spread sits well inside normal year-end noise. [FACT]

### Core indicators — today's reads

| Indicator | Trigger rule | Today's read | Verdict | Broker POV — discount rate / margin of safety |
|---|---|---|---|---|
| Core PCE (PCEPILFE, BEA via FRED) | HIKE if y/y > 2.5% or m/m > +0.25% | Oct 131.312; **y/y +3.26%**, **m/m +0.29%** (recomputed: (131.312−127.165)/127.165 = +3.261%; (131.312−130.929)/130.929 = +0.293%; Sep revised 130.902 → 130.929) | **HIKE** | Anchor the discount rate to the higher regime. The target variable is 126bp above the 2.5% tripwire; no re-anchoring on a soft CPI print. Next PCE print is the re-anchor date. |
| Breakevens (T5YIE / T10YIE, FRED) | HIKE if > 2.75%; NEUTRAL 2.0–2.5% | **2.19% / 2.16%** (Dec 2; 5Y 2.20% Dec 1 → 2.19%) | **NEUTRAL** | Anchored expectations: no credibility crisis in the bond market — room for 25bp, not a forced 50bp. Tripwire is a break above 2.75%. |
| Michigan expectations (MICH, U-M) | HIKE if yr-ahead > 3.5% | **3.7% yr-ahead, Nov final** (U-M release Nov 20; prelim 4.3%, Oct 4.7%) — *carried from standing brief, not re-pulled this session* | **HIKE** | Do not average with breakevens: 3.7% vs 2.16% is still a credibility gap, but only 20bp above the tripwire — the thinnest HIKE margin in the set. A Dec 4 prelim below 3.5% flips this NEUTRAL. |
| Payrolls, 3-mo avg (PAYEMS, BLS via FRED) | HIKE if > +150k; CUT if < +50k | **+137k** (Jul 158,882 → Aug 159,068 +186k; Sep 159,128 +60k; Oct 159,293 +165k; (186+60+165)/3 = 137) | **NEUTRAL** | Apply the rule as written. One +165k print is noise; the average is the signal. No labor-deterioration case for a hold. |
| Initial claims, 4-wk avg (ICSA, DOL via FRED) — **TODAY'S NEW PRINT** | CUT if > 300k; NEUTRAL < 250k | **w/e Nov 28: 181,000** (DOL release Thu Dec 3, 8:30 ET); **4-wk avg 194,000** ((202+202+191+181)/4), down from the Dec 2 package's 196,000; lowest weekly print in the 8-week window | **NEUTRAL** | The fastest labor signal is *improving*, not deteriorating. 106k below the CUT tripwire. Check again Thursday; this is the line that would turn first, and it is moving the wrong way for a hold. |
| Job openings (JTSJOL, BLS via FRED) | HIKE if 3-mo change positive | **7,739k, Oct 2026** (Sep 7,525k; Aug 7,190k); +549k vs Aug, +214k m/m; highest since May 2024 | **HIKE** | Demand has not rolled over: rules out the "labor is cracking" case. Corroborates payrolls — filled jobs plus unfilled demand. |
| Real GDP (GDPC1, BEA via FRED) | HIKE if > 2.5% annualized | **Q3 +4.3% annualized** (recomputed: (24,665.201/24,408.011)^4 − 1 = +4.28%; Q2 24,408.011, Q3 24,665.201; second estimate Nov 25) | **HIKE** | Above-trend growth removes the "restraint is biting" objection. Growth is the backdrop, not the trigger. |
| Housing starts (HOUST, Census via FRED) | CUT if −5% over 3 months | **1,309k, Oct** (Sep revised 1,221k → 1,191k; Aug 1,280k; Jul 1,369k); **Jul→Oct −4.4%** ((1,309−1,369)/1,369), inside the −5% tripwire by 0.6pp; **Oct +9.9% m/m** (1,191 → 1,309) | **NEUTRAL** | The rebound saved it: Jul→Sep was −13.0%, but October's +9.9% pulled the trailing 3 months inside the tripwire. Closest NEUTRAL in the set after Michigan — a weak Nov print re-arms the CUT case. This is the evidence a hold argument would cite; the call stays 25bp, not 50bp, partly because of it. |
| High-yield OAS (BAMLH0A0HYM2, ICE BofA via FRED) | CUT if > 5.00%; NEUTRAL < 4.00% | **3.48% (Dec 2)**, down from 3.51% Dec 1 (−3bp) and 3.77% Nov 25–26 peak (−29bp off peak) | **NEUTRAL** | No stress: credit is easing, not tightening on its own. No defensive action; watch is a break above 5.00%. |
| FOMC vote & guidance (federalreserve.gov) | HIKE if dissents favor tightening / language hawkish | Oct 28: held 3.75–4.00%, **10–2, Cook + Hammack dissenting for +25bp**; statement: "Inflation remains elevated." Nov 18 minutes: "almost all" expect further hikes; ">25bp could warrant consideration in December"; hold a "close call" for some. — *carried from continuity, no new speaker this session* | **HIKE** | Weight the vote above any single print. Disconfirming voice noted: Gov. Waller is the one named speaker for 50bp in December or an explicit January-hike signal (Nov 10 London speech; Nov 18 CNBC). |

**Tally check:** HIKE 5 (core PCE, Michigan, JOLTS, GDP, FOMC) / CUT 0 / NEUTRAL 5 (breakevens, payrolls, claims, housing, HY OAS). Unchanged from Dec 2.

**Reconciliation note (parent):** Desk 7's report states the claims 4-wk avg is "down from 196,500 w/w (−2,500)" while the Dec 2 package carried 196,000 (weeks 189/191/202/202). The 194,000 average is verified arithmetic from the four named weeks (202+202+191+181 = 776 / 4). The 500 gap between the two prior-average figures is likely a FRED ICSA revision — **UNVERIFIED**; the −2,000 decline vs the Dec 2 package's published 196,000 is the verifiable figure.

### Market pricing vs the indicator read

**Kalshi — direct API pull this session, Thu Dec 3 ~13:26 PT** (series `KXFEDDECISION`, `_dollars` fields; `last_price_dollars` / `yes_bid_dollars` / `yes_ask_dollars` / `previous_price_dollars`):

| Contract | Last | Bid / Ask | Prev | vs Dec 2 ~13:30 PT |
|---|---|---|---|---|
| Dec-2026, 25bp hike (KXFEDDECISION-26DEC-H25) | **$0.95** | 0.94 / 0.95 | $0.93 | $0.94 → $0.95 (+$0.01) |
| Dec-2026, >25bp hike (H26) | **$0.05** | 0.04 / 0.05 | $0.05 | unchanged |
| Dec-2026, hold (H0) | **$0.02** | 0.01 / 0.02 | $0.02 | unchanged |
| Dec-2026, cuts (C25 / C26) | **$0.01 / $0.01** | — | $0.01 | unchanged |
| **Dec total hike (H25+H26)** | **$1.00** | — | — | $0.99 → $1.00 |
| Jan-2027, 25bp hike (KXFEDDECISION-27JAN-H25) | **$0.62** | 0.60 / 0.62 | $0.65 | $0.65 → $0.62 (−$0.03) |
| Jan-2027, >25bp (H26) | **$0.03** | 0.02 / 0.03 | $0.02 | +$0.01 |
| Jan-2027, hold (H0) | **$0.35** | 0.33 / 0.35 | $0.31 | $0.31 → $0.35 (+$0.04) |
| **Jan total hike** | **$0.65** | — | — | unchanged at $0.65 |

Five Dec lasts sum to $1.04 (4-cent over-round). [FACT — Kalshi trade API, Dec 3]

**CME FedWatch — secondhand only** (no public text API; labeled secondhand, never direct): Fox Business today (claims article) reports the tool at **93.5% for 25bp, 6.5% for 50bp**; TalkMarkets reports "early this week" 91–92% / 8–9% (stale); Dec 2 reads were 88.9% / 11.1%. A futures-derived tracker using the FedWatch method (predictionmarketspicks, updated Dec 3 2:00 PM ET) shows 98.6% for 25bp — an outlier against both the tool reads and Kalshi; it is method-derived, not the tool, and is NOT averaged in.

**Disagreements, named:** (1) Direction — no disagreement: Kalshi $0.95 vs FedWatch ~93.5% for 25bp, within 1.5pp. (2) Tail — FedWatch's 50bp tail (~6.5%) runs ~1.5pp fatter than Kalshi's $0.05; the gap narrowed from Dec 2 (11.1% vs $0.05). (3) January — composition shifted under a flat total: total hike still $0.65 (2-in-3), but the 25bp leg softened $0.03 while hold firmed $0.04 — the market is slightly less sure January is the *next* hike, not less sure a hike comes. (4) Indicators vs markets on size — the indicator set votes direction, not size; no rule distinguishes 25bp from 50bp, and Waller remains the only named 50bp voice against a Committee whose minutes say ">25bp could warrant consideration."

### Graham lens

10Y 5.06% (Dec 1) → 5.07% (Dec 2): Gordon multiple at g = 3.00%, 1 ÷ (r − g): 48.54x → 48.31x, **−0.48%** day-over-day — arithmetic, not opinion. Duration ≈ 8 puts the +1bp move at ≈ −0.08% on a 10-year position. Cumulatively since the Nov 6 anchor (4.86% → 53.76x), the multiple has compressed **−10.1%** (53.76x → 48.31x): any intrinsic-value estimate carried at the old anchor overstates value by ~10% on this sensitivity. Re-anchor to 5.07%. The bond side pays ~5% on a contractual claim; equity risk must be compensated from price. [INFERENCE from the FACTs above]

### Verdict

- **Thesis:** 25bp hike Dec 9. Core PCE (+3.26% y/y, 126bp above the tripwire), a 10–2 vote with two hawkish dissents, minutes pointing to further hikes, record labor demand (JOLTS 7,739k) and +4.3% growth all point one way; nothing in the set points the other way — the CUT column is empty and the two closest NEUTRALs (Michigan 20bp above its tripwire, housing 0.6pp inside its) are not flipping today.
- **Evidence:** the tables above; Kalshi total hike repriced $0.99 → $1.00; FedWatch secondhand ~93.5% for 25bp; claims — the fastest labor signal — improved to 181k with a 194k 4-week average.
- **What would change it:** (a) Nov jobs report + Michigan prelim **Fri Dec 4, 8:30 ET** — a Michigan prelim below 3.5% flips Michigan NEUTRAL (tally 4/0/6; direction unchanged, margin thinner); a payrolls print that drags the 3-mo avg under +50k would flip payrolls CUT; (b) claims 4-wk avg above 300k — nowhere near at 194k; (c) a named speaker arguing for a hold, or SEP dots showing the Committee done after December. Nov CPI lands **Dec 10, 8:30 ET** — after the decision; it frames January, it cannot change December.

### Sources with as-of (all pulls this session unless noted)

- Rates + funding: repo `rates_desk.rates_environment()`, FRED daily series, observations Dec 2, pulled Dec 3 ~13:26 PT — REAL_FRED_RATES.
- Core indicators: FRED series PCEPILFE, T5YIE, T10YIE, PAYEMS, ICSA, JTSJOL, GDPC1, HOUST, BAMLH0A0HYM2, SOFR, DFF, OBFR via `rates_desk.fred_series_rows`, pulled Dec 3 this session. Note: GDPC1 fetch timed out twice (status 0) before succeeding on retry — final Q3 level verified, no value substituted.
- Claims print: DOL release Dec 3, 8:30 ET, w/e Nov 28, via FRED ICSA.
- Michigan Nov final 3.7%, Nov 18 minutes language, Waller positions, Oct 28 vote: carried from standing brief/continuity — not re-pulled this session.
- Kalshi: api.elections.kalshi.com trade API v2, direct, Dec 3 ~13:26 PT.
- FedWatch: secondhand reads only (Fox Business Dec 3; TalkMarkets; Dec 2 reads via gate.com/mtimes); futures-derived 98.6% tracker flagged as method-derived outlier.

### Could not verify

- **Michigan Nov final 3.7%** — carried from the standing brief (U-M release Nov 20); not re-pulled from U-M this session. The 20bp margin above the 3.5% tripwire is therefore brief-sourced, not freshly verified; Dec 4 prelim is the re-check.
- **FedWatch direct read** — UNVERIFIED by design (embedded app, no public text API); only convergent secondhand reads are reported, labeled as such.
- A Fox Business headline ("jobless claims plunge to lowest level since 1969") was seen in search results but is NOT adopted: the 181k print is verified via FRED, the "since 1969" framing is not verified and is not cited as fact.

No dashboard, no second page — this section is the Desk 7 deliverable.

**Desk status: RAN CLEAN.** No desk failure. Module `rates_environment()` returned REAL_FRED_RATES (observations Dec 2).

---

## Package verification

- File: `~/workspace/hedge-desk-research/2026-12-03.md` — written and re-read from disk.
- All seven desk sections present: 1 Earnings, 2 Dividend, 3 Premium (IV), 4 Quant Lab, 5 Futures Events, 6 Parity, 7 Bonds & Rates. No desk failed; no desk dropped.
- IV inputs: Dec 2 file STALE-labeled (as_of Dec 2 14:54 PT, inside 26h guard); live Dec 3 file as_of Dec 3 13:27 PT, verified on disk.
- Ledger: quant-lab candidates #502–#523 appended and verified on disk (522 rows, max #523).
- Carried forward: MSFT earnings working date Jan 27 (minority Jan 26, exact day UNVERIFIED); SPY safe exercise deadline Wed Dec 16 (corrected from Thu Dec 17); revised clean-read calendar (Nov 5 drops out on the Dec 4 pull); Dec 4 four-field commitment (W48 §4) stands for tomorrow's run; no LOO-RV turnover flag rides this package.
- Process flags for follow-up (not in-package failures): Dec 3 iv-inputs pull did not fail closed on the dead Dec 3 expiry (SPY 1.49% / QQQ 4.54% residuals in the file — do not use); Desk 7 claims prior-average 500 gap (likely FRED revision, UNVERIFIED); arXiv API 429 (no API coverage check this run — listing read at source instead).
