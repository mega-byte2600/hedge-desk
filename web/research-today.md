# Hedge-desk daily research — Fri 2026-12-04

**Run:** Fri Dec 4, 2026, 13:30 PT. Research and input only — no git, no PRs, no code changes, no GitHub operations. Watchlist: SPY, QQQ, AAPL, MSFT, NVDA, TSLA. Labels: FACT = primary source + as-of; INFERENCE = stated logic from FACTs; SPECULATION = untested; UNVERIFIED = looked, could not confirm. Lens: value investor — mispricings, intrinsic-value gaps, margin of safety.

## Market snapshot — Dec 4 closes (FACT — Yahoo v8 chart, pulled this session ~13:30–13:45 PT)

| Symbol | Close | Day move | vs Dec 3 close |
|---|---|---|---|
| SPY | $728.08 | −1.50% | $739.18 → $728.08 |
| QQQ | $654.41 | −2.64% | $672.16 → $654.41 |
| AAPL | $345.87 | −0.28% | $346.85 → $345.87 |
| MSFT | $450.00 | −3.66% | $467.11 → $450.00 |
| NVDA | $138.81 | −7.81% | $150.57 → $138.81 |
| TSLA | $410.65 | −3.32% | $424.76 → $410.65 |

All % recomputed from the two closes named. NVDA is now **−42.96% from the Oct 6 high ($243.37)**.

## Synthesis — the 5 most decision-relevant items

1. **Desk 7 tally flips to 4 HIKE / 1 CUT / 5 NEUTRAL (was 5/0/5) — but the Dec 9 25bp hike call HOLDS, narrower.** Payrolls (BLS, 8:30 ET): −6,000 in Nov vs +85k consensus, with Sep/Oct revised down a combined −78k; 3-mo avg +47k falls below the +50k CUT tripwire — the first CUT in the tally since Dec 3. Michigan Dec prelim (U-M, 10:00 ET): yr-ahead expectations 3.5%, exactly at the >3.5% tripwire, not above it — flips HIKE → NEUTRAL (knife-edge: unrounded value / Dec 18 final could restore HIKE). Neither print touches the call's pillars: core PCE still fires both tripwires (+3.26% y/y, +0.29% m/m) and the Committee has stated its lean (10–2 vote, two hike dissents). Kalshi 25bp 95%, FedWatch 25bp 94.6%; the 50bp tail fell to 2–5% after payrolls. (§7)
2. **NVDA −7.81% to $138.81 on a reported 10-Q filing delay — governance is now a filing event, not just a probe.** Semafor (Fri morning, corroborated by Barron's, MarketWatch, Seeking Alpha, Fool, ETF.net) reports Nvidia is expected to miss today's Dec 4 10-Q deadline (5:30pm ET cutoff); EDGAR verified ~13:35 PT: no 10-Q or NT 10-Q filed, latest filing a Dec 2 Form 3. Delay is reported, not confirmed — a filing could still land by the cutoff; if missed, NT 10-Q due Mon Dec 7 and a 10-Q by Dec 9 is deemed on time. House Foreign Affairs published its five-point Teter summary Dec 2 (draft H200 conditions shared with Alibaba/ByteDance for edits; Maginfra/New Matrix facilitator requests; Teter says he was not the export-compliance owner, contradicting Huang). A reported SEC accounting examination is UNVERIFIED. (§1, §5)
3. **The Dec 4 event realized bigger than front IV implied on 5 of 6 names — front IV was cheap into payrolls/Michigan, in hindsight.** Day move vs premarket 0-DTE implied daily move: SPY 1.65×, QQQ 1.81×, MSFT 1.77×, NVDA 1.93×, TSLA 1.15×; AAPL 0.25× (quiet). The back of the curve repriced higher into FOMC/CPI week (Dec 9/11/18 IVs up 2–15pp vs Dec 3) while the Dec 7 front collapsed post-event. Live Dec 11 IVs (first expiry after CPI Dec 10): SPY 18.44%, QQQ 28.89%, AAPL 23.96%, MSFT 37.44%, NVDA 72.10%, TSLA 46.73%. **Window-contingent calendar corrected:** Nov 5's return did drop out, but Nov 23 replaced it as the variance driver (SPY 38.2%, QQQ 34.9%, NVDA 63.7%, TSLA 39.1%) — SPY/QQQ/NVDA/TSLA stay WINDOW-CONTINGENT; first clean read is now the ~Dec 23 pull, not Dec 4. Only AAPL (21.8%) and MSFT (14.9%) are clean, and there IV ≈ realized — fair, no edge. IV rank UNVERIFIED (no free IV-history source). (§3)
4. **Oil gave back the Hormuz spike in full and is testing the Dec 1 floor.** WTI $83.03 (−1.58% vs Thu settle $84.36), Brent $91.48 (−1.57% vs Thu $92.94); both at/below the Dec 1 intraday lows (~$83.30 / ~$91.60). IRGC claimed 3 more tankers hit mines overnight (6 claimed in 4 days, 0 vessels named, 0 verified; US official called the Tue claims false; UKMTO issued no matching alerts). Structural change: Kpler says Iran's floating crude cushion outside the Gulf is now nearly zero — the blockade is biting for real — but the market treats it as a China-specific problem, not a global one (US output at a record 14.088M bpd, 4th straight EIA build). Gold +1.02% ($3,809.30) on a haven bid while oil fell. (§5)
5. **Quant Lab: 17 new candidates, run max 62 — and one paper that could change Build 3's construction.** Fang, "Time-Series Momentum in the ETF Era" (SSRN 7670198, 57, WATCH): the long-short TSMOM premium has decayed; case for long-only vol-targeted trend allocation — if the decay holds on desk data, the TSMOM trend gate's long-short construction needs re-examination before any green-light. Run max: Muhle-Karbe et al, "Benchmarking Deep Hedging" (62, WATCH) — NN hedging beats practitioner delta hedging historically but "rarely survives out-of-sample tests"; the honest OOS null is the desk-usable part. purgedcv 1.0.5 released today (five 1.0.x patches in 18 days, no changelog — contents UNVERIFIED); pin stays 0.1.11. (§4)

## Corrections to prior packages (carried into this run)

- **Oil basis (Dec 3 package, §5 — superseded):** its Thu oil levels (Brent $90.09 / WTI $84.28) were intraday electronic prints at 16:16 ET, NOT settles. Official Thu settles: Brent **$92.94** (−2.51% vs Wed $95.33), WTI **$84.36** (−3.02% vs Wed $86.99). The Dec 3 package's "Brent −5.50%" was an intraday-vs-close move; the true Thu settle move was −2.51%. Brent–WTI spread $8.45 (the Dec 3 package's $5.81 was computed on intraday prints — superseded). Yahoo's futures daily bars are dated one day earlier than the session (verified against Reuters settles).
- **Clean-read calendar (Dec 3 package, §3 — amended):** the "first clean read Dec 4" line is withdrawn. Nov 5's *return* did leave the window, but Nov 23's share rose as the variance sum shrank, so SPY/QQQ/NVDA/TSLA remain window-contingent. First clean read: ~Dec 23 pull. (Desk 3 recomputed realized and max-share from Yahoo closes, matching the IV-inputs file to 4dp on all six symbols.)
- **TSLA Dec 9 parity flag (Dec 3 package, §6 — resolved):** the Dec 3 live pull showed TSLA Dec 9 ATM C−P exceeding S−PV(K) by ~$2.20, read as likely stale post-close marks. Today's fresh live pull (Desk 3) shows TSLA Dec 9 gap −$0.06 — passes within spread. The anomaly does not reproduce on today's marks, consistent with the stale-marks hypothesis. Do not carry the Dec 3 flag as a live signal.
- **Payrolls / claims dates (Dec 3 package):** the Nov 27 claims date error stands corrected — the next claims release was Dec 3 (181k, 57-year low), not Nov 27.

## Desk status

| Desk | Status |
|---|---|
| 1. Earnings Event | RAN CLEAN |
| 2. Dividend Opportunity | RAN CLEAN |
| 3. Overnight Premium (IV) | RAN CLEAN |
| 4. Open Quant/AI Model Lab | RAN CLEAN |
| 5. Futures Events | RAN CLEAN |
| 6. Box/Parity Observer | RAN CLEAN |
| 7. Bonds & Rates | RAN CLEAN |

No desk failed. No desk section was dropped or invented.

---

## 1. Earnings Event desk

**Verdict: No watchlist earnings in the next 2 weeks — nothing in the window. The material item today is NVDA: a reported 10-Q filing delay (deadline today) drove the stock −7.81% to $138.81, and the House committee's Teter summary widened the export-control probe.**

### Window check — Dec 4–18, 2026

Nasdaq earnings calendar API returned live rows (rCode 200) on all 11 dates checked (205 rows total) with **zero watchlist symbols on any of them**. [FACT — Nasdaq earnings calendar API, live pull Fri 2026-12-04 ~13:30 PT] SPY and QQQ are ETFs and report no earnings. No options-implied expected move or historical earnings-day move exists inside the window; both are not applicable, not estimated.

**Yahoo calendarEvents data gap (new today):** Yahoo Finance v10 quoteSummary `calendarEvents` (cookie+crumb handshake, pulled this session) returned **no `earningsDate` for any of the four single names** — the field is null for MSFT, AAPL, TSLA and NVDA. [FACT — Yahoo v10, Dec 4 pull] Yesterday's pull carried Jan 27 / Jan 28 dates with `isEarningsDateEstimate: false`. This is a Yahoo-side gap, not evidence the dates moved; Nasdaq is the lead source today and its Jan 27 rows are unchanged (see below). The AAPL Jan 28 and NVDA Feb 24 dates therefore rest on the Dec 3 Yahoo pull + secondary sources and are **carried, not re-verified today**.

### Next report per watchlist name (all outside the window; all estimates, not company-confirmed)

| Symbol | Next report | Timing | Consensus EPS | Implied move | Note |
|---|---|---|---|---|---|
| MSFT | **Jan 27, 2027** (lead strengthened) | After close (est.) | $4.86 (Nasdaq, 14 ests); rev ~$96.7B | ±4.5% (ApexVol, Dec 3 — not re-pulled today) | Jan 26 list populated (75 rows), no MSFT — Jan 27 lead now stronger |
| AAPL | Jan 28, 2027 (carried) | After close (est.) | $2.91 (range 2.83–3.18); rev ~$156.4B | UNVERIFIED | Nasdaq Jan 28 list populated (73 rows), **no AAPL row yet** — not populated, not a contradiction; Yahoo returned no date today |
| TSLA | Jan 27, 2027 | After close (est.) | **$0.24 (Nasdaq, 11 ests)** vs $0.50 (Yahoo) — basis conflict stands | UNVERIFIED | TipRanks minority says Feb 3 |
| NVDA | Feb 24, 2027 (carried) | After close (est.) | $2.88 (2.80–3.11); rev ~$130.8B | UNVERIFIED | Nasdaq Feb 24 returns 0 rows — not yet populated |

Sources: Nasdaq earnings calendar API (MSFT + TSLA rows on Jan 27; Jan 26 list 75 rows, no MSFT; Jan 28 list 73 rows, no AAPL; Feb 24 list 0 rows); Yahoo v10 calendarEvents Dec 3 pull (carried for AAPL/NVDA dates). **All four dates remain UNVERIFIED as company-confirmed** — no 8-K / IR notice confirms any of them.

**MSFT date: Jan 26 vs Jan 27 — Jan 27 lead strengthened, not settled.** [FACT] Nasdaq Jan 27 list (114 rows) carries MSFT $4.86 / 14 ests and TSLA $0.24 / 11 ests; the Jan 26 list (75 rows, populated) again omits MSFT. The Jan 26 camp remains the Finnhub-derived feed family ($4.96 / $98.63B, a different estimate vintage). [INFERENCE] A second consecutive day of a populated Jan 26 list without MSFT, plus the Jan 27 row, keeps Jan 27 as the working date. Exact day still UNVERIFIED until Microsoft IR confirms. **What would settle it:** a Microsoft IR earnings notice or 8-K.

### NVDA — follow-through: 10-Q delay reported, Teter summary widens the probe, stock −7.81%

**10-Q filing delay — the day's material event.**
- [FACT — SEC EDGAR, checked this session ~13:35 PT Dec 4] Nvidia's most recent SEC filing is a Form 3 dated **Dec 2, 2026**; **no Form 10-Q and no NT 10-Q (late-filing notice) has been filed** since the Nov 17 earnings release (8-K). The 10-Q covers the quarter ended Oct 25, 2026; as a large accelerated filer Nvidia had 40 calendar days — deadline **today, Dec 4, 5:30pm ET cutoff**.
- [FACT — Semafor, Rohan Goswami, X post Fri morning Dec 4, corroborated by Barron's, Morningstar/MarketWatch, Seeking Alpha, Motley Fool, ETF.net] Semafor, citing sources, reports Nvidia is **expected to miss today's 10-Q deadline**; advisers had still not finalized the filing late Thursday; "the reason for the delay could not be learned." Nvidia has not commented and made no official announcement. The delay is **reported, not confirmed** — the deadline had not passed at the time of the reports, and a filing could still land by 5:30pm ET.
- [FACT — context, multiple outlets] Nvidia normally files its 10-Q on earnings day; this quarter it held the filing back after the Nov 17 print. CFO Colette Kress said at a UBS conference Dec 1 that the filing was nearly complete and Nvidia still expected to meet the deadline — the Semafor report contradicts that. Kress earlier said the hold-up was diligence on whether new risk disclosures about the Huang investigation were needed; UBS analyst Timothy Arcuri said Nvidia told him the same. KC Rajkumar (Lynx Equity Strategies) warned Thursday the Senate hearing could complicate the filing.
- [FACT — SEC Rule 12b-25] If Nvidia misses the deadline it must file an NT 10-Q notice by the next business day (**Mon Dec 7**) giving its reasons; a 10-Q filed by the fifth calendar day (**Dec 9**) is deemed filed on time.
- [UNVERIFIED] Whether the SEC is conducting an accounting inquiry into Nvidia — press-reported as unconfirmed (Motley Fool: "While it hasn't been confirmed, the SEC is looking through Nvidia's books"). Whether any prior-period restatement is involved — Semafor lists it among open questions; no evidence either way. Do not carry either as fact.
- No statement teardown this run: the 10-Q does not exist yet to read. When it files, read the filing itself (risk factors + disclosure-controls sections first), never a summary of it.

**Teter interview summary — House committee published Dec 2, 10:54pm ET (new since yesterday).** [FACT — House Foreign Affairs Committee, "Top Five Takeaways From NVIDIA General Counsel Tim Teter's Transcribed Interview, December 2, 2026," via Reuters Dec 3 / CASRAI / Virginia Business]
- **H200 conditions:** Teter testified that in early 2026 he received proposed national security conditions for H200 sales to China from Jeffrey Kessler (Commerce Under Secretary, BIS), **shared them with Chinese companies including Alibaba and ByteDance (and perhaps Tencent and Baidu), which provided edits**, then consolidated their position and joined a US government interagency call at Kessler's request to communicate it. Whether Commerce incorporated the Chinese firms' edits into the final conditions is **UNVERIFIED** — Commerce did not respond to requests for comment.
- **Front-company requests:** Teter confirmed Chinese companies asked Nvidia to use **Maginfra and New Matrix** — which the committee describes as reported Chinese front companies — as facilitators for H200 sales. Asked about reports those firms might be smuggling fronts, Teter questioned whether preventing diversion within China mattered.
- **Compliance-owner contradiction:** Teter told lawmakers he was **not the person in charge of the company's export-control compliance**, contradicting CEO Jensen Huang's account from a day earlier (CASRAI, citing the committee summary).
- **Alice Huang:** Rep. Meeks (Ranking Member) said Dec 3 that Teter testified Alice Huang sought a position on Nvidia's China government affairs team and Teter advised against hiring her.
- **Mellanox:** Select Committee chairman John Moolenaar said Teter revealed a Mellanox-linked agreement with China's government (details not yet public).
- **Blackwell threshold:** Teter indicated that in 2025 he might not have treated a failure to confirm the location of up to 50 Blackwell chips as a sign of smuggling.
- **Status of the full transcript:** The full transcribed text of Huang's Dec 1 House interview has **still not been published** as of this session — yesterday's UNVERIFIED flag stands. Huang's written statement from Dec 1 has circulated in full (GCSA); the Senate Dec 3 hearing transcript has also circulated (Singju Post) — both are secondary postings, not committee publications.

**Senate follow-through and the Lutnick hearing.**
- [FACT — Reuters Morning Bid, Dec 4] Commerce Secretary Lutnick is due before the Senate Banking Committee on **Dec 17**. [Reported, single basis] The committee has authorized a subpoena for Lutnick if he does not appear. Carry the Dec 17 hearing as FACT (Reuters); the subpoena authorization as reported, not independently confirmed.
- [FACT — carried, unchanged] S&P CreditWatch Negative (AA, since Nov 25; decision within 90 days, ~by Feb 23, 2027; likely cut at most one notch to AA-). No new S&P action reported Dec 4.

**Price action — NVDA −7.81% today; tape down across the board.** [FACT — Yahoo v8 chart, ~13:35 PT Dec 4] NVDA **$138.81 (−7.81% vs Dec 3 $150.57)**; MSFT **$450.00 (−3.66%)**; TSLA **$410.65 (−3.32%)**; AAPL **$345.87 (−0.28%)**; SPY **$728.08 (−1.50%)**; QQQ **$654.41 (−2.64%)**. NVDA is now **−42.96% from the Oct 6 high ($243.37)**. [INFERENCE — value lens] NVDA fell roughly 3× the QQQ move and 5× the SPY move on a day the whole tape fell (payrolls + Michigan prelim this morning — Desk 7's read); the excess move tracks the NVDA-specific 10-Q news, which broke pre-market (shares down >7% at the open per TradingKey/Barron's). The governance overhang is now a filing-risk event as well as a probe: a missed 10-Q deadline is a first in roughly two decades for Nvidia (Motley Fool) and puts disclosure controls — not just export compliance — in scope.

**What would change it:** a 10-Q filing by 5:30pm ET today (delay story dies) or an NT 10-Q by Mon Dec 7 with reasons; the 10-Q's risk-factor/disclosure-controls language when it lands; S&P resolution; Dec 10 records-preservation confirmation; Lutnick's Dec 17 hearing; any DOJ/SEC action (none reported); a Q4 guide update (none — next print Feb 24).

### Adjacent (outside watchlist, in window — verified at the Nasdaq feed this run)

| Date | Symbol | Timing | Consensus EPS (Nasdaq) | Note |
|---|---|---|---|---|
| Wed Dec 9 | AVGO | After close | $3.45 (11 ests; last yr $1.61) | Week's anchor print; basis conflict with MarketBeat/TipRanks ($3.83) unresolved since Nov 27 |
| Wed Dec 9 | ADBE | After close | $5.11 (12 ests; last yr $4.55) | Same evening as AVGO; same basis conflict ($6.33 elsewhere) |
| Thu Dec 17 | ACN | Pre-market | $3.90 (7 ests) | — |
| Thu Dec 17 | MU | After close | $37.95 shown (8 ests; last yr $4.61) — **implausible, likely feed error; do not carry** | Flag unchanged since Nov 27 |
| Thu Dec 17 | NKE | After close | $0.34 (12 ests) | — |

### Last watchlist print — most recent earnings-day move (carried, verified Dec 3)

Simple return, report-day close → next-session close. (A 4-quarter average is **UNVERIFIED** — prior report dates not re-verified at source this run; only the most recent print per name is verified.)

| Symbol | Reported | Result | Next-session move |
|---|---|---|---|
| AAPL | Mon Nov 2, 2026, after close [FACT — Apple Newsroom + Form 8-K, Nov 2] | Rev $114.5B (+12% YoY) vs ~$113.3B expected; EPS $2.10 (+14%) vs ~$1.99, incl. $0.05 tariff-refund benefit; record iPhone rev $57.58B (+17%); CEO transition Cook → Ternus Sep 1 | **−1.90%** ($338.32 → $331.90) |
| MSFT | Wed Oct 28, 2026, after close [FACT — Yahoo call date + qpos/walnutinvest] | EPS $4.89 vs $4.82 est; revenue $92.28B vs $92.51B est (slight miss) | **−0.16%** ($531.01 → $530.14) — flat |
| NVDA | Tue Nov 17, 2026, after close [FACT — carried, re-verified] | Rev $115.84B vs ~$109.28B; EPS $2.68 vs ~$2.49; $130B Q4 guide (±3%) | **−2.89%** ($155.46 → $150.96) |
| TSLA | Wed Oct 21, 2026, after close [FACT — Tesla 8-K, Oct 21] | Non-GAAP EPS $0.48 vs $0.45 est; rev $28.05B vs $28.06B; GAAP EPS $0.22 incl. ~$1.0B unrealized SpaceX gain + CA tax-reserve release (operating income only $398M — quality flag); deliveries 486,532 | **−3.08%** ($386.47 → $374.58) |

### Changes vs yesterday (Dec 3 package)
1. **NEW — NVDA 10-Q delay reported** (Semafor, Fri morning): expected to miss today's Dec 4 deadline; no 10-Q or NT 10-Q on EDGAR as of ~13:35 PT. NVDA −7.81% today, −43.0% from the Oct 6 high. First reported late 10-Q in ~two decades.
2. **NEW — Teter summary published** (House Foreign Affairs Committee, Dec 2, 10:54pm ET): draft H200 conditions shared with Alibaba/ByteDance for edits; Maginfra/New Matrix facilitator requests; Teter says he was not the export-compliance owner (contradicts Huang); Alice Huang job-seek detail; Mellanox agreement.
3. **NEW — Lutnick due before Senate Banking Committee Dec 17** (Reuters); subpoena authorization reported on a single basis.
4. **MSFT Jan 27 lead strengthened** — Jan 26 list populated (75 rows) again without MSFT; Jan 27 row unchanged ($4.86, 14 ests). TSLA Jan 27 $0.24 (11 ests) confirmed.
5. **Yahoo calendarEvents gap** — no earnings dates returned for any name today (vs Dec 3 pull); AAPL Jan 28 / NVDA Feb 24 now carried, not re-verified.
6. **No change:** no watchlist earnings in the window; AVGO/ADBE Dec 9 consensus unchanged ($3.45 / $5.11); MU $37.95 feed-error flag stands; S&P CreditWatch unchanged; House full transcript still unpublished.

### Verdict
- **Thesis:** Nothing on the earnings calendar for two weeks; the desk's live item is entirely NVDA governance, which escalated from testimony to a filing event today.
- **Evidence:** Nasdaq calendar zero watchlist rows on all 11 dates Dec 4–18; EDGAR shows no 10-Q as of 13:35 PT Dec 4 against a 5:30pm ET deadline; Semafor + five corroborating outlets report an expected miss; Teter summary published Dec 2 with five new disclosures.
- **What would change it:** a watchlist company confirming or advancing a report date into Dec 4–18; a 10-Q filing by 5:30pm ET today or NT 10-Q by Mon Dec 7; the 10-Q's risk-factor language; Microsoft IR settling Jan 26 vs Jan 27. The late-January cluster (MSFT / AAPL / TSLA) enters the 2-week window around Jan 12–13, 2027.

**Sources (pulled/checked this session, Fri Dec 4, 2026, ~13:30–13:40 PT):** Nasdaq earnings calendar API (`api.nasdaq.com/api/calendar/earnings?date=YYYY-MM-DD`, 11 dates Dec 4–18 + Jan 26/27/28 + Feb 24) — rCode 200, zero watchlist rows in-window; Yahoo Finance v10 quoteSummary calendarEvents (cookie+crumb) — no earningsDate returned for MSFT/AAPL/TSLA/NVDA this session; Yahoo Finance v8 chart — Dec 4 closes; SEC EDGAR submissions API (`data.sec.gov/submissions/CIK0001045810.json`) — latest filing Dec 2 Form 3; no 10-Q or NT 10-Q since Nov 17; Semafor (Rohan Goswami, X, Dec 4 morning) via Barron's, Morningstar/MarketWatch, Motley Fool, Seeking Alpha, ETF.net; House Foreign Affairs Committee, "Top Five Takeaways From NVIDIA General Counsel Tim Teter's Transcribed Interview, December 2, 2026" — via Reuters Dec 3, Virginia Business, CASRAI, TECHi; Rep. Gregory Meeks statement, House Foreign Affairs Committee Democrats, Dec 3; Reuters Morning Bid, Dec 4 (Lutnick Dec 17 hearing). Prior verified prints: Apple Newsroom + Form 8-K Nov 2; Tesla 8-K Oct 21; NVIDIA Q3 FY27 release Nov 17 (carried from Dec 3 package).

**Items NOT verified this run:** Whether Nvidia actually misses the 10-Q deadline (deadline 5:30pm ET Dec 4 had not passed at pull time); whether the SEC is conducting an accounting inquiry into Nvidia (press-reported, unconfirmed); whether Commerce incorporated Chinese firms' edits into final H200 conditions (UNVERIFIED); full text of Huang's Dec 1 House transcribed interview (still unpublished); Lutnick subpoena authorization (single basis); AAPL Jan 28 and NVDA Feb 24 dates (carried from Dec 3 Yahoo pull); MSFT Jan 26 vs Jan 27 exact day (UNVERIFIED until Microsoft IR confirms); ApexVol MSFT ±4.5% implied move (Dec 3 read, not re-pulled today); MU Dec 17 EPS $37.95 (feed error suspected; do not carry).

**Desk status: RAN CLEAN.** No desk failure. (Yahoo calendarEvents returned no earnings dates this session — data gap flagged above, Nasdaq lead source used instead.)

---

## 2. Dividend Opportunity desk

**Headline: Nothing new declared today. No increases, cuts, or specials anywhere on the watchlist.** The two open items from yesterday are both unchanged: (1) SPY's December ex-date conflict (filing Dec 17 vs vendor Dec 18) stands — no State Street declaration yet, amount still UNVERIFIED; the safe early-exercise deadline for Dec ITM SPY calls stays **Wed Dec 16**. (2) QQQ's December amount/pay date remain four-way conflicting — no Invesco primary source found; new weakness in the $0.7941 "declared" claim (see below). MSFT's $0.98 payment lands **Thu Dec 10** (6 days). The Dec 4 selloff lifted every watchlist yield a few bp on price alone — MSFT 0.84% → 0.87%, NVDA 0.66% → 0.72% — no dividend action behind any of it.

### Upcoming ex-dividend dates — next 4 weeks (window Dec 4–Jan 1, 2027)

| Ticker | Ex-date | Record | Payable | Amount | Change flag | Forward/TTM yield* |
|---|---|---|---|---|---|---|
| **SPY** | **Thu Dec 17, 2026 — CONFLICT, see below** (vendors still say Fri Dec 18) | Dec 18, 2026 | Jan 29, 2027 | **UNVERIFIED — not yet declared** (ref: Dec 2025 $1.993; Sep 2026 $1.889) | n/a — ETF distribution | ~1.04% TTM |
| **QQQ** | Mon Dec 21, 2026 | — | **UNVERIFIED — conflicting** (Dec 28 / Jan 7 / ~Jan 3 all cited) | **UNVERIFIED — conflicting** ($0.7941 claimed declared vs $0.75 vs not announced) | n/a — ETF distribution | ~0.47% TTM |
| **MSFT** | — (next: Feb 18, 2027, declared Dec 2) | Feb 18, 2027 | Mar 11, 2027 | $0.98/qtr | **UNCHANGED** — declared Dec 2, 2026 | 0.87% |

\* Yields computed from Yahoo Finance v8 chart Dec 4, 2026 closes pulled this session (~13:30 PT, post-close): SPY $728.08, QQQ $654.41, AAPL $345.87, MSFT $450.00, NVDA $138.81, TSLA $410.65. SPY TTM $7.58 / $728.08 = 1.04%; QQQ TTM $3.09 / $654.41 = 0.47%; MSFT $3.92 / $450.00 = 0.87%; AAPL $1.08 / $345.87 = 0.31%; NVDA $1.00 / $138.81 = 0.72%.

### Nothing in the next 4 weeks

| Ticker | Last ex-date | Last amount | Next expected | Status |
|---|---|---|---|---|
| NVDA | **Dec 2, 2026** | $0.25 (payable Dec 23) | ~Mar 2027 (not declared) | Ex-div done; between quarters |
| AAPL | Nov 12, 2026 | $0.27 (paid Nov 16) | ~Feb 11, 2027 (est.; DivTrkr says Feb 12 — date UNVERIFIED) | Between quarters |
| TSLA | — | — | — | Pays no dividend (FACT — Yahoo v8 chart, 1-yr range, zero dividend events) |

December ex-dates for the single names are confirmed past, not upcoming: AAPL Nov 12, MSFT Nov 19 — both verified actuals from Yahoo v8 chart dividend events this session.

### SPY — ex-date conflict UNCHANGED, no declaration yet
- **FACT:** No new State Street declaration appeared today. SSGA's SPY fund page (ssga.com, as of Dec 4, 2026) lists distribution frequency quarterly and a 30-day SEC yield of 1.00% / fund distribution yield 1.03%, but no December amount. Vendors still carry Dec 18 as the ex-date (AlgovestIQ: "not yet announced… estimated Dec 18"; DividendMax: declaration Dec 17, ex Dec 18, pay Jan 29 — forecast).
- **FACT (unchanged from Dec 2):** TipRanks' Dec 2 filing summary ("AI-generated from the company's official filing"): record Dec 18, 2026, **ex-date Dec 17**, pay Jan 29, 2027, rates TBD. The September precedent (SGX filing: record Sep 18 / ex Sep 17) still supports the filing reading.
- **INFERENCE / fail-closed call (unchanged):** Filing-convention ex-date Dec 17, so a holder must own SPY at the close of **Wed Dec 16** to capture the distribution, and Dec ITM call holders should treat **Wed Dec 16 as the last safe exercise day**. No new evidence today moves this either way.
- **UNVERIFIED:** The Dec amount (declare ~Dec 17–18); which convention a given broker/options clearinghouse applies to Dec 17 exercises. **What would change it:** State Street's declaration (expected ~Dec 17) or an OCC/broker notice confirming the Dec 17 ex-date.
- **WATCH ITEM (unchanged):** State Street's schedule also lists a *potential* excise distribution with ex-date Thu Dec 31, 2026, payable Jan 29, 2027 — **SPECULATION** whether it occurs; no new evidence today; verify against State Street before Dec 31.

### QQQ — four-way conflict persists; the $0.7941 claim looks weaker, not stronger
- **FACT:** Ex-date Mon Dec 21, 2026 is agreed across sources (pattern: Monday after the third Friday; last ex Sep 21, 2026, $0.7514, paid Oct 8).
- **FACT (new weakness):** Dripcalc and Dividend-Wealth still claim $0.7941 "declared," payable Dec 28, 2026 — but Dripcalc's own history table shows **Dec 22, 2025 paid $0.7941**. The claimed Dec 2026 amount is identical to last December's to the fourth decimal. A genuine declaration landing exactly on last year's figure is possible; a carry-forward estimate mislabeled "declared" is the more economical reading. Either way, no Invesco primary source was found this session (Invesco's QQQ product page, invesco.com, searched today — no December distribution notice in the returned content).
- **FACT (other camps, unchanged):** DivTrkr still lists $0.75, payable Jan 7, 2027, as "Confirmed"; Dividend101 still says the amount "hasn't been announced yet," pay ~Jan 3, 2027 (est.); DividendMax still lists Dec 2026 as **Forecast** with declaration Dec 18, ex Dec 21, pay Dec 28; AlgovestIQ still says "not announced," est. $0.7514. StockInvest says $0.790.
- **INFERENCE:** The four-way conflict is unchanged in substance, but the balance tilts against the $0.7941 camp: two of its three legs (Dripcalc, Dividend-Wealth) appear to share one feed, and the figure equals last year's payout exactly. Do not carry any single figure. **What would change it:** An Invesco distribution notice declaring the amount and pay date, expected ~Dec 18–21 (DividendMax's forecast declaration date is Dec 18).

### MSFT — Dec 10 payment confirmed again; next dividend flat at $0.98
- **FACT:** The $0.98 dividend (ex Nov 19, record Nov 19) is payable **Thu Dec 10, 2026** — re-confirmed this session (Finbold, Dec 4: "set to pay its final dividend of the calendar year 2026 on Thursday, December 10"; MarketBeat and DividendMax agree; Yahoo v8 chart shows the Nov 19 $0.98 event).
- **FACT:** The Dec 2, 2026 declaration stands: $0.98, UNCHANGED, ex Feb 18, 2027, pay Mar 11, 2027 (Microsoft Newsroom Dec 2 / PRNewswire, re-surfaced in today's search; MarketBeat latest-dividends table agrees). No increase announced.
- **Consecutive-increase count (per ~/workspace/hedge-desk-research/dividend-count-standard.md): 24 years**, unchanged — the Dec 2 declaration is a flat re-declaration, not a raise. The next raise, if any, is typically announced September 2027, which would make the count 25. (Note: MarketBeat's "23 Years" track-record field still disagrees with the desk standard's announcement-year definition; do not drift — the standard anchors 24 incl. the Sep 2026 raise.)
- **What would change it:** A September 2027 raise announcement (count → 25); a February 2027 declaration deviating from $0.98.

### NVDA — ex-div done Dec 2, flat; AAPL quiet; no specials
- **FACT:** NVDA went ex-dividend Wed Dec 2, 2026, $0.25, payable Dec 23, 2026 — third straight quarter at $0.25. Verified again this session: Yahoo v8 chart dividend events (Dec 2, 2026 $0.25; prior $0.25 Jun 4 and Sep 10, 2026) and MarketBeat's latest-dividends table (announced 11/17/2026, ex 12/2/2026, pay 12/23/2026). No new declaration since the Nov 17, 2026 Q3 FY27 release.
- **FACT:** Last NVDA increase was the May 20, 2026 raise ($0.01 → $0.25, +2,400%).
- **Consecutive-increase count (per standard): 1 year** — 2025 had no announced increase, so the streak reset at the May 2026 raise. Third-party "3 consecutive years" framings count payment-year totals, not announcement years; do not carry them. MarketBeat's compare table today shows NVDA "1 Years" — consistent with the standard.
- **FACT (AAPL):** Last ex Nov 12, 2026, $0.27 (paid Nov 16); prior raise Apr 30, 2026 ($0.26 → $0.27, +3.85%). Next ex-date ~Feb 11, 2027 is an **estimate** (DivTrkr says Feb 12) — **UNVERIFIED** as a date. Consecutive-increase count (per standard): **14 years** (announced increases 2013–2026). MarketBeat's compare table today shows AAPL "14 Years" — consistent.
- **FACT:** No special dividend was announced for any watchlist name. A targeted search ("Apple Microsoft Nvidia special dividend December 2026 announced") returned only the MSFT Dec 2 regular declaration and routine dividend tables — no special-dividend item. Q4 special-dividend chatter: none sourced; do not carry any.
- **INFERENCE (value lens, unchanged):** None of these dividends moves margin-of-safety math — NVDA 0.72%, AAPL 0.31%, MSFT 0.87% are token yields; the signal value is streak durability (MSFT 24 yrs, AAPL 14 yrs) and NVDA's capital-return mix (buybacks remain the story). The Dec 4 price drop moved yields up mechanically; it changes nothing about payout policy.

### Nasdaq calendar check
- **FACT:** Nasdaq dividends calendar API returned live rows (rCode 200) for Dec 4 (41 rows), Dec 10 (16), Dec 11 (18), Dec 17 (16), Dec 18 (8), Dec 21 (20), Dec 23 (8), Dec 31 (19) — **zero watchlist symbols on any of them**. The SPY/QQQ December dates rest on issuer schedules, not the Nasdaq calendar (same gap as Dec 2–3). (Note: an earlier pull this session misread the response shape — `data.calendar.rows`, not `data.calendar` — and was re-run corrected; the zero-watchlist result above is from the corrected run.)

### Verdict
**No dividend action this week — a no-change day.** Carry forward: (1) **SPY Dec ITM call exercise deadline stays Wed Dec 16** (filing-convention ex-date Dec 17 — verify against State Street's declaration ~Dec 17); (2) **MSFT pays $0.98 on Thu Dec 10**; its next dividend is declared and flat — $0.98, ex Feb 18, 2027, pay Mar 11, 2027; (3) **QQQ December amount/pay date still UNVERIFIED** — four conflicting figures, and the $0.7941 "declared" claim is now weaker (identical to Dec 2025's $0.7941). **What would change it:** (1) State Street's SPY declaration ~Dec 17–18 confirming ex-date and amount; (2) an Invesco QQQ notice declaring the amount with a pay date (expected ~Dec 18–21); (3) any AAPL/MSFT February declaration deviating from $0.27 / $0.98; (4) confirmation or denial of the SPY Dec 31 excise distribution.

### Changes vs yesterday (Dec 3 package)
- SPY: no change (conflict, amount, dates, excise watch all as carried).
- QQQ: no change in the conflict's shape; new evidence *against* the $0.7941 camp (amount = Dec 2025's $0.7941 exactly).
- MSFT: no change (Dec 10 payment re-confirmed; Feb 2027 declaration re-confirmed flat).
- NVDA/AAPL/TSLA: no change.
- Yields: all up a few bp on the Dec 4 selloff (price effect only) — SPY 1.03% → 1.04%, QQQ 0.46% → 0.47%, MSFT 0.84% → 0.87%, AAPL 0.31% → 0.31%, NVDA 0.66% → 0.72%.

**Sources (pulled/checked this session, Fri Dec 4, 2026, ~13:30 PT):** Yahoo Finance v8 chart (`query1.finance.yahoo.com/v8/finance/chart/{SPY,QQQ,AAPL,MSFT,NVDA,TSLA}?range=1y&events=div`, UA-only) — full 2026 dividend histories and Dec 4 closes; Nasdaq dividends calendar API (`api.nasdaq.com/api/calendar/dividends?date=YYYY-MM-DD`, 8 dates) — rCode 200, zero watchlist rows; Microsoft Newsroom, "Microsoft announces quarterly dividend," Dec 2, 2026; PRNewswire mirror; Finbold, Dec 4, 2026 (MSFT Dec 10 payment); TipRanks, "SPDR S&P 500 ETF Trust Announces Interim Distribution Schedule," Dec 2, 2026; SSGA SPY fund page (as of Dec 4, 2026; no Dec amount); Invesco QQQ product page (searched Dec 4; no December distribution notice); QQQ conflict sources: Dripcalc, DivTrkr, Dividend101, DividendMax, AlgovestIQ; MarketBeat compare tables (Dec 4); dividend-count standard: ~/workspace/hedge-desk-research/dividend-count-standard.md (MSFT 24; AAPL 14; NVDA 1); yesterday's package: ~/workspace/hedge-desk-research/2026-12-03.md (Dividend section).

**Items NOT verified this run:** SPY Dec amount; SPY Dec 31 excise distribution (SPECULATION, no new evidence); QQQ Dec amount and pay date (four-way conflict, no Invesco primary source found); AAPL Feb 11 vs Feb 12, 2027 ex-date (estimator disagreement).

**Desk status: RAN CLEAN.** No desk failure.

---

## 3. Overnight Premium desk (IV)

**Question:** Is front-week implied vol rich or cheap vs trailing realized, on windows clean enough to trust — and is any premium priced into a binary event?

### IV-inputs freshness guard (FACT)

`~/workspace/hedge-desk-research/nightly/2026-12-04-iv-inputs.json`, `as_of` **2026-12-04T07:55:16-07:00** (premarket pull) — ~5.5h old at the 13:30 PT run start, **inside the 26h guard**. All six symbols have ATM IVs, but **iv_dte=0 on all six** (expiry TODAY Dec 4 — 0-DTE contracts dying 16:00 ET). These levels are labeled **PREMARKET / 0-DTE** throughout and are **never** presented as today's tradeable IVs without that label. The file's only failure entry is the `_failover` note (legacy Yahoo-only pull used — fine, no data impact). Supplemented below with a labeled live Yahoo pull for tradeable expiries.

### Discrepancy reconciliation — the "clean on Dec 4" expectation is WRONG (FACT, recomputed)

The earlier expectation was that SPY/QQQ/TSLA would read clean on the Dec 4 run because Nov 5 drops out of the window. The file says otherwise — and the file is right:

- The file's window is **closes Nov 5–Dec 3** = **returns Nov 6–Dec 3**. The Nov 5 *return* (Nov 4→Nov 5) has indeed dropped out — the window label's first *close* is Nov 5, not the Nov 5 return. The task brief's phrasing ("Nov 5 is STILL in the window") conflates the two; the return dating is what matters, and Nov 5's return is gone.
- What replaced it: **Nov 23 is now the driver for all four contingent names.** As the variance sum shrank when Nov 5's return left, Nov 23's share *rose*: SPY 38.2%, QQQ 34.9%, NVDA 63.7%, TSLA 39.1% — exactly the figures the Dec 3 package's Fri Dec 4 ~07:10 correction predicted. That correction stands; the "TSLA goes clean on the Dec 4 pull" line it withdrew stays withdrawn.
- **Recomputed this session from Yahoo v8 closes** (20 closes Nov 5–Dec 3, 19 log returns): realized and max-share match the file to 4dp on all six symbols (SPY 27.84%/38.22%, QQQ 42.71%/34.91%, AAPL 19.21%/21.84%, MSFT 24.74%/14.66%, NVDA 127.39%/63.62%, TSLA 62.36%/39.08%). Driver days: Nov 23 for SPY (+4.60% log), QQQ (+6.76%), NVDA (+27.37%), TSLA (+10.85%); AAPL Nov 9 (+2.40%), MSFT Nov 20 (−2.80%).
- **Consequence: nothing is clean until Nov 23 ages out (~Dec 23 pull).** AAPL/MSFT stay clean. The Dec 3 package's clean-read calendar is amended accordingly — do not regress to the "TSLA clean Dec 4" line.

### Live supplement (LIVE, labeled) — term structure, pulled this session ~13:27–13:35 PT Dec 4

Yahoo v7 options (cookie+crumb, `User-Agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)`) + v8 chart. Post-close pulls (16:27+ ET); Dec 4 closes are final. Raw pull: `/tmp/desk3_term_structure_2026-12-04.json`; retry of 4 thin-expiry cells: `/tmp/desk3_retry_2026-12-04.json`.

**Dec 4 closes (FACT — Yahoo v8 chart):** SPY **$728.08 (−1.50%** vs Dec 3 $739.18), QQQ **$654.41 (−2.64%** vs $672.16), AAPL **$345.87 (−0.28%** vs $346.85), MSFT **$450.00 (−3.66%** vs $467.11), NVDA **$138.81 (−7.81%** vs $150.57), TSLA **$410.65 (−3.32%** vs $424.76). All % recomputed from the two closes named (simple returns).

### IV table — live ATM IV by expiry (FACT, Yahoo v7 options)

| Symbol | Close | Dec 7 (DTE 3) | Dec 9 (DTE 5) | Dec 11 (DTE 7) | Dec 18 (DTE 14) |
|---|---|---|---|---|---|
| SPY | 728.08 | 12.05% | 16.46% | **18.44%** | 18.34% |
| QQQ | 654.41 | 19.83% | 26.54% | **28.89%** | 28.35% |
| AAPL | 345.87 | 16.78% | 23.12% | **23.96%** | 24.31% |
| MSFT | 450.00 | 24.99%* | 34.11% put-side† | **37.44%** | 36.90% |
| NVDA | 138.81 | 57.28% | 71.80% | **72.10%** | 68.70% |
| TSLA | 410.65 | 29.72% | 42.27% | **46.73%** | 48.61% |

\* MSFT Dec 7: split strikes (call 455 / put 450) — ATM IV is the mean of the two nearest legs, use with care.
† MSFT Dec 9: call leg anomalous (nearest call strike 435, 15 points ITM, IV 41.58%) — the 37.84% mean is **not used**; put-side IV at the 450 strike is 34.11%. Dec 11/Dec 18 MSFT prints are clean (same-strike 450, call/put IVs agree within ~1.5pp).
**Dec 11 (bold) is the tradeable front-week read** — the first expiry clear of today's dead 0-DTE and the first expiry after CPI (Dec 10).

### Term-structure shape — what moved vs Dec 3 (FACT)

- **The Dec 4 hump is gone — the event passed.** Dec 7 (non-event) IVs are flat-to-down vs Dec 3's prints: SPY 10.74%→12.05% (+1.31pp, the exception — post-selloff lift), QQQ 18.25%→19.83%, AAPL 17.51%→16.78%, MSFT 25.58%→24.99%, NVDA 51.21%→57.28%, TSLA 37.30%→29.72% (−7.58pp). The Dec 4 event premium bled out of the front of the curve on schedule.
- **Dec 9 / Dec 11 / Dec 18 IVs rose sharply vs Dec 3** — vol expansion after the selloff, concentrated in the event window: SPY Dec 9 13.10%→16.46%, Dec 18 15.21%→18.34%; QQQ Dec 9 21.49%→26.54%, Dec 18 23.90%→28.35%; NVDA Dec 9 57.01%→71.80%, Dec 18 58.26%→68.70%; TSLA Dec 18 45.95%→48.61%. AAPL/MSFT rose more modestly (AAPL Dec 9 21.08%→23.12%; MSFT Dec 18 33.57%→36.90%).
- **Dec 11 > Dec 9 on all six names.** (FACT; INFERENCE: CPI premium — the November CPI release is **Thu Dec 10, 8:30 AM ET** (BLS schedule, verified this session: bls.gov/schedule/2026/12_sched_list.htm), inside the Dec 11 window but not Dec 9. Dec 9 carries FOMC only; Dec 11 carries FOMC + CPI.)
- **Dec 9 uptick persists on all six** (Dec 9 IV > Dec 7 IV everywhere) — FOMC premium still priced in. Dec 11 vs Dec 18 is mixed (SPY/QQQ/NVDA lower at Dec 18, AAPL/MSFT/TSLA higher) — no clean back-end signal.
- **Sanity checks pass:** all IVs positive and finite; call/put IVs agree within ~2pp on every clean same-strike expiry; front > back only where an event (Dec 9 FOMC, Dec 10 CPI) sits in front. **(FACT)**

### The Dec 4 event, realized — front IV was cheap into it (FACT + INFERENCE)

Today's scheduled 8:30 ET prints were payrolls + the Michigan prelim (carried from the Dec 3 package). The day realized as a broad selloff. Test the premarket 0-DTE ATM IV (file) against the day's move — 1-day implied move = IV / √252:

| Symbol | 0-DTE IV (premarket) | Implied 1-day move | Realized day move | Multiple |
|---|---|---|---|---|
| SPY | 14.44% | 0.91% | −1.50% | 1.65× |
| QQQ | 23.22% | 1.46% | −2.64% | 1.81× |
| AAPL | 18.15% | 1.14% | −0.28% | 0.25× |
| MSFT | 32.89% | 2.07% | −3.66% | 1.77× |
| NVDA | 64.28% | 4.05% | −7.81% | 1.93× |
| TSLA | 45.97% | 2.90% | −3.32% | 1.15× |

On **5 of 6 names the day's move exceeded the premarket 0-DTE implied daily move** (AAPL the exception — quiet). **(INFERENCE)** The Dec 4 hump was, in hindsight, cheap into the event: the market underpriced the size of the payrolls/Michigan-day move. This answers the Dec 3 package's open item (4) — the hump realized as a large move, so front IV was cheap, not fairly priced. Caveat: this is a single-day, in-hindsight read on premarket marks; it is not a standing "IV is cheap" verdict. **(FACT — the moves; INFERENCE — the cheap-into-event read)**

### Stale-jump screen + IV-vs-realized verdicts

Realized 20d from the Dec 4 file, window **closes Nov 5–Dec 3** (returns Nov 6–Dec 3) — **pre-today**: today's Dec 4 closes are NOT in this window. Live IV is the Dec 11 (tradeable) print; Dec 7 shown for the non-event comparison.

| Symbol | Realized 20d | Max-day share | Driver day | Window | Dec 7 IV vs realized | Dec 11 IV vs realized | Verdict |
|---|---|---|---|---|---|---|---|
| SPY | 27.84% | 38.2% | Nov 23 (+4.60% log) | **CONTINGENT** | 12.05% ≪ 27.84% | 18.44% ≪ 27.84% | **WINDOW-CONTINGENT — no verdict** |
| QQQ | 42.71% | 34.9% | Nov 23 (+6.76% log) | **CONTINGENT** | 19.83% ≪ 42.71% | 28.89% ≪ 42.71% | **WINDOW-CONTINGENT — no verdict** |
| AAPL | 19.20% | 21.8% | Nov 9 (+2.40% log) | **CLEAN** | 16.78% vs 19.20% | 23.96% (event premium) | Roughly fair, slightly under |
| MSFT | 24.61% | 14.9% | Nov 20 (−2.80% log) | **CLEAN** | 24.99% vs 24.61% | 37.44% (event premium) | Roughly fair |
| NVDA | 127.35% | 63.7% | Nov 23 (+27.37% log) | **CONTINGENT** | 57.28% ≪ 127.35% | 72.10% ≪ 127.35% | **WINDOW-CONTINGENT — no verdict** |
| TSLA | 62.36% | 39.1% | Nov 23 (+10.85% log) | **CONTINGENT** | 29.72% ≪ 62.36% | 46.73% ≪ 62.36% | **WINDOW-CONTINGENT — no verdict** |

- **AAPL/MSFT stay CLEAN — the only readable names, and IV ≈ realized (fair, no edge).** AAPL Dec 7 16.78% vs 19.20% realized (slightly under); MSFT Dec 7 24.99% vs 24.61% (within 0.4pp — effectively at realized). Their Dec 11 prints sit above realized, but that is FOMC+CPI event premium, not a "rich vol" signal — the Dec 7 non-event prints are the fair-value comparison. **(FACT + INFERENCE)**
- **SPY/QQQ/TSLA did NOT go clean** — Nov 23 replaced Nov 5 as the contaminant. SPY/QQQ keep Nov 23/Nov 20 until ~Dec 22; only a partial read is possible before then, full clean ~Dec 23. NVDA stays contingent until ~Dec 22 (Nov 23 at 63.7%). **(FACT)**
- **Forward note:** today's Dec 4 closes enter the window on the Dec 7 pull. Today's moves (NVDA −7.81%, MSFT −3.66%) are large but smaller in variance terms than Nov 23's (NVDA +27.37% log, MSFT's Nov 23 move); Nov 23 is expected to remain the driver on Dec 7 — **(INFERENCE, to be verified against the Dec 7 file, not assumed)**. The Dec 3 file's "first clean read Dec 4" item is closed as answered-above (not clean); the next clean-read milestone is the ~Dec 23 pull.

### Earnings inside the window

**None.** `next_earnings` null for all six in the Dec 4 file; the Dec 3 package's Nasdaq 45-day calendar scan (Dec 4–Jan 17) returned zero watchlist rows. Next reports sit in late Jan (AAPL Jan 28 est., MSFT Jan 26–27, TSLA Jan 27 est.) / Feb (NVDA Feb 24 est.) — outside every expiry pulled. SPY/QQQ are ETFs and report no earnings. **Premium-into-binary-event avoid: NOT triggered.** **(FACT)**

### Elevated-IV flags

**None flaggable — IV rank is UNVERIFIED** (no free IV-history source; unchanged). NVDA 72.10% and TSLA 46.73% Dec 11 IVs are high in absolute terms but sit far *below* their (contaminated) trailing realized vols — that is not an elevated-rank signal. Note the regime fact underneath: today's selloff *raised* the back of the curve (Dec 9/11/18 up 2–15pp vs Dec 3) while the front collapsed post-event — vol is repricing higher into FOMC/CPI week, not compressing. **(UNVERIFIED for rank; FACT for the level moves)**

### Parity checks (deterministic math outranks the screen)

Mid prices, r ≈ 3.7% (approx EFFR) for PV(K); gaps quoted as (C−P) − (S−PV(K)).

- **Pass within spread/noise:** AAPL Dec 9 (gap −$0.12), Dec 11 (−$0.01), Dec 18 (+$0.02); MSFT Dec 11 (−$0.07), Dec 18 (+$0.09); NVDA Dec 9 (−$0.18), Dec 11 (−$0.18), Dec 18 (−$0.03); TSLA all four expiries (Dec 7 −$0.02, Dec 9 −$0.06, Dec 11 +$0.03, Dec 18 +$0.17). **(FACT)** — note: the TSLA Dec 9 −$0.06 pass resolves the Dec 3 package's ~$2.20 flag (see Corrections, above).
- **Flagged, not a violation:** SPY/QQQ show a systematic negative gap on every clean expiry (SPY Dec 7 −$0.96, Dec 9 −$0.91, Dec 11 −$0.77; QQQ Dec 7 −$1.19, Dec 11 −$1.11, Dec 18 −$1.11) — 0.13–0.18% of spot, consistent with wide post-selloff bid/ask on the index legs and the ~3.7% rate approximation, not a tradeable dislocation. The Dec 18 SPY gap (−$2.24) is additionally dividend-confounded (December distribution undeclared — Desk 2), so no verdict there. **(FACT + INFERENCE)**
- **No verdict:** MSFT Dec 7 / Dec 9 and QQQ Dec 9 / NVDA Dec 7 parity (split strikes — different-strike legs cannot close C−P against S−PV(K)); SPY/QQQ Dec 18 parity (dividend-confounded). **(UNVERIFIED as parity checks)**
- No parity violation is claimed anywhere; no box/parity arbitrage is asserted. **(FACT)**

### Verdict

- **Thesis:** The Dec 4 event realized as a selloff that outran the premarket 0-DTE implied move on 5 of 6 names — front IV was cheap into the event, in hindsight — and the back of the curve repriced higher into FOMC/CPI week. But only AAPL/MSFT are readable on IV-vs-realized, and there IV ≈ realized (fair, no edge). Every other "cheap vol" read is window-contingent on Nov 23.
- **Evidence:** day moves vs 0-DTE implied (SPY 1.65×, QQQ 1.81×, MSFT 1.77×, NVDA 1.93×, TSLA 1.15×, AAPL 0.25×); clean-window AAPL Dec 7 16.78% vs 19.20% and MSFT Dec 7 24.99% vs 24.61%; SPY/QQQ/NVDA/TSLA contingent on Nov 23 (38.2%/34.9%/63.7%/39.1%); Dec 11 > Dec 9 on all six (CPI Dec 10 inside the Dec 11 window); Dec 9/11/18 IVs up vs Dec 3 while Dec 7 collapsed post-event.
- **What would change it:** (1) ~Dec 23 pull — Nov 23 ages out, first clean reads on SPY/QQQ/NVDA/TSLA; (2) Dec 9 FOMC + Dec 10 CPI prints — if realized moves again exceed the Dec 9/Dec 11 implied moves, the "cheap into events" read strengthens; quiet prints confirm the premium was fairly priced; (3) a verifiable free IV-history source — IV rank stays UNVERIFIED until then; (4) the Dec 7 pull — verify Nov 23 remains the driver once today's closes enter the window.

**Sources:** `~/workspace/hedge-desk-research/nightly/2026-12-04-iv-inputs.json` (`as_of` 2026-12-04T07:55:16-07:00, premarket); Yahoo Finance v7 options (cookie+crumb) + v8 chart, pulled this session ~13:27–13:35 PT Dec 4, 2026 — `https://query1.finance.yahoo.com/v7/finance/options/{SYM}?date={expiry_ts}`; `https://query1.finance.yahoo.com/v8/finance/chart/{SYM}`; BLS Schedule of Selected Releases, December 2026 — https://www.bls.gov/schedule/2026/12_sched_list.htm (CPI Thu Dec 10, 8:30 AM ET); `~/workspace/hedge-desk-research/2026-12-03.md` §3 (continuity, Dec 3 prints, clean-read calendar as corrected Fri Dec 4 ~07:10 PT). Raw pulls: `/tmp/desk3_term_structure_2026-12-04.json`, `/tmp/desk3_retry_2026-12-04.json`.

**Items that could not be verified:** IV rank (no free IV-history source — UNVERIFIED, as before); SPY/QQQ Dec 18 parity (December distribution amounts undeclared); MSFT Dec 9 ATM IV (call leg anomalous — put-side only, 34.11%); MSFT Dec 7 / QQQ Dec 9 / NVDA Dec 7 parity (split strikes); whether Nov 23 remains the driver on the Dec 7 pull (today's closes enter then — inference, to be verified).

**Desk status: RAN CLEAN.** No desk failure. (Process note: 4 of 24 term-structure cells needed a retry for thin-expiry strike-grid gaps — all 4 recovered with per-leg nearest strikes; MSFT Dec 9's call leg remains anomalous and is flagged, not averaged away.)

---

## 4. Open Quant/AI Model Lab

**Coverage (FACT, as of 2026-12-04):** arXiv q-fin Fri 4 Dec listing — 6 new + 7 cross + 14 replacements — read at source; all 13 new/cross abstracts read via the arXiv API (id_list batch returned 200 this run — no 429). SSRN/ml-quant leg run: 2 backlog items triaged (Fang TSMOM, Regime-EVT) + 8 items from the ml-quant Derivatives & Volatility "Latest" list (4 Dec + 27 Nov features). GitHub leg skipped per the run brief's ban (no repo discovery/verification; code links noted, not verified). **17 new candidates, all scored with the repo module** (`hedge_desk.research_intelligence.assess_source`, never hand-scored). Run max **62** — no TEST, no INTEGRATE.

### Most decision-relevant (top 3)

1. **#538 Muhle-Karbe et al — Benchmarking Deep Hedging (SSRN 7737700, 62).** NN hedging strategies and fitted no-trade-region benchmarks both beat practitioner delta hedging on historical S&P 500 options — but relative performance varies and **rarely survives out-of-sample tests**. The honest OOS null is the desk-usable part: any deep-hedging claim that reaches the Premium desk must clear a purged OOS bar first. (FACT per ml-quant secondary summary; SSRN abstract NOT read at source — fetch timed out, not retried.)
2. **#524 Liu et al — Do LLMs Chase Trends? (arXiv:2612.04972, 60).** Prospective, look-ahead-free test: 5 LLMs, 32,527 daily Nasdaq-100 forecasts Sep 2025–Nov 2026, scramble-test certified. Models extrapolate (1-day forecast loads positively on the latest return in 41/45 cells vs realized −0.083); stated 80% intervals cover only 57–67%; **no configuration beats a no-change forecast** in squared error, direction at chance, no long-short rule beats buy-and-hold. Direct corroboration of #504 (Zhang audit) and #472 — LLM return forecasts are trend-extrapolators, not signal. Code link stated in comment, NOT verified (GitHub leg banned).
3. **#531 Fang — Time-Series Momentum in the ETF Era (SSRN 7670198, 57).** Long-short TSMOM premium has decayed in the ETF era; case for long-only, volatility-targeted trend allocation. **Direct Build 3 evidence**: if the decay holds on desk data, the TSMOM trend gate's long-short construction needs re-examination before any green-light — long-only vol-targeted is the alternative construction to test. (FACT per ml-quant secondary summary; SSRN abstract NOT read at source — fetch timed out, not retried.)

### Also notable
- **#525 Lookahead Bias in LLMs: Measurement and Mitigation (arXiv:2612.05165, 57).** Survey of two strategies — anonymize the text (entity neutering) vs train chronologically consistent LMs — illustrated on news→return prediction. The desk's six-line reporting gate from #504 now has a measurement/mitigation menu to cite.
- **#532 Regime-Dependent EVT on S&P 500 option portfolios (SSRN 7720819, 54).** HMM + GJR-GARCH + Student-t copula improves VaR/ES forecasts for model-priced SPX option portfolios. Desk 3/5 tail-risk method candidate. (Secondary summary only; SSRN abstract NOT read at source — fetch timed out, not retried.)
- **#537 Bhatti — Long Memory and Crash Risk (SSRN 7742959, 54).** High intraday memory in S&P 500 prices predicts persistent declines: a 3% daily loss is 4.4× more likely the next day; helps hedge risk-premium portfolios. Desk 3/5 crash-risk input. (Secondary summary only.)
- **#533 Ataei et al — Two Faces of Financial Chaos (arXiv:2611.41833, 54).** FCIX (pairwise return disagreement, 1,000 largest US stocks, 1990–2025): between a third and a half of high-chaos episodes are led by dispersion, not by the VIX. A VIX-blind dispersion read for the Premium desk's regime screen.
- **#535 Colombi et al — Delta-Vega Hedging with Deep RL (arXiv:2611.32790, 54).** PPO agent (underlying + longer-dated option) halves P&L dispersion vs Delta hedge on historical SPX options; advantage concentrated in high-vol episodes. Desk 3 hedging benchmark.

### New candidates (all scored with the repo module, 2026-12-04)

| # | Candidate | Score | Disp. | Why it matters |
|---|---|---|---|---|
| 524 | Liu et al — Do LLMs Chase Trends? Look-ahead-free Nasdaq-100 forecasts (2612.04972) | 60 | WATCH | Prospective LLM null; corroborates #504/#472 |
| 525 | Lookahead Bias in LLMs: Measurement and Mitigation (2612.05165) | 57 | WATCH | Entity neutering + chronological LMs; gate menu |
| 526 | ReC-SDE / HReC-SDE vol forecasting (2612.05357) | 51 | WATCH | Lowest MSE across vol series (source-reported) |
| 527 | Forma-Comps: financial vs industry comparables (2612.05014) | 48 | WATCH | Valuation R² 33%→69%; value-lens input |
| 528 | TRACE-SR auditable credit scoring, GXS Bank (2612.05081) | 53 | WATCH | Symbolic regression, IAAI-27 oral; auditability transfer |
| 529 | The Consensus Trap: LLM crowding, flash-crash risk (2612.05866) | 51 | WATCH | +48.3% flash-crash tail risk; crowding mediates 47.2% |
| 530 | Propagation of (strong-)convexity by martingale diffusions (2612.05905) | 42 | ARCHIVE | Theory only, no desk transfer |
| 531 | Fang — TSMOM in the ETF Era (SSRN 7670198) | 57 | WATCH | **Build 3 evidence**: long-short decay; long-only alternative |
| 532 | Regime-Dependent EVT, SPX option portfolios (SSRN 7720819) | 54 | WATCH | HMM+GJR-GARCH+t-copula VaR/ES |
| 533 | Ataei et al — Two Faces of Financial Chaos, FCIX vs VIX (2611.41833) | 54 | WATCH | Dispersion-led chaos episodes 1/3–1/2 |
| 534 | HARP-Net hedging-aware pricing network (2611.40654) | 48 | WATCH | Trained on hedging PnL, DJX/XEO |
| 535 | Colombi et al — Delta-Vega hedging with deep RL (2611.32790) | 54 | WATCH | SPX historical; halves P&L dispersion |
| 536 | Cherrat et al — Distributional Deep Hedging (2611.26652) | 45 | WATCH | Band floor; one critic, many preferences |
| 537 | Bhatti — Long Memory and Crash Risk (SSRN 7742959) | 54 | WATCH | 3% loss 4.4× more likely next day |
| 538 | Muhle-Karbe et al — Benchmarking Deep Hedging (SSRN 7737700) | 62 | WATCH | **Run max**; honest OOS null on SPX options |
| 539 | Mathurawale/Sharma — Contemporaneous Power of Dealer Gamma (SSRN 7718000) | 45 | WATCH | Band floor; title-only evidence, abstract UNVERIFIED |
| 540 | Kometsi et al — Deep Calibration of Exotic-consistent Models (SSRN 7715338) | 39 | ARCHIVE | Barrier exotics, no desk lane |

All findings above are FACT per the abstract read at source (arXiv API, or ml-quant mirror of the arXiv CC0 abstract) unless marked otherwise; SSRN items #531/#532/#537/#538/#539/#540 rest on ml-quant secondary summaries — the SSRN abstract pages timed out on fetch and were **not** retried per instruction, so their findings are UNVERIFIED beyond the secondary summary. Any desk use is INFERENCE until replicated. No code link in any candidate was verified (GitHub leg skipped).

### Scope item: purgedcv 1.0.x — still stabilizing, pin unchanged

**FACT (PyPI, checked 2026-12-04):** purgedcv latest is **1.0.5, released today 2026-12-04 10:35 UTC**. The 1.0 line's cadence since 1.0.0 (2026-11-16): 1.0.1 Nov 28, 1.0.2 Nov 29, 1.0.3 Dec 1, 1.0.4 Dec 2, 1.0.5 Dec 4 — five patch releases in 18 days. No changelog section exists in the PyPI long description, and the docs landing page (eslazarev.github.io/purged-cross-validation) carries no changelog link, so **what changed in 1.0.1–1.0.5 is UNVERIFIED**. [INFERENCE] A five-patches-in-18-days cadence is consistent with a 1.0 line still stabilizing, not a settled release — it supports the standing decision: **Build 1 keeps the 0.1.11 pin; 1.0.x remains a re-verification step, not a free upgrade.** No build-order change implied. What would change it: a published changelog showing the 1.0.x patches are bug-fix-only with no API/behavior change, plus a re-run of the harness property tests against 1.0.5.

### Movement / corrections
- **#361 (news embeddings) v1→v2** (updated 2026-12-02): abstract text read at source — unchanged from v1 (same findings, same pretraining-memory calibration). Stays WATCH, score unchanged.
- **#145 (infinite-dimensional pricing) v1→v3** (updated 2026-12-03): still pure theory; ARCHIVE stands.
- **#493 (NAS-LSTM) v1→v2** (updated 2026-12-03): still NAS on LOB data, no purged validation; ARCHIVE stands.
- **2612.02245 (VASP quantum) v2** (updated 2026-12-02): still out of scope (crypto/quantum), no ledger row.
- **Re-checks via arXiv API id_list:** #4 (still v1), #9 (still v2), #13 (still v1), #14 (still v3), #15 (still v1), #20 (still v2), #21 (still v3), #25 (still v4, 2026-11-10), #30 (still v3, 2026-09-26), #31 (still v3, 2026-10-22), #257 (still v2, 2026-11-12), #418 (still v1) — no version movement, all stay WATCH/ARCHIVE as recorded.
- **Replacements not in the ledger** (no movement to record): 2403.03612, 2507.20039, 2509.25975, 2512.10672, 2606.11237, 2607.01705, 2607.24372, 2611.01540, 2604.17490, 2608.02828.
- **Triage exclusions (no rows):** Dec-4 items — 2612.04380 rivals/timing (econ theory), 2612.04867 Mongolia regional integration, 2612.04902 reinsurance premium differentiation, 2612.05688 mental-health stigma RCT, 2612.05850 trade/CO₂ debiased ML, 2612.06239 regional opportunity spaces (all out of scope).
- **Still untriaged for a later run (recorded, not scored):** ml-quant 4-Dec items — Estimation History and Retransformation in ML Range-Variance Forecasting; An Explicit Distributional Representation for the SABR Model; Mutual Fund Outflows, Dealer Intermediation, and Bond Risk Premia; Multivariate Stochastic Volatility with General Leverage; Leaning without Sowing the Wind (monetary policy in speculative booms); Crowded Carry (currency/crypto — likely out of scope); NIFTY Variance Risk Premium (India — likely out of scope). Plus the remaining Dec-3 backlog: When Rates Cannot Speak (Fed dot plot); Sub-fill Fragmentation in Real-Time Futures Feeds; How Much of a Backtested Strategy's Profit Is Signal?; Interest Rates and Bank Stability; Duration-Driven Returns; Information Diffusion around US Macro Releases; Stock Market Concentration; Treasury Debt, Equity Value, and Expected Returns; Liquidity Engine; Agentic Finance; Code-Paper Consistency; The Hidden Sharpe Ratio; Margin Requirements in Futures Markets; Market Making by an Informed HFT.

### Ledger confirmation
Appended **#524–#540** (17 rows) to `quant-lab-ledger.md`, verified on disk (see run note). Dispositions after this run: TEST 8 / WATCH 309 / INTEGRATE 12 / ARCHIVE 210 (539 rows). #361 updated (v2, abstract unchanged); #145/#493 updated (version bumps, dispositions unchanged). No TEST/INTEGRATE movement; run max 62.

**Desk status: RAN CLEAN.** No desk failure. (SSRN abstract fetches for 7670198/7720819 timed out — not retried per instruction; those two items scored from ml-quant secondary summaries and marked UNVERIFIED beyond summary. arXiv API batch returned 200 this run.)

---

## 5. Weather / War / Logistics Futures Events

**Bottom line:** Oil fell a second straight day — the Hormuz spike is now fully given back and both benchmarks are testing the Dec 1 intraday lows. Traders looked straight past a fresh IRGC mine claim (3 more tankers, still zero vessels named, still unverified). The one structural change: Kpler says Iran's floating crude cushion outside the Gulf is now nearly zero — the blockade is biting for real, but the market doesn't care yet because US output is at records and global flows are recovering. USDA export-sales actuals (UNVERIFIED yesterday) are now verified: wheat beat the top of the range, corn and soybeans inside it, China took 1.02 MMT of the soybeans. NVDA fell 7.81% Friday to $138.81 — the day's driver was a Semafor report that Nvidia will miss its 10-Q deadline, on top of the Warren criminal-referral threat and weak payrolls; the BIS halt itself has no new company confirmation. Section 301: no new action; Brazil hearing-appearance requests due Mon Dec 7.

### Catalyst triage

| Catalyst | Status | Evidence label |
|---|---|---|
| Hormuz — IRGC claims 3 more tankers hit mines overnight Thu Dec 3 (2 north of Khasab, 1 off Musandam); total claimed 6 in 4 days | Claim only; no vessel named, no flag, no owner, no crew info; Reuters/AP unable to verify; US official told ABC the Tue claims were false; UKMTO issued no matching alerts; JMIC: no official/national authority has confirmed any mine strike | FACT that the claim was made (IRGC via Iranian state TV / Reuters, Dec 4); occurrence UNVERIFIED |
| Hormuz — tanker struck off Fujairah Dec 4, vessel on fire (marketflux aggregator); US "likely struck" Iranian-linked tanker STAR LINE in Arabian Sea (social/aggregator) | Single low-quality basis for both; Rigzone (Dec 4) reports Star Line drifting in the Gulf of Oman with "no clear signs of damage" per maritime security consultants — contradicts the strike claim | UNVERIFIED — do not carry as fact |
| Hormuz — Iran's floating crude cushion exhausted | Kpler: Iranian crude stored outside the Gulf (Malaysia/Singapore/South China Sea) nearly zero as of Dec 4; was <1M bbl by Oct 5; no Iranian crude cargo crossed Hormuz to China after the Jul 14 blockade was reinstated (Reuters, Sep 1); Iranian exports Aug 220–255k b/d | FACT (Kpler via Rigzone/Discovery Alert, Dec 4) |
| Hormuz — Iran targeting tugboats; flows | Tugs operating in wider Hormuz area −15% Feb–Nov (Windward via WSJ/Morningstar). Total Middle East flows 18.9M b/d w/e Dec 1 = 81% of prewar; Hormuz alone 53% of prewar (Kpler) — different basis from the Dec 3 package's Nov monthly ">80%" (monthly avg vs week-to-Dec-1; total-ME vs Hormuz-only), do not read as a new collapse | FACT (Kpler/Morningstar, Dec 4) |
| Hormuz — Iran SNSC Sec. Rezaei: strait stays closed until 7 Iranian conditions met | Reported claim, single basis (YouTube Indications Desk brief, Dec 4) | Reported, UNVERIFIED at primary |
| Houthis — missile at Saudi intercepted Dec 4; Houthi claims of strikes on Saudi camps/airport/energy sites | Intercept: diary source only (Keren Bobker, Dec 4). Claims: unconfirmed per Indications Desk (Saudi has not confirmed) | UNVERIFIED |
| Trump (NewsNation interview, Dec 3) — strikes on Iran could resume once Israeli government settled after election | Single basis, diary-quoted ("we'll see what happens… It would certainly make sense") | Reported, UNVERIFIED at primary |
| EIA petroleum status | No release today. Last: Wed Dec 2 (+3.288M bbl crude build, 4th straight; output record 14.088M bpd — carried). Next: Wed Dec 9, 10:30 ET | FACT (calendar) |
| EIA natgas storage | No release today. Last: Thu Dec 3 (−24 Bcf to 3,834 Bcf — carried). Next: Thu Dec 10, 10:30 ET | FACT (calendar) |
| USDA weekly export sales (released Thu Dec 3, 8:30 ET, w/e Nov 26) — **closes yesterday's UNVERIFIED item** | Corn 1.325 MMT (52.2M bu), −31% w/w and vs 4-wk avg, inside range 0.75–1.75 MMT; Mexico 729.8k, Japan 368.8k, Colombia 167.1k. Soybeans 1.427 MMT (52.4M bu), +89% w/w, +17% vs 4-wk avg, inside range 0.75–1.6 MMT; China 1.02 MMT. Wheat 836.2k MT (30.7M bu), +48% w/w, ABOVE top of range 0.35–0.6 MMT. Daily flash sale: 259k MT soybeans to China (Dec 3, 8am); trade figure: China now ~23.5 of 25.0 MMT covered. Beef 7,500 MT, pork 21,000 MT | FACT (USDA via Pro Farmer / DTN / DeLong, Dec 3) |
| USDA — next WASDE Thu Dec 10, 12:00 ET; Pakistan 1.5 MMT wheat tender (lowest offer $333.33/t CFR); Russia gov-to-gov 550k MT wheat offer; StatsCan all-wheat 37.34 MMT (vs 40.6 YA); Argentina soy planting 49%, production 53.6 MMT vs USDA 50 MMT | Tender/StatsCan/planting figures as reported by trade press | FACT as reported (ADMIS/DTN, Dec 4) |
| Section 301 — no new action Dec 4 | Brazil: hearing-appearance requests due Mon Dec 7; written comments Dec 30; public hearing Jan 14, 2027 (USTR Federal Register notice). Proposal: 10% on finished Brazilian aircraft (ends exemption) + sugar $0.44/kg raw cane / $0.60/kg raw beet & refined above quota, nondiscriminatory (all countries). No effective date proposed — nothing changes at the border yet. Brazil: Lula pushing talks; Amcham Brasil to file comments; Finance Ministry official called it "completely disproportionate"; USTR Dec 2 release says farmers/businesses "applaud"; USTR's stated basis (KPMG): Brazil took legal steps to retaliate — Section 307 modification | FACT (USTR FRN; KPMG; Paral News, Dec 1–3) |
| Section 301 — other economies (14 determinations, Nov 25) | No fresh follow-through Dec 4; general comments due Jan 5, 2027; hearings Jan 25, 2027 (carried) | FACT (carried) |
| China — pause on US-bound mineral export ban now runs to Jan 27, 2027 | Single basis (Pantherfield timed source check, Dec 4) | Reported, single basis |
| NVDA/BIS — halt status | No new company confirmation from Nvidia, Dell, or Supermicro. FT/WSJ Nov 25–26 reports on unnamed sources still the only basis. Maybank (Dec 1): curbs could slow SE Asia data-center expansion and squeeze financing for higher-risk projects through mid-2027. Rule mechanics confirmed: in-transit shipments must arrive by Dec 21; 90-day window for data centers serving China-headquartered customers to ~Feb 17, 2027; public comments close Jan 19, 2027; 12M TPP threshold; US entities exempt but monthly reports from Dec 1; Brazil is the 5th country in the rule | FACT as reported (Maybank via Business Bearings; NRB/BIS rule summary, Dec 2–4); halt itself UNVERIFIED at primary — whether the halt is temporary remains UNVERIFIED |
| NVDA — Huang follow-through after Dec 3 Senate hearing | Warren told MS NOW Huang "demonstrably lied to Congress" ("a felony"), will discuss a criminal referral to DOJ with committee colleagues (needs committee support; realistic only after Democrats take the chamber in Jan, when Warren is expected to chair; DOJ has repeatedly said it is not investigating Nvidia). Ricketts' board-subpoena push not acted on. Scott's preservation letter: confirm by Dec 10. Lutnick public hearing Dec 17, subpoena authorized if he skips (two sources now agree on Dec 17; the "Dec 10" date in one Dec 4 roundup is superseded). ABC News Dec 2: Nvidia received a DOJ subpoena, classified as witness not target. CNN (via LinkedIn summary): Huang held a high-level Energy Dept clearance in Mar 2026, now inactive — two unnamed sources, UNVERIFIED at primary; Sen. Britt called for further investigation. House Dec 1 closed-door transcript: still not confirmed published — UNVERIFIED | FACT as reported (BigGo/Vertex/Trade2Spike/LinkedIn, Dec 4); clearance item single basis |
| NVDA — Friday stock move | Closed $138.81, −7.81% vs Thu $150.57 (Yahoo v8 chart, pulled this session). Driver per Semafor (via Vertex Agency): Nvidia expected to miss its 10-Q deadline (due Fri, 40 days after Oct 25 quarter-end); second holdback since Nov 17 earnings; EDGAR check Fri afternoon showed no 10-Q filed; Nvidia did not respond to comment. Same session: US shed 6,000 jobs in Nov vs ~+90k expected (Desk 7's print); SEC reported to be examining Nvidia's accounting; Nasdaq −2.2%, S&P −1% (Reuters). NVDA now −42.96% from Oct 6 high ($243.37) | FACT (Yahoo v8; Semafor via Vertex Agency, Dec 4); 10-Q delay itself is Semafor-sourced, EDGAR absence corroborates the filing is not in |

### Futures levels (Fri Dec 4 session)

**Basis note (CFA — reconcile before comparing):** Two corrections to the Dec 3 package. (1) Its Thu oil levels (Brent $90.09 / WTI $84.28) were intraday electronic prints at 16:16 ET, NOT settles — official Thu settles were Brent **$92.94** (−2.51% vs Wed $95.33) and WTI **$84.36** (−3.02% vs Wed $86.99) (Reuters). The Dec 3 package's "Brent −5.50%" was an intraday-vs-close move; the true Thu settle move was −2.51%. All Thu→Fri moves below use the official settles. (2) Yahoo's futures daily bars are dated **one day earlier than the session** (verified: Yahoo "Dec 2" bar = $84.36 = Thu Dec 3 Reuters settle; "Dec 1" = $86.99 = Wed Dec 2 close). Yahoo's "Dec 3" bar is therefore the Fri Dec 4 session, corroborated by Morningstar's Fri intraday levels (WTI $82.89 / Brent $91.39 at 13:23 ET). For grains, Yahoo ZC/ZS match DTN's Mar corn / Jan soy closes, but ZW is the Dec contract, not Mar wheat — wheat uses DTN closes below.

| Contract | Fri Dec 4 level | Change vs Thu settle (recomputed) | As-of |
|---|---|---|---|
| WTI Jan-27 (CL=F) | $83.03 | **−1.58%** vs Thu $84.36; **+0.76%** vs Mon Nov 30 $82.40 | Yahoo v8, pulled ~13:45 PT Dec 4 |
| Brent Feb-27 (BZ=F) | $91.48 | **−1.57%** vs Thu $92.94; **+1.15%** vs Mon Feb-contract ~$90.44 (implied base — UNVERIFIED) | Yahoo v8, pulled ~13:45 PT Dec 4 |
| Brent–WTI spread | $8.45 | vs Thu settle spread $8.58 (92.94−84.36); the Dec 3 package's $5.81 was computed on intraday prints — superseded | Computed from settles above |
| Natgas Jan-27 (NG=F) | $3.561 | **−2.68%** vs Thu settle $3.659 | Yahoo v8, pulled ~13:45 PT Dec 4 |
| Gold Feb-27 (GC=F) | $3,809.30 | **+1.02%** vs Thu Yahoo close $3,770.90 | Yahoo v8, pulled ~13:45 PT Dec 4 |
| Corn Mar-27 (DTN) | $4.60¼ | −4¾¢ (**−1.02%** vs Thu $4.65); week −2¾¢ | DTN closing comments, 1:59pm CST Dec 4 |
| Soybeans Jan-27 (DTN) | $12.58 | −4¢ (**−0.32%** vs Thu $12.62); week −8¼¢ | DTN closing comments, 1:59pm CST Dec 4 |
| Wheat Mar-27 Chicago (DTN) | ~$5.84½ | −5¢ (**−0.85%** vs Thu $5.89½); week −6½¢ | DTN closing comments, 1:59pm CST Dec 4 |
| KC wheat Mar-27 (DTN) | $6.27 | −6¼¢ | DTN closing comments, 1:59pm CST Dec 4 |

**Session path (FACT):** Oil opened Fri near Thu settles (Brent $93.00 / WTI $84.38 at 0131 GMT, +6¢/+2¢) then slid all session — Reuters 0421 GMT: Brent $92.10 (−0.90%), WTI $83.58 (−0.92%); Morningstar 09:41 ET: Brent $90.66 (−2.5%), WTI $82.33 (−2.4%); Morningstar 13:23 ET: Brent $91.39 (−1.7%), WTI $82.89 (−1.7%), "recouped some losses" late. Driver per Reuters/Morningstar: rising US crude and fuel supplies + record output outweighing shipping risk; Phil Flynn: traders looked past the IRGC mine claim and a NYT report that US–Iran fighting was more intense than the Pentagon acknowledged. **Floor watch:** both benchmarks are now testing the Dec 1 intraday lows (~$91.60 Brent / ~$83.30 WTI per tradingnews) — Fri's levels sit at/below them. A close below breaks the spike's floor.

**Physical flows (FACT, Kpler via Morningstar/Reuters, Dec 4):** Total Middle East flows 18.9M b/d w/e Dec 1 (81% of prewar); Hormuz alone 53% of prewar. Gulf loadings Nov avg 18.4M b/d (>83% prewar) carried from Dec 3. Asian spot LNG ~$28.40/MMBtu (+173% vs late Feb); European gas storage ~65% full, ~18 pts below seasonal avg (carried, single basis).

**Grains read (FACT + INFERENCE):** Fri was a fade into the weekend — corn, soy, wheat all lower on a stronger dollar, profit-taking, and lower energy prices (DTN/ADMIS/Reuters). Soybean export commitments +62% vs year-ago against a USDA forecast of +14% (ADMIS) — the demand story is real but the market is waiting on WASDE (Dec 10) and South American weather. [INFERENCE] Wheat's beat (836k MT, above the range top) did not lift prices — the market treats it as one strong week in a range-bound market, with the Pakistan tender and Russian gov-to-gov offer as the next price-relevant events.

### What the curves appear to be pricing

[INFERENCE] Oil: the disruption premium has now fully deflated — prompt backwardation persists (fear premium in the front month) but the market prices the Hormuz attacks as a shipping-cost/floor story, not a supply-loss story, and the counterweight (4th straight US build, record 14.088M bpd output, recovering Gulf flows) is winning. The Kpler cushion-exhaustion item cuts the other way — Iranian supply to China is now genuinely constrained rather than deferred — but with global flows at 81% of prewar and the US at record output, the market is treating it as a China-specific supply problem, not a global one. Natgas: Fri's −2.68% gives back most of Thu's storage-draw rally — still a positioning/weather-model rally on a bearish winter fundamental, not a scarcity move. Gold: +1.02% while oil fell and equities sold off (Nasdaq −2.2%) — a haven bid, consistent with geopolitical headline risk plus the NVDA/governance overhang, not inflation.

### Desk 7 read-through (INFERENCE, not Desk 7's tally)

The crude→core PCE lag inference weakens further: WTI is now +0.76% vs Monday and Brent ~+1.15% on its own contract — no sustained-rise signal for a second day. No Desk 7 tally change implied from this desk. Flag for Desk 7: the Nov payrolls print (−6,000 vs ~+90k expected, per Reuters via Vertex Agency) is its print to score — it is cited here only as a driver of Friday's equity/oil session, not scored by this desk.

### What would change it

Named-vessel confirmation (or refutation) of the IRGC mine strikes; a confirmed Hormuz flow cut or closure; a US strike on Iranian energy infrastructure or an Iranian strike on Gulf energy infrastructure (both threatened, neither done); OPEC+ moving its June 2027 decision forward; EIA builds reversing into draws (next print Wed Dec 9); a colder turn in the Dec 7–10 weather models for natgas; WASDE Thu Dec 10; Brazil Section 301 hearing-appearance requests Mon Dec 7; Nvidia's Dec 10 records-preservation confirmation; Lutnick's Dec 17 hearing; any company confirmation (or denial) of the Dell/Supermicro shipment halt; Nvidia's 10-Q filing (or continued absence) — EDGAR check.

### UNVERIFIED items (fail-closed)

- **IRGC's claimed 6 mine strikes (Dec 1–2: 3; Dec 3–4: 3):** occurrence/count UNVERIFIED — no vessel named in either announcement; no independent maritime-agency confirmation; US official denial of the Tue claims; JMIC: no official/national authority has confirmed any mine strike. The *Glasgow* LNG-carrier projectile strike (Dec 2, UKMTO-verified) remains the only independently verified vessel incident this week. The Dec 3 package's "6th tanker mine strike" phrasing is superseded — the count is now 6 claimed, 0 verified.
- **Fujairah tanker strike (Dec 4) and US strike on STAR LINE:** single low-quality aggregator/social basis; Rigzone's Dec 4 report (Star Line drifting, no clear damage) contradicts the STAR LINE claim. UNVERIFIED.
- **Feb-27 Brent Monday close (~$90.44):** implied from the Dec 2 package's +4.81%, not directly quoted — the +1.15% week move carries this base.
- **Huang's Energy Dept clearance (Mar 2026, now inactive):** CNN via secondary summary, two unnamed sources — UNVERIFIED at primary.
- **House Dec 1 closed-door transcript:** still not confirmed published.
- **Lutnick hearing date:** Dec 17 now confirmed by two sources (updatefoxnews, trade2spike); one Dec 4 roundup said Dec 10 — treated as superseded, not carried.
- **China mineral-ban pause to Jan 27, 2027:** single basis (Pantherfield).
- **Term structure (OPIS backwardation shape):** not re-verified today — Dec 3 shape carried only as stale context, not as today's read.

**Sources:** Yahoo Finance v8 chart (CL=F, BZ=F, NG=F, GC=F, NVDA — pulled Fri Dec 4 ~13:45 PT); Reuters via Euronext/Morningstar (Dec 4, oil extends decline; week in oil, 13:23 ET); Morningstar/Dow Jones (Dec 4, oil prices fall more than 2%, 09:41 ET); Phil Flynn Energy Report via AlphaMaven (Dec 4); Oilprice (Dec 4, Iran claims three more tankers); gCaptain (Dec 4, IRGC mine claim via Reuters); Baird Maritime (Dec 4, Glasgow/Leader); Pantherfield Daily Signals (Dec 4, UKMTO/JMIC verification); Rigzone (Dec 4, Kpler floating stockpile; Star Line drifting); Discovery Alert (Dec 4, Kpler zombie tankers); marketflux.io (Dec 4, Fujairah/STAR LINE — single basis, UNVERIFIED); Keren Bobker Dubai Diaries (Dec 4 — diary source); USDA FAS Weekly Export Sales (released Dec 3, 8:30 ET) via Pro Farmer Market Snapshot (Dec 3), DTN (Dec 3), DeLong (Dec 3), UkrAgroConsult (Dec 3), Grain Central (Dec 4); DTN Closing Grain Comments (Dec 4, 1:59pm CST); ADMIS Ag Market View (Dec 4); USTR Federal Register notice (Brazil 301 modification, docket USTR–2026–0628/0629); KPMG TaxNewsFlash (Dec 1); Paral News (Dec 3); Semafor via Vertex Agency (Dec 4, NVDA 10-Q delay; Warren referral); Motley Fool (Dec 4, NVDA −8.94% intraday); Trade2Spike (Dec 4, NVDA close $150.57 Thu; Lutnick Dec 17); LinkedIn/Isenberg (Dec 4, Senate hearing record); Newisty (Dec 4, Scott preservation letter); AIstify (Dec 4, preservation demand); Dec 3 package §5 (EIA prints, Hormuz claims, term structure, USDA expectations).

**Desk status: RAN CLEAN.** No desk failure.

---

## 6. Box / Parity Observer

**Bottom line: no new parity violation.** Two fresh Haven box-rate prints (Dec 3 and Dec 4) keep the curve normally upward-sloping with no inversion and no negative rate. The S&P style pro-forma files fall due today, Dec 4 — contents are client-only, so no membership read is possible from public sources. No new Cboe/SEC parity-relevant filing today; one catch-up product filing (binary equity options, Nov 24) with no parity impact. No published parity-violation analysis surfaced in the last few days.

### SPX box-implied financing curve — two new prints

Haven SPX Box Rate, published Dec 4, 2026 from Dec 3 session data, plus the Dec 3 print (from Dec 2 data) that landed after yesterday's package. [FACT — https://haven.finance/rates, page crawled 2026-12-04 21:27 UTC]

| Print | 1M | 3M | 6M | 1Y | 2Y |
|---|---|---|---|---|---|
| Dec 4, 2026 (Dec 3 data) | 4.57% | 4.68% | 4.81% | 5.03% | 5.11% |
| Dec 3, 2026 (Dec 2 data) | 4.57% | 4.69% | 4.82% | 5.02% | 5.11% |
| Dec 2, 2026 (Dec 1 data, carried) | 4.55% | 4.63% | 4.79% | 5.01% | 5.08% |

- 1M flat at 4.57% across both new prints (+2bp vs Dec 2); 1Y +2bp and 2Y +3bp vs Dec 2. [FACT — arithmetic on the prints named]
- Curve still upward-sloping at every tenor in both prints; no negative rate, no inversion — i.e. no arbitrage signal. [INFERENCE from the prints]
- Caveat carried from Dec 3: these are reference rates derived from executed SPX box trades via OPRA/Databento, excluding Haven's 0.45% advisory fee — indicative, not executable quotes. [FACT — Haven methodology note on the same page]

### Index methodology — S&P style pro-forma files due today

- **Watch item matures today, Dec 4:** S&P DJI's revised U.S. style methodology (free cash flow + forward earnings + intangibles-adjusted book in value; 12-month momentum dropped from growth) takes effect at the annual reconstitution before the open Mon Dec 21, 2026, with pro-forma files first visible to clients starting today, Fri Dec 4. [FACT — TradingView/Benzinga, https://www.tradingview.com/news/benzinga:b353d12e7094b:0-s-p-changes-the-rules-here-s-new-value-vs-growth/ ; corroborated by S&P DJI's Sep 11, 2026 consultation results]
- **No public read on contents:** the pro-forma files are client distributions, not public releases. Which names move growth↔value is UNVERIFIED from public sources until S&P DJI publishes or a client-side leak appears. [UNVERIFIED — looked, no public source found this session]
- **Related, same effective date:** S&P DJI announced the December 2026 quarterly rebalance for the S&P/NZX indices today, Dec 4, effective prior to the open Mon Dec 21, 2026. [FACT — NZX announcement, https://beta.nzx.com/announcements/485049]
- **S&P 500 quarterly rebalance announcement expected after today's close** (Dec 4) by precedent — Sep 2026 announced Fri Sep 4, Dec 2025 announced Fri Dec 5, both effective the Monday before the third Friday. That is an inference from past cycles, not an official calendar; watch for the S&P DJI press release. [INFERENCE — precedent, not a scheduled fact; sources: Morningstar Dec 4, https://www.morningstar.com/news/marketwatch/20261204188/sp-500-changes-are-coming-these-companies-are-top-picks-to-join-the-index and alphio.ai rebalance guide]

### Exchange filings — catch-up, no parity impact

- **Cboe binary equity options (catch-up — notice Nov 24, not previously logged):** SEC Release No. 34-106980 (File No. SR-CBOE-2026-087) — notice of filing and immediate effectiveness of a proposed rule change to permit listing of binary equity options (European-style, cash-settled, on individual stocks, ETFs and ETNs). Filed Nov 13, 2026; notice Nov 24, 2026. [FACT — http://www.sec.gov/files/rules/sro/cboe/2026/34-106980.pdf]
- No parity impact expected: binary options are a separate product with no put-call parity linkage to vanilla chains; they do not touch SPX settlement or box treatment. [INFERENCE]
- **Nothing new today** in Cboe/SEC parity-relevant filings. SR-CBOE-2026-085 (SPXO fee surcharge, QCC fees) remains open for comment through Dec 9, 2026, with no parity implication. [FACT — carried from Dec 3; SEC Release No. 34-106897]

### Published parity analysis — nothing new

- No published parity-violation or box-arbitrage analysis surfaced in the last few days. [FACT — search of web sources this session, Dec 4]
- The two Shin arXiv papers on the SPX/RUT carry gap (put-call parity residuals vs OIS discount; arXiv 2605.12250v5 and 2604.19605) are May 2026 — not new; their finding stands as previously understood: quoted parity is tightly compressed in price space while an OIS-discounted synthetic-forward wedge remains, interpreted as an implementation premium under finite arbitrage capital, not a payoff-level violation. No desk action. [FACT — arXiv, May 26, 2026]
- EarningsNow's Nov 28 educational piece (SPY Dec 4 forward $728.74 vs $728.32 close; K + C − P constant within 3 cents across strikes 726–730) shows parity holding within spread on that date — corroborating, not a violation. [FACT — https://earningsnow.app/blog/the-strike-where-call-and-put-cost-the-same, evidence cutoff Nov 28, 2026]

### Carry-forwards from the Premium desk (Dec 3 package §3)

- **TSLA Dec 9 flag, RESOLVED this run:** Dec 3 live pull showed TSLA Dec 9 ATM C−P mid exceeding S−PV(K) by ~$2.20 (0.5% of spot) while call/put IVs agreed (43.5% vs 42.9%) — read as likely stale post-close marks, not tradeable alpha. Today's fresh live pull (§3) shows TSLA Dec 9 gap −$0.06 — passes within spread. The anomaly does not reproduce; do not carry the Dec 3 flag as a live signal. [FACT — §3 live pull, this session]
- **SPY/QQQ Dec 18 parity still dividend-confounded:** December distribution amounts remain undeclared (Desk 2), so C−P cannot be closed against S−PV(K). [UNVERIFIED — carried]

### Verdict

- **Thesis:** quoted SPX parity remains tight; the box-implied financing curve is the market's own discount rate and it is behaving normally.
- **Evidence:** two fresh Haven prints, both upward-sloping, 1M 4.57% → 2Y 5.11%, no inversion or negative rate; no new parity-violation analysis; no parity-relevant exchange filing today.
- **What would change it:** a Haven/box print showing an inverted or negative implied rate; a new Cboe/OCC methodology filing touching SPX settlement or box treatment; a published parity-violation analysis with verifiable quotes; the S&P style pro-forma contents (client-only) surfacing publicly with a large growth/value migration.

**Desk status: RAN CLEAN.** No desk failure. No desk-run parity computation performed today (light-touch desk; deterministic parity math from the Premium desk's live pull is carried, not recomputed).

---

## 7. Bonds & Rates desk (Desk 7 — consolidated deliverable)

**Question in one sentence: does the Dec 9 FOMC still hike 25bp after this morning's payrolls and Michigan prints?**

### Rates table (FACT — repo module + independent FRED re-pull, this session)

Module run: `cd ~/workspace/github/hedge-desk && python3 -c "from hedge_desk import rates_desk; ..."` — mode **REAL_FRED_RATES**, `as_of` 2026-12-04, schema `hedge-desk-rates-desk-1.1.0`. Cross-check (Sentry W48 F1–F9, still open): independent direct FRED re-pull via `rates_desk.fred_series_rows` returned identical DFF/DGS2/DGS10/SOFR/EFFR values, and Yahoo v8 chart ^TNX Dec 3 close 5.076% corroborates FRED DGS10 5.08%. Module fed-funds and curve-slope figures are therefore carried as FACT this run, with the cross-check noted — not on the module's word alone.

| Read | Value | As-of | Change |
|---|---|---|---|
| EFFR (DFF) | **3.89%** | Dec 3, 2026 (FRED) | +0.01pp vs Oct 5 baseline 3.88% (module window); target range unchanged 3.75–4.00% |
| 2Y (DGS2) | **4.86%** | Dec 3, 2026 (FRED) | Flat vs Dec 2 (4.86%) |
| 10Y (DGS10) | **5.08%** | Dec 3, 2026 (FRED) | +1bp vs Dec 2 (5.07%); above 5.00% a third straight close |
| 2s10s slope | **+22bp** (5.08 − 4.86) | Dec 3, 2026 | Widened 1bp from +21bp (Dec 2); upward-sloping |
| SOFR | **3.93%** | Dec 3, 2026 (FRED) | −6bp vs Dec 2 (3.99%) |
| EFFR (funding leg) | 3.89% | Dec 3, 2026 (FRED) | Flat |
| OBFR | 3.88% | Dec 3, 2026 (FRED) | — |
| SOFR − EFFR funding spread | **+4bp** | Dec 3, 2026 | Narrowed 6bp from +10bp (Dec 2) |
| Policy move over window | NO_CHANGE | Oct 5 → Dec 3 | DFF/EFFR cross-check AGREE (0.00pp difference) |

Yahoo cross-check (v8 chart, pulled this session): ^TNX closes Nov 30 4.923% → Dec 1 5.054% → Dec 2 5.076% → Dec 3 5.076% → Dec 4 intraday 5.022%. ^FVX (5Y — never labeled 2Y) Dec 3 4.923%, Dec 4 intraday 4.859%. The 10Y sits ~5.0–5.1% into the decision; no funding stress (SOFR–EFFR +4bp, inside normal range).

### The two decisive prints — both landed this morning (FACT)

**November payrolls — BLS Employment Situation, released Fri Dec 4, 8:30 ET (USDL-26-1747)**
- **Nonfarm payrolls −6,000** in November (consensus +85,000, range +50k to +210k). BLS: "essentially unchanged."
- **Revisions: Sep +60k → +3k; Oct +165k → +144k** — combined −78,000.
- **3-month average: (+3k + 144k − 6k) / 3 = +47k.** (Arithmetic from the three prints named; corroborated by Zillow Research: "added 47,000 jobs on average over the past 3 months.")
- **Unemployment rate 4.0%** (Oct 4.1%), lowest since Jan 2025 — but driven by labor-force exit: participation 61.8% (from 61.9%), 178k left the labor force, only 22k more people had jobs (household survey).
- **Average hourly earnings +0.2% m/m, +3.0% y/y** — smallest y/y wage gain in nearly six years (TradingKey/BLS).
- Sector detail: leisure & hospitality −31k (second straight monthly loss), transportation & warehousing −13k, retail −6k, financial −5k; health care +17k (below its 30k 12-mo avg), manufacturing +13k, construction +8k. Diffusion: 56.8% of industries adding jobs (Oct 57.0%).
- **Trigger verdict: CUT.** Rule: CUT if 3-mo avg < +50k. +47k is below the tripwire by 3k. Payrolls flips NEUTRAL → CUT — the first CUT in the tally since housing starts flipped to NEUTRAL on Dec 3.

**Michigan December prelim — U-M Surveys of Consumers, released Fri Dec 4, 10:00 ET**
- **Year-ahead inflation expectations 3.5%** (Nov final 3.7%, Oct 4.7%). Sentiment index 55.7 (Nov final 51.5, consensus 53.2); expectations index 58.8 (Nov 52.9); current conditions 50.8 (Nov 49.4). Long-run (5–10y) expectations 3.2% (Nov 3.3%). Survey conducted Nov 17–Dec 1 — **closed before the jobs report**.
- **Trigger verdict: NEUTRAL (boundary).** Rule: HIKE if yr-ahead > 3.5%. The print is 3.5% — exactly on the tripwire, not above it. Per the rule as written it is not a HIKE read. Michigan flips HIKE → NEUTRAL. **Knife-edge flag:** the published figure is rounded to one decimal; the unrounded value could sit either side of 3.50%, and the final (due Dec 18) can revise. A final at 3.6%+ restores HIKE; a final at 3.4% confirms NEUTRAL. Do not over-read a 0.0pp margin.
- Hsu (U-M): year-ahead expectations "remains above the 3.4% seen in February before the Iran conflict began"; for the fourth straight month ≥60% of consumers expect interest rates to rise in the year ahead.

### Core-indicator table (FACT — FRED direct pulls this session unless noted)

| Indicator | Trigger rule | Today's read | Verdict | Change vs prior |
|---|---|---|---|---|
| Core PCE (PCEPILFE, BEA via FRED) | HIKE if y/y > 2.5% or m/m > +0.25%; CUT if y/y < 2.2% | **y/y +3.26%, m/m +0.29%** (Oct 131.312 vs Sep 130.929, Oct-25 127.165; BEA Oct release Nov 25) | **HIKE** | Unchanged verdict; y/y up from Sep +3.14% (revised); m/m down from Sep +0.32% (revised) — still above both tripwires |
| Breakevens (T5YIE / T10YIE, FRED) | HIKE if > 2.75%; CUT if < 1.75%; NEUTRAL 2.0–2.5% | **2.15% / 2.13%** (Dec 3) | **NEUTRAL** | Unchanged; both eased ~4–5bp from Nov 12 (2.31%/2.24%) |
| Michigan expectations (MICH, U-M) | HIKE if yr-ahead > 3.5%; CUT if < 2.5% | **3.5% yr-ahead, Dec prelim** (Nov final 3.7%; rel. Dec 4, 10:00 ET) | **NEUTRAL** | **FLIP: HIKE → NEUTRAL** (at tripwire, not above; see above) |
| Payrolls, 3-mo avg (PAYEMS, BLS via FRED) | HIKE if > +150k; CUT if < +50k | **+47k** (Nov −6k, Oct +144k rev., Sep +3k rev.; FRED PAYEMS Nov 159,209k) | **CUT** | **FLIP: NEUTRAL → CUT** (was +137k on pre-revision data) |
| Initial claims, 4-wk avg (ICSA, DOL via FRED) | CUT if > 300k; NEUTRAL < 250k | **194,000** (w/e Nov 28: 181k; prior weeks 202k/202k/191k; DOL rel. Dec 3) | **NEUTRAL** | Unchanged; weekly 181k is a 57-year low — no layoff signal at all |
| Job openings (JTSJOL, BLS via FRED) | HIKE if 3-mo change positive; CUT if −500k over 3 mo | **7,739k, Oct 2026** (Jul 7,335k → Oct +404k; BLS USDL-26-1744, rel. Dec 1) | **HIKE** | Unchanged verdict, stronger: highest since May 2024; openings/unemployed 1.09; hires flat 5.37M, quits fell to 3.3M — demand up, hiring not |
| Real GDP (GDPC1, BEA via FRED) | HIKE if > 2.5% ann.; CUT if < 1.0% | **Q3 +4.3% annualized, 2nd estimate** (BEA, rel. Nov 25; revised up from 3.4% advance; Q2 +2.2%) | **HIKE** | Unchanged verdict, stronger: +0.9pp revision; FRED levels Q2 24,408.011 → Q3 24,665.201 corroborate ≈ +4.3% |
| Housing starts (HOUST, Census via FRED) | CUT if −5% over 3 mo; HIKE if rising through high rates | **1,309k, Oct** (Jul 1,369k → Oct −4.4%; Sep 1,191k) | **NEUTRAL** | Unchanged (flipped CUT → NEUTRAL Dec 3 on the Oct rebound) |
| HY OAS (BAMLH0A0HYM2, ICE BofA via FRED) | CUT if > 5.00%; NEUTRAL < 4.00% | **3.48%** (Dec 3) | **NEUTRAL** | Unchanged; tightened from 3.77% (Nov 12) — no credit stress |
| FOMC vote & guidance (federalreserve.gov) | HIKE if dissents favor tightening / hawkish language; CUT if reverse | Oct 28: held 3.75–4.00%, **10–2, Cook + Hammack dissenting for +25bp**; statement: "Inflation remains elevated." Nov 18 minutes released; market read hawkish, pointing to a Dec hike | **HIKE** | Unchanged; blackout in effect since Nov 28 — no new speakers before the decision |

**Tally: 4 HIKE / 1 CUT / 5 NEUTRAL** (was 5 HIKE / 0 CUT / 5 NEUTRAL as of Dec 3). Two flips, both against the hike: payrolls NEUTRAL → CUT, Michigan HIKE → NEUTRAL.

### Broker POV per line (INFERENCE from the FACTs above — what each read does to the discount-rate input and the margin of safety)
- **Core PCE (HIKE):** The decision variable is unchanged and still fires both tripwires (y/y +3.26%, m/m +0.29%). Anchor the discount rate to the higher regime; the Oct print is the last PCE before the decision and it gives the Committee no cover to hold on inflation grounds. Next PCE (Nov) lands after the decision.
- **Breakevens (NEUTRAL):** 2.15%/2.13% and easing — the bond market is not pricing a credibility crisis. Room for 25bp, not a forced 50bp. The tripwire is a break above 2.75%.
- **Michigan (NEUTRAL, boundary):** The household-expectations leg no longer fires. The credibility gap vs breakevens (3.5% vs 2.13%) narrowed but persists. Do not average the two series; do not call 3.5% a HIKE read — the rule requires strictly above. The Dec 18 final is the re-check.
- **Payrolls (CUT):** The first CUT in the tally. Apply the rule as written: a +47k 3-mo average is below the +50k tripwire, and it is not a one-print artifact — the revisions (−78k combined) did as much damage as November itself. This is the evidence a hold argument would cite, and it is why the call stays 25bp, not 50bp. Counterweight, stated plainly: the same report shows unemployment at 4.0% and claims at a 57-year low — hiring stalled, layoffs absent. A labor market that is not hiring and not firing is not the same as a cracking one; the CUT read is about the flow (job creation), not the stock (unemployment).
- **Claims (NEUTRAL):** 181k weekly / 194k 4-wk average, 106k below the CUT tripwire. The fastest labor signal says no deterioration. It directly tempers the payrolls CUT: if claims turn, the labor read flips fast; until then the CUT rests on hiring, not firing.
- **JOLTS (HIKE):** 7,739k openings, +404k over 3 months, 1.09 per unemployed worker — demand has not rolled over. It corroborates the "not cracking" half of the labor picture and rules out the "labor is cracking" case for a hold on the demand side. Hires flat while openings rise is the tension to watch: employers posting, not filling.
- **Real GDP (HIKE):** +4.3% (revised up 0.9pp) removes the "restraint is biting" objection. Growth is the backdrop, not the trigger — it supports absorbing a hike, it does not force one.
- **Housing starts (NEUTRAL):** −4.4% Jul→Oct sits inside the −5% tripwire by 0.6pp. The rate-sensitive sector is soft but no longer firing CUT. A hold argument loses its second leg here.
- **HY OAS (NEUTRAL):** 3.48% and tightening — the market is neither doing the Fed's tightening work nor forcing an easing response. No defensive action on credit; watch is a break above 5.00%.
- **FOMC vote & guidance (HIKE):** Weight the vote above any single print: two dissents for an immediate hike plus "Inflation remains elevated" is the Committee stating its lean, and the Nov 18 minutes confirmed it. The Dec 4 labor prints arrive inside the blackout — no speaker can walk them back before Dec 9.

### Market pricing vs the indicator read (FACT — Kalshi direct page read + FedWatch secondhand, this session)

- **Kalshi** (event page `kxfeddecision-26dec`, crawled Dec 4 21:29 UTC / 13:29 PT): **25bp hike 95%, hold 3%, hike >25bp 2%**. Total hike 97%. Vs Dec 3 (25bp $0.95, total hike $1.00): total hike −3pp, 50bp tail ~5% → 2%. The payrolls print shaved the tail, not the base case. (Kalshi trade API unreachable from this shell, HTTP 000; page read used instead.)
- **CME FedWatch** (secondhand — no public text API; two sources conflict on the tail): Cointelegraph + bbx, as of 15:00 UTC Fri Dec 4: **25bp 94.6% (Thu 92.5%), 50bp 5.4% (Thu 7.5%)**. TradingKey reports 96.6%/3.4% — same direction, different tail; carry 94.6%/5.4% as lead (timestamped, two-source corroborated), note the conflict. Hold is priced at ~0%.
- **Agreement/disagreement:** Markets and indicators agree on direction (25bp hike) and on size (the 50bp tail fell on both Kalshi and FedWatch after payrolls). The disagreement is inside the indicator set itself: the labor flow (payrolls CUT) now dissents from the price anchor (core PCE HIKE) and the demand read (JOLTS HIKE), while the fastest labor signal (claims NEUTRAL, 57-year low) sides against the payrolls CUT. The tally weakened 5/0/5 → 4/1/5; market pricing barely moved (25bp 95% → 94.6–95%). The market is pricing the vote and the PCE anchor, not the payrolls flow.
- **January:** Dec 3 package had Kalshi Jan 25bp $0.62, total hike $0.65 — **not re-pulled this session; UNVERIFIED as a current read.** The payrolls print is the kind of data that moves January odds; do not carry the Dec 3 January figures as today's.

### Verdict

- **Thesis:** The Dec 9 **25bp hike call HOLDS**, but it is narrower than yesterday. The two decisive prints moved the tally against the hike (payrolls to CUT, Michigan to NEUTRAL), yet neither touches the two pillars the call rests on: core PCE still fires both tripwires (+3.26% y/y, +0.29% m/m), and the Committee has already stated its lean (10–2 vote, two hike dissents, hawkish minutes). Markets agree: 25bp at ~95% on both Kalshi and FedWatch, 50bp tail cut to 2–5% after payrolls.
- **Evidence:** tally 4 HIKE / 1 CUT / 5 NEUTRAL (was 5/0/5); payrolls 3-mo avg +47k < +50k tripwire with −78k combined revisions; Michigan Dec prelim 3.5% exactly at the >3.5% tripwire; JOLTS 7,739k (+404k/3mo) and claims 181k/194k say the labor market is stalled, not cracking; 10Y 5.08%, 2s10s +22bp, SOFR–EFFR +4bp — no funding stress; Kalshi 25bp 95%, FedWatch 25bp 94.6%.
- **What would change it:** (1) The Dec 9 decision itself — the call is decided Wednesday 2:00 PM ET, with a new dot plot and press conference (Chair Warsh). (2) A Dec 18 Michigan final at 3.6%+ would restore the HIKE read retroactively — moot for December, live for January. (3) Nov CPI Dec 10 (after the decision) and Nov PCE later in Dec move January odds, not December's. (4) Any claims 4-wk average above 300k would flip the fast labor signal to CUT and put the January path in doubt — currently 106k away.

### Graham lens (arithmetic, not opinion)

- 10Y 5.08% (Dec 3 FRED; Yahoo ^TNX Dec 3 5.076%, Dec 4 intraday 5.022%). At assumed perpetual growth g = 3.00%, the Gordon multiple 1 ÷ (r − g): 48.08x at 5.08% vs 50.51x at the 4.98% Nov-10 anchor in the desk7 doc — **−4.8%** on the multiple from the +10bp move. Earnings power did not change on any data in this session's pulls.
- Duration ≈ 8 puts the same +10bp move at about **−0.80%** on a 10-year position (approximation; ignores convexity).
- The margin of safety is thinner at the same prices: any intrinsic-value estimate carried at the old 4.98% anchor overstates value by ~5% on this sensitivity. Re-anchor to 5.08%.
- Earnings-yield vs bond-yield spread: UNVERIFIED (bond side verified at 5.08%; earnings side unverified from any primary source this session). No live spread is asserted.
- The defensive read: the bond side pays ~5% on a contractual claim, so equity risk must be compensated from price — a wider required discount, not a chase for yield.

### Items NOT verified this run (stated plainly)

- Kalshi January-meeting pricing (not re-pulled; Dec 3 figures not carried as today's).
- FedWatch 50bp tail: 5.4% (Cointelegraph/bbx, timestamped) vs 3.4% (TradingKey) — secondhand conflict, lead figure stated.
- Michigan Dec prelim unrounded value (published 3.5% to one decimal; the HIKE/NEUTRAL call turns on the second decimal — final due Dec 18).
- FRED MICH series lags U-M by ~2 months (latest FRED obs Oct 4.7%) — all Michigan reads above are U-M release values, not FRED.
- November CPI (Dec 10) and November PCE — not yet released; no figures asserted.

**Sources (pulled/checked this session, Fri Dec 4, 2026, ~13:30–14:00 PT):** Repo module: `hedge_desk.rates_desk.rates_environment()` (REAL_FRED_RATES, as_of 2026-12-04) — DFF/DGS2/DGS10/SOFR/EFFR/OBFR/DFEDTARU/DFEDTARL via fred-skill-cli-json-api. Direct FRED re-pull: `hedge_desk.rates_desk.fred_series_rows` — PCEPILFE, T5YIE, T10YIE, MICH, PAYEMS, ICSA, JTSJOL, GDPC1, HOUST, BAMLH0A0HYM2, DFF, DGS2, DGS10, SOFR, EFFR (window Jun 1–Dec 4, 2026; PCEPILFE/GDPC1 from 2025). Yahoo Finance v8 chart (UA-only): ^TNX, ^FVX 5-day closes. BLS Employment Situation Nov 2026 (USDL-26-1747), rel. Dec 4, 8:30 ET — via Econoday/Reuters/Kitco/Investopedia/Zillow/SHRM/stockanalysis (payrolls −6k, unemployment 4.0%, revisions −78k, AHE +0.2%/+3.0%). BLS JOLTS Oct 2026 (USDL-26-1744), rel. Dec 1 — via BLS release + SHRM/SeekingAlpha/newsandstats (7,739k openings, hires 5.365M, quits 3.3M, layoffs 1.567M). U-M Surveys of Consumers Dec prelim, rel. Dec 4, 10:00 ET — via Reuters/WSJ/Kitco/TipRanks/dpa-AFX (sentiment 55.7, yr-ahead 3.5%, 5–10y 3.2%, survey Nov 17–Dec 1). BEA GDP 2nd estimate Q3 2026, rel. Nov 25 — bea.gov (real GDP +4.3% ann., revised from 3.4% advance; next release Dec 23). DOL initial claims w/e Nov 28 (rel. Dec 3) — via Dec 3 package + FRED ICSA (181k; 4-wk avg 194k recomputed). Kalshi Dec-2026 Fed meeting event page (kxfeddecision-26dec), crawled Dec 4 21:29 UTC — 25bp 95%, hold 3%, >25bp 2%. (Kalshi trade API unreachable from this shell, HTTP 000; page read used instead.) CME FedWatch — secondhand via Cointelegraph + bbx (25bp 94.6%, 50bp 5.4%, as of 15:00 UTC Dec 4) and TradingKey (96.6%/3.4%, conflicting tail). Prior state: ~/workspace/hedge-desk-research/desk7-core-indicators.md (Nov 13 snapshot + Dec 3 package tally 5/0/5); ~/workspace/hedge-desk-research/2026-12-03.md. CFA discipline: ~/workspace/custom-skills/local-cfa-financial-analysis/SKILL.md (evidence labels, sign/basis reconciliation, verdict as thesis/evidence/what-would-change-it). No reference module loaded — rates desk, no earnings release or vol surface in scope.

**Desk status: RAN CLEAN.** No desk failure. Module ran REAL_FRED_RATES; all 10 indicators scored from pulls run this session. Two tally flips (payrolls → CUT, Michigan → NEUTRAL); Dec 9 25bp call holds, narrower. Desk 7 consolidated doc updated in place.

---

## Run notes

- IV-inputs file: `~/workspace/hedge-desk-research/nightly/2026-12-04-iv-inputs.json`, as_of 2026-12-04T07:55:16-07:00 (premarket, 0-DTE) — within the 26h guard. All file levels labeled PREMARKET / 0-DTE; tradeable IVs from the labeled live Yahoo pull (§3).
- Desk scratch sections: `~/workspace/goals/hedge-desk-daily-research/hidden_files/desk{1..7}-*-2026-12-04.md`.
- Quant Lab ledger: 17 rows appended (#524–#540); 539 rows total (TEST 8 / WATCH 309 / INTEGRATE 12 / ARCHIVE 210).
- Desk 7 consolidated doc `~/workspace/hedge-desk-research/desk7-core-indicators.md` updated in place by the Desk 7 run.
- No git operations, no PRs, no code changes in this run. Research and input only.
