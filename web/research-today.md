# Hedge-desk daily research — Fri Dec 11, 2026 (13:30 PT run)

Research and input only. Paper-only; value lens (mispricings, intrinsic-value gaps, margin of safety). No Risk of Ruin, no trade authorization. Every material claim labeled FACT / INFERENCE / SPECULATION / UNVERIFIED, with source + as-of. Watchlist: SPY, QQQ, AAPL, MSFT, NVDA, TSLA.

## Most decision-relevant items (5)

1. **FOMC hiked 25bp on Dec 9 (12-0) to 4.00–4.25% — the desk's Dec 9 call held. The question is now January.** Desk 7 tally 4 HIKE / 1 CUT / 5 NEUTRAL (unchanged from Dec 6). Prediction markets price a Jan 25bp hike at 66–75%, but futures-implied is 20% — a 53.5pp cross-venue gap, the widest since the desk started tracking it. HY OAS widened 28bp in a week to 3.76%, 24bp from the 4.00% boundary — the credit watch item. [Desk 7]
2. **IV windows are re-contaminated — the "clean read Dec 3/4" expectation is void.** Nov 5 has aged out of the 20-day window; the driver is now the Nov 23 NVDA-reinstatement rally (SPY +4.60% = 41.2% of 20-day variance; QQQ +6.76% = 37.5%; NVDA +27.37% = 61.6%). No clean IV-vs-realized verdict on SPY/QQQ/NVDA/TSLA until the ~Dec 22 pull. Live 3DTE IVs (Dec 14 expiry) sit below jump-inflated RV20s on all six names — that is an artifact of the jumps, not a cheap-premium signal. [Desk 3]
3. **Oil fell 6% Friday (WTI $77.01) on a political-premium unwind while Hormuz on the water got worse, not better.** 4 transits Dec 10 vs ~88/day pre-crisis; two more tankers struck Dec 7; JMIC keeps a "severe" threat rating. EIA showed a bigger-than-expected build (+2.36M crude) and record US production (14.215M b/d). Price and physical risk diverged — the desk's key tension. [Desk 5]
4. **NVDA governance escalated, not resolved.** Huang admitted in Dec 10 classified House Intelligence testimony that "Regrettably, NVIDIA chips have been diverted to China"; his retain-ownership proposal was rejected by both parties; the probe is widening to cabinet-level officials; the Dec 9 10-Q discloses a new Dec 2025 grand-jury subpoena re Megaspeed. Lutnick testifies Dec 17. NVDA closed Dec 10 at $125.57. [Desk 5]
5. **Calendar is quiet; two corrections to desk anchors.** No watchlist earnings until late January (MSFT/TSLA ~Jan 27, AAPL ~Jan 28, NVDA ~Feb 24, all estimates). SPY goes ex-div Dec 18 (amount undeclared), QQQ Dec 21 ($0.7941). Corrections: NVDA pays $0.25/qtr ($1.00/yr), not the ~$0.01 anchor — raised 25× in May 2026; AAPL is $0.27/qtr, not $0.26. [Desks 1, 2]

---

## 1. Earnings Event desk

**Verdict: No watchlist name reports earnings in the next two weeks (Dec 11–25, 2026). [FACT, verified]**

| Symbol | Next earnings | Timing | Implied move | Historical avg move |
|---|---|---|---|---|
| AAPL | 2027-01-28 (estimate) | n/a — outside window | n/a | n/a |
| MSFT | 2027-01-27 (estimate) | n/a — outside window | n/a | n/a |
| NVDA | 2027-02-24 (estimate) | n/a — outside window | n/a | n/a |
| TSLA | 2027-01-27 (estimate) | n/a — outside window | n/a | n/a |
| SPY / QQQ | — | ETFs; no earnings | — | — |

Sources + as-of: Yahoo Finance quoteSummary `calendarEvents`, pulled live Dec 11 ~13:30 PT via cookie+crumb handshake (all four symbols returned). Nasdaq earnings-calendar API corroborates for the dates checked: Dec 11 (13 rows), Dec 14 (17 rows), Dec 15 (21 rows) — no watchlist names. Nasdaq sweep of Dec 16–24 was incomplete (endpoint ~30s/date; killed after Dec 15) — the verdict does not depend on it, because Yahoo gives each name's next earnings date and all four fall in Jan–Feb 2027.

- "No earnings in the window" — **FACT** (Yahoo per-symbol next-date + Nasdaq spot-check; all dates are estimates, `isEarningsDateEstimate: true`, so dates could move).
- Implied expected move / historical earnings-day move — **not applicable this run**: no binary event inside the window. Marked n/a rather than computed. **UNVERIFIED** if anyone asks for a number — none exists.
- Next-quarter consensus (context only, Yahoo, as-of today — **FACT** as reported consensus, not a prediction): AAPL EPS $2.92 (range 2.84–3.18), revenue $156.58B; MSFT EPS $4.85 (4.78–4.97), revenue $96.69B; NVDA EPS $2.87 (2.54–3.11), revenue $130.27B; TSLA EPS $0.50 (0.36–0.88), revenue $29.10B.
- Last reported quarters (context, **FACT**, Yahoo `earningsCallDate`): AAPL Nov 2, MSFT Oct 28, NVDA Nov 17, TSLA Oct 21, 2026.
- **What would change the verdict:** any watchlist name confirming or pulling forward an earnings date into Dec 11–25, or an unscheduled binary event (e.g. an NVDA governance-related update). Implied-move work belongs in the late-January runs.
- **Cross-desk note:** no earnings inside any near-term options expiry for the watchlist; the Premium desk treats the window as earnings-free.

---

## 2. Dividend Opportunity desk

**Window:** ex-dividend dates Dec 11, 2026 – Jan 8, 2027 (4 weeks). Base closes Dec 11 (Yahoo v8 chart): SPY $705.36, QQQ $640.57, AAPL $338.65, MSFT $439.91, NVDA $127.53, TSLA $349.17.

### In-window ex-dividend dates

| Symbol | Ex-div date | Amount | Pay date | Yield (fwd/TTM) | Source + as-of |
|---|---|---|---|---|---|
| SPY | **Fri Dec 18, 2026** | UNVERIFIED — not yet declared (Q3 was $1.8888) | Jan 29, 2027 | TTM ~1.1% (secondary estimate) | State Street 2026 Dividend Distribution Schedule (issuer, rev. Nov 17); corroborated by Wall Street Horizon, Dividend Vision; as of Dec 11, 2026 |
| QQQ | **Mon Dec 21, 2026** | **$0.7941** (declared) | Jan 11, 2027* | ~0.49–0.50% fwd | Ex-date + amount: AlgovestIQ, DripCalc, YieldMaxCalc (all Dec 10–11); pay date per Wall Street Horizon / Dividend Vision issuer schedule; as of Dec 11, 2026 |

\* **FACT (conflict flagged):** QQQ pay date is disputed across secondaries — Jan 11, 2027 (Wall Street Horizon, Dividend Vision, citing issuer schedule) vs Dec 28, 2026 (DripCalc, DividendMax) vs Jan 7, 2027 (DivTrkr). Ex-date Dec 21 and amount $0.7941 agree across 5+ sources. Pay date treated as **UNVERIFIED** pending Invesco confirmation.

### Out-of-window / no dividend

| Symbol | Next ex-div | Amount | Note |
|---|---|---|---|
| MSFT | Feb 18, 2027 | $0.98/qtr ($3.92/yr, 0.89% fwd) | Declared Dec 2, 2026; pay Mar 11, 2027. **FACT:** Nasdaq dividend history + Yahoo quoteSummary agree. |
| AAPL | ~Feb 2027 (not yet declared) | $0.27/qtr ($1.08/yr, 0.32% fwd) | Last ex-div Nov 12, 2026, paid Nov 16. **FACT:** Nasdaq history + Yahoo agree. |
| NVDA | ~Mar 2027 (not yet declared) | $0.25/qtr ($1.00/yr, ~0.78% fwd) | Last ex-div Dec 2, 2026, pay Dec 23, 2026. **FACT:** Nasdaq history + Yahoo agree. |
| TSLA | None | $0.00 | **FACT:** pays no dividend (Yahoo quoteSummary, Dec 11). |

### Increases / cuts / specials

- **NVDA — CORRECTION to the desk anchor (FACT, verified by two sources):** NVDA no longer pays ~$0.01/qtr. It raised the quarterly dividend 25×, from $0.01 to **$0.25**, declared May 20, 2026, first paid Jun 26, 2026 (Nasdaq dividend history; Yahoo dividendRate $1.00/yr corroborates). The raise is old news (May), not a new announcement — no action, but the anchor was stale.
- **AAPL — increase, already in effect (FACT):** raised $0.26 → $0.27/qtr, declared Apr 30, 2026, first paid May 14, 2026 (Nasdaq history). No new raise announced since.
- **MSFT — no change (FACT):** Dec 2, 2026 declaration holds $0.98/qtr; the Sep 15, 2026 raise to $0.98 stands. Consecutive-increase count: **24 consecutive annual increases (incl. the Sep 2026 raise)**, per the standing dividend-count standard — no raise announced in the current calendar year beyond that one.
- **No cuts, no specials announced** for any watchlist name in the window. **SPY watch item (INFERENCE):** State Street's schedule lists a potential excise distribution Dec 31, 2026 (ex/record Dec 31, pay Jan 29, 2027); amount unknown, existence not confirmed — do not treat as a declared special.
- **AAPL / NVDA consecutive-increase streak counts: UNVERIFIED** this session (not checked against issuer history; not asserted).

### Cross-desk note (FACT)
SPY's Dec 18 ex-div falls on the December monthly options expiry (third Friday). Premium desk should note the ~$1.89 distribution drag on Dec 18 open; amount undeclared, so the drag is **UNVERIFIED** until State Street declares it.

**Bottom line:** Two in-window events, both ETFs, both routine quarterly distributions: SPY ex-div Dec 18 (amount TBD) and QQQ ex-div Dec 21 ($0.7941). No watchlist single name goes ex-div before Jan 8; no new increase, cut, or special was announced. Nothing here changes any margin-of-safety read — yields remain 0.3–0.9% on the single names.

**Sources:** Yahoo Finance v10 quoteSummary + v8 chart (cookie+crumb handshake, Dec 11, 2026); Nasdaq dividend-history API (api.nasdaq.com/api/quote/{sym}/dividends, Dec 11, 2026); State Street SPDR Dividend Distribution Schedule 2026 (ssga.com, rev. Nov 17, 2026); Nasdaq dividends calendar API scanned Dec 11, 2026–Jan 8, 2027 (no watchlist rows — SPY/QQQ confirmed instead via issuer schedule + aggregators above, since Nasdaq's calendar endpoint returned no ETF rows).

---

## 3. Overnight Premium desk (IV)

**IV inputs freshness guard — PASS (FACT):** `nightly/2026-12-10-iv-inputs.json`, `as_of` 2026-12-10T21:58:35−07:00 (~15.5h old at run start — within the 26h guard, usable, but **STALE / yesterday's post-close**; its Dec 11 expiry died 16:00 ET, before this 13:30 PT run). Live supplement = Yahoo v7 options pull this session, 2026-12-11 21:29 UTC (13:29 PT), cookie+crumb, nearest *live* expiry Dec 14 (Mon, DTE=3) via `?date=` rollover — all six symbols printed with two-sided quotes. Realized window in both legs: 20 closes 2026-11-11 → 2026-12-09.

### IV table

| Symbol | ATM IV (STALE 1DTE, Dec 10) | ATM IV (LIVE 3DTE Dec 14) | RV20 (thru Dec 9) | Live IV − RV20 | Window-contingent | Earnings in window |
|---|---|---|---|---|---|---|
| SPY | 31.5% | **14.5%** | 26.5% | −12.0 pts | **YES — 41.2%** | None |
| QQQ | 44.6% | **19.5%** | 41.1% | −21.6 pts | **YES — 37.5%** | None |
| AAPL | 31.2% | **16.0%** | 16.3% | −0.3 pts | No — 19.5% | None |
| MSFT | 50.8% | **26.3%** | 32.4% | −6.2 pts | No — 19.7% | None |
| NVDA | 87.4% | **43.4%** | 128.5% | −85.1 pts | **YES — 61.6%** | None |
| TSLA | 64.2% | **32.8%** | 74.0% | −41.2 pts | **YES — 30.0%** | None |

Live legs (**FACT**, Yahoo 13:29 PT): SPY call 17.2% / put 11.7% (spot 705.36, strike 705); QQQ 21.3% / 17.6% (640.57 / 641); AAPL 16.5% / 15.4% (338.65 / 337.5); MSFT 25.6% / 27.0% (439.91 / 440); NVDA 42.3% / 44.6% (127.53 / 128); TSLA 32.9% / 32.7% (349.17 / 350).

### Stale-jump screen — driver is Nov 23, not Nov 5 (FACT, verified this session)

Recomputed from Yahoo closes; shares reproduce the file exactly. **Nov 5 has aged out of the window (starts Nov 11). The contaminating jump is now Nov 23** — the NVDA-reinstatement rally: SPY +4.60% (41.2% of variance), QQQ +6.76% (37.5%), NVDA +27.37% (61.6%). Nov 20 is the second contributor everywhere (SPY −3.71%, 26.8%; QQQ −5.84%, 27.9%; NVDA −15.09%, 18.7%). TSLA's driver is different: Dec 7 −10.93% (30.0%, just over the line), with Nov 23 +10.85% (29.6%) a near-equal second. **Consequence: the earlier "clean read Dec 3/Dec 4" expectation is void — a new jump re-contaminated the windows.** SPY/QQQ/NVDA windows clear only when Nov 23 ages out, ~Dec 22 pull; TSLA's Dec 7 driver ages out on the Dec 14 pull, but Nov 23 sits just under the threshold (29.6%), so expect borderline, not clean.

### Verdicts (all WINDOW-CONTINGENT except AAPL/MSFT — and even those are tenor-mismatched)

- **No clean IV-vs-realized verdict on SPY, QQQ, NVDA, TSLA.** Their RV20s are jump-inflated; the negative live IV−RV spreads (−12 to −85 pts) say IV sits below a *distorted* realized, not that premium is cheap. **INFERENCE:** the spreads are an artifact of the Nov 23/Dec 7 jumps still in the window, not a richness signal.
- **AAPL: IV ≈ realized (−0.3 pts), clean window — closest thing to a fair read, and it says fairly priced.** MSFT: IV 6.2 pts below RV20 on a clean window — mildly soft, but 3DTE IV vs 20-day realized is a mismatched-tenor screen, not a verdict. **FACT:** no symbol shows IV above its (clean or dirty) RV20 on the live 3DTE read.
- **Elevated IV rank: UNVERIFIED.** IV rank needs IV history; no free source provides it. Do not read "elevated" off levels alone — the Dec 10 1DTE prints (NVDA 87%, TSLA 64%, MSFT 51%) were expiry-day marks, not rank evidence.

### Term structure (directional only — tenor-mixed)

1DTE (stale, Dec 10 post-close) → 3DTE (live) falls steeply on all six: SPY −17.0 pts, QQQ −25.1, AAPL −15.2, MSFT −24.5, NVDA −44.0, TSLA −31.4. **INFERENCE:** near-term event/expiry premium bleeding off after the Dec 11 expiry; part of the gap is mechanical (short-dated IV rises into expiry), so treat as directional, not a curve read. No Dec 18 weekly print was taken — nearest live expiry is Dec 14.

### Flags & data-quality notes

- **Earnings in window: none** (**FACT** per file's Nasdaq 45-day sweep, Dec 10 — next_earnings null all six). No binary-event premium to avoid into Dec 14.
- **Skew inversion (INFERENCE, single-strike snapshot):** SPY/QQQ call IV exceeds put IV at the ATM strike by 5.5 / 3.6 pts — inverted vs typical index put-skew, consistent with upside-call demand after the Nov 23 rally. Not a surface read; one strike only.
- **Crossed quotes (FACT, quote-quality caveat on those legs):** AAPL Dec 14 put bid 1.77 > ask 1.65; NVDA Dec 14 call bid 2.10 > ask 2.03. Their IVs print clean but rest on crossed markets.
- File note: repo `options_failover` unavailable, legacy Yahoo-only pull used — Yahoo worked; no impact.

### What would change the verdict

Monday Dec 14 premarket pull (live expiry-day read + first Dec 18 weekly print); Dec 14 pull for TSLA's window (Dec 7 driver ages out, Nov 23 borderline); ~Dec 22 pull for SPY/QQQ/NVDA clean windows (Nov 23 ages out); any IV-history source would unlock IV rank. No premium-selling signal is actionable from this desk today: the only clean-window reads (AAPL at parity, MSFT mildly soft) are tenor-mismatched screens, and four of six windows are jump-contaminated.

---

## 4. Open Quant/AI Model Lab

Method **FACT**: arXiv q-fin listing Dec 10–11 (read at source, coverage control — the API `submittedDate` range query returned only 13 items and missed most of the listing, same gap as prior runs) + SSRN/journal search leg, deduped vs ledger (all 17 IDs/titles 0 hits pre-append; ledger ends at #600). 17 new candidates #601–#617, all scorer-run via `hedge_desk.research_intelligence.assess_source` (module, never hand-scored). GitHub leg skipped per run ban — code links stated in records NOT verified. Abstract-only evidence throughout — all findings **UNVERIFIED**.

- **#603 Yang — "Machine-Checked Proof Companions for a Quant Library" (arXiv:2612.16166v1, 10 Dec 2026), 60 WATCH** (run top, tied): 9 QuantLib engine changes shipped with Lean proof companions; maintainer merged 5 PRs; companions disclose what they do NOT prove (float behaviour, early returns, input validation). Companion to ledgered #588 (census: only 4.0% of defects need a non-trivial derivation). Methodology transfer to desk validation practice. Scorer: signal 4 / data 4 / impl 3 / risk 4 / cred 3, reproducible False.
- **#614 Li et al. — "Faithfulness Under Pressure: Hallucination Detectors for Financial RAG" (arXiv:2612.15528v1, 26 Aug 2026), 60 WATCH** (run top, tied): FinDER-HD benchmark + filing-scale PHANTOM stress test; GEPA/COPRO stable as context grows, demo-heavy methods degrade; LLM-as-Judge threshold-dependent. Directly relevant to desk LLM use on filings/earnings calls. Scorer: 4 / 4 / 3 / 4 / 3, reproducible False.
- **#612 Cunningham et al. — "Understanding the Econometric Decisions of Autonomous AI Agents" (arXiv:2612.16805v1, 10 Dec 2026), 57 WATCH**: 3,200 Opus agent runs on minimum-wage DiD — identical Opus 5 runs report the same estimate 1% of the time (Opus 4.6: 31%); a methods guide cut TWFE use 100%→3–13%, contextual cues restored it to 85–97%. Corroborates #594/#595/#597: agent reports need the same falsification audit as backtests. Scorer: 4 / 4 / 2 / 4 / 3, reproducible False.
- **#615 Gao/Wang — "Exact Simulation of the SABR Model: The General Case" (arXiv:2612.15979v1, 10 Dec 2026), 57 WATCH**: Fourier–Laplace exact sampler under general β/ρ with absorbing/reflecting boundary; claims to outperform competitors where exact simulation was previously unavailable. Premium-desk vol-model simulation core. No code stated. Scorer: 4 / 4 / 2 / 4 / 3, reproducible False.
- **#608 Zhao/Abdi/Abdi — "Asymmetric Information-Based Stock Trading" (arXiv:2612.16128v1, 10 Dec 2026), 54 WATCH**: information-transmission framework complementing PIN; 17 years, 500+ US stocks; two new parameters (correct-estimation probability, information content of order flow). Microstructure lane. Scorer: 4 / 4 / 2 / 3 / 3, reproducible False.
- **#613 Nagarajan/Ashok — "Herd Immunity and Learning Externalities in Markets of Shared Foundation Models" (arXiv:2612.15545v1, 1 Sep 2026), 54 WATCH**: closed-form stability condition (feedback reproduction number m_N); 50 firms fine-tuning one vendor model behave as one learner 50× larger; reproduces REFLEX 1.74×/3.16× amplification bit for bit. Market-stability + desk-LLM-use relevance. Scorer: 4 / 3 / 2 / 4 / 3, reproducible False.
- **#610 Hu et al. — "Portfolio Risk Measurement and Optimization Based on Gaussian Mixture Models" (arXiv:2612.14586v1, 9 Dec 2026), 51 WATCH**: analytical CVaR/ERM under GMM; Gaussian-kernel input ≡ l₂ regularization link. Risk-measurement methodology. Scorer: 3 / 3 / 2 / 4 / 3, reproducible False.
- **#616 Olkhov — "Portfolio Selection Forecasts Are a Belle Art, Not Economics or Finance" (arXiv:2612.15702v1, 9 Dec 2026), 51 WATCH**: three obstacles to justified variance forecasts (trade-volume variance, 4th moments of values/volumes, 4th moments of macro variables — "almost absent"). Directly supports the desk's forecasting-honesty doctrine. Scorer: 4 / 2 / 2 / 4 / 3, reproducible False.
- **#601 Jobson/Takano — "Exploring the Performance of Lightweight LLMs for Portfolio Optimization" (arXiv:2612.13753v1, 3 Oct 2026), 56 WATCH**: SLMs (<10B) beat Markowitz on small problems, match Wasserstein DRO on larger ones; accepted IEEE COMPSAC 2026; code link stated in comment (NOT verified). Scorer: 3 / 3 / 3 / 3 / 4, reproducible False.
- **#602 Lihn — "Fractional distributions and polynomially tilted stable law" (arXiv:2612.12082v1, 7 Dec 2026), 48 WATCH**: GSaS family (covers SaS, Student-t, exponential-power); fits symmetric approximations to SPX bull/bear regimes. Return-distribution reference. Scorer: 3 / 3 / 2 / 3 / 3, reproducible False.
- **#607 Huang et al. — "Does Artificial Intelligence Reduce Investor Disagreement?" (arXiv:2612.15547v1, 2 Sep 2026), 48 WATCH**: GAI-interaction belief dispersion predicts abnormal volume; GAI tone predicts returns; disagreement rises post-earnings even as asymmetry falls. Earnings-lane adjacent; proprietary microdata, not replicable. Scorer: 4 / 2 / 2 / 3 / 3, reproducible False.
- **#605 Scholl/Paulusch — "The Fundamental Matrix: Diversification, the Square-Root Formula, and Manifolds of Constant Risk" (arXiv:2612.13479v1, 8 Dec 2026), 45 WATCH** (band floor): error bounds + third-order correction for the square-root capital-aggregation formula; RORAC-optimal portfolio characterization. Theory, no empirical data. Scorer: 3 / 2 / 2 / 3 / 3, reproducible False.
- **#604 Prakash — "From Caldeira-Leggett to Multiplicative Noise" (arXiv:2612.15550v1, 2 Sep 2026), 42 ARCHIVE**; **#606 Ostaszewska/Zajkowski — "α-normal distributions" (arXiv:2612.13737v1, 20 Aug 2026), 43 ARCHIVE**; **#609 Lange/Ralph — "Poisson optimal stopping" (arXiv:2612.14872v1, 9 Dec 2026), 39 ARCHIVE**; **#611 Kim/Wong — "Robust Stochastic Optimization in Diffusion Markets" (arXiv:2612.16151v1, 10 Dec 2026), 42 ARCHIVE**; **#617 Mijatović/Pistorius/Mata — "Optimal time to sell a stock" (arXiv:2612.16306v1, 10 Dec 2026), 42 ARCHIVE** — all on band discipline (theory-only or no desk transfer).

Triage exclusions (no rows): prediction markets 2612.13723/2612.15568 (standing exclusion); crypto/stablecoin 2612.14298/2612.11941/2612.15955/2612.15892; climate/macro/labor/dev-econ 2612.13560/2612.14106/2612.15240/2612.15701/2612.13706/2506.08945/2509.00101; LLM-ops/philosophy/marketing/games 2612.15495/2612.11824/2612.13736/2612.13711/2612.15847/2612.15329/2612.15824/2612.15565/2612.13783/2612.12276/2612.11774/2612.17089/2612.16857/2612.11937.

MOVEMENT (no new rows): **#284 Boucher WP7 v1.2→v2.0** (Nov 2026, retitled, 6-referee peer review, 98 items): the OOS gain and stress claim did NOT survive — median MSE ratio to HAR-RV 1.001, stress association Holm p=0.10 / Romano–Wolf p=0.37. Stays WATCH (54); the v2.0 nulls are the desk-usable read (IV surface: in-sample info, no OOS loss reduction). **#413 Neururer skew premiums** now journal-published (Financial Review 2026, DOI 10.1111/fire.70031); stays WATCH. **#317 Ruelloux bond string model v1→v2** and **#318 Qureshi rebalance game v1→v2** (both 26 Nov 2026); dispositions unchanged. Re-checks via arXiv API id_list: #4 (still v1), #9 (still v2), #13 (still v1), #14 (still v3), #15 (still v1), #20 (still v2), #21 (still v3), #25 (still v4, 2026-11-10), #30 (still v3), #31 (still v3), #257 (still v2, 2026-11-12), #312–#323 spot set (all still v1 except #317/#318 above) — no other version movement, all stay WATCH/ARCHIVE as recorded.

**FACT:** no INTEGRATE/TEST movement (run max 60, tied #603/#614). No new dividend-forecasting or purged-walk-forward candidate; the Nov 27 three-build sequence is not re-proposed. Ledger appended: rows #601–#617 in `quant-lab-ledger.md` (now 616 rows: TEST 12 / WATCH 366 / INTEGRATE 12 / ARCHIVE 226). Verdict: the run's edge is agent-reliability and falsification (#612/#614/#603) plus SABR exact simulation (#615); what changes it: full-paper/code verification in sandbox, v2 movement on the WATCH set.

---

## 5. Weather / War / Logistics Futures Events

### Headline
**Oil had its biggest one-day drop of the year Friday as the war premium unwound — even while tanker attacks in Hormuz intensified.** WTI settled near $77 (−6.0%) and Brent near $83 (−6–8% depending on contract), the lowest since August. The move was driven by de-escalation politics (House war-powers vote, Israeli leadership change), a hawkish Fed, and a bearish EIA build — not by any improvement on the water, where transits fell to 4/day and two more tankers were struck Dec 7. That divergence — price down, physical risk up — is the desk's key tension this week.

### Catalyst table

| # | Catalyst | FACT | INFERENCE / SPECULATION | Evidence label |
|---|---|---|---|---|
| 1 | **EIA Weekly Petroleum Status Report, released Wed Dec 9** (week ending Dec 4). Commercial crude **424.6M bbl, +2.36M** (5th straight weekly build); gasoline **223.2M, +4.42M**; distillate **112.7M, +5.89M** (largest single-week distillate build since Jan 2025); Cushing **24.5M, −0.53M**; SPR **267.1M, −3.4M**; US crude production **14.215M b/d, a record high**. All three builds beat consensus (per ToxicTraders consensus: crude +1.50M, gasoline +1.68M, distillate +1.62M). Next release Wed Dec 16, 10:30 ET. | Builds are larger than seasonal norms (5-yr avg same-week crude change is a −0.37M draw); crude sits ~1% below its 5-yr average, distillate ~5% below. A looser-than-expected US balance supports the bearish supply read on price. | **FACT** (EIA WPSR via OilPriceAPI, Arc Research, GSM, ToxicTraders — four sources agree on all headline figures) |
| 2 | **USDA December WASDE (WASDE-678), released Thu Dec 10, 11:00 CT.** Corn 2026/27 ending stocks **1.858B bu, +100M** vs November — entirely from a 100M-bu export cut (to 3.175B bu); production/yield unchanged (15.893B bu, 179.6 bu/ac). Soybean ending stocks **unchanged at 300M bu** (crush −20M, exports +20M). Wheat ending stocks **748M bu, +5M** (imports). Cotton production **−530k bales to 12.65M**; ending stocks **3.0M bales, −700k**. Season-avg prices unchanged: corn $4.60, soybeans $12.10. Next WASDE + annual Crop Production: Mon Jan 12. | Corn carryout landed ~73–83M bu above the trade average (~1.785B) — the only number that moved against expectations (DTN: US corn neutral-to-bearish, soy/wheat neutral). Bearish for corn futures near-term; final yield still unsettled until Jan 12. | **FACT** (USDA WASDE-678 via Iowa Farm Bureau, Ag Optimus, American Ag Network, DTN — consistent) |
| 3 | **IEA monthly outlook, Fri Dec 11.** IEA cut its 2027 global supply forecast; still projects supply exceeding demand by **2.5M b/d in 2027** (down from 3.8M b/d prior forecast). Global demand seen **−2.7M b/d in 2026, +2.2M b/d in 2027**. | Even the agency that first called the glut now sees a smaller surplus — but still a surplus. Supports the bearish 2027 curve read, not a tight-market read. | **FACT** (IEA, via Rigzone/TT News/Mansfield) |
| 4 | **Hormuz: strait effectively closed, Day 286** (closure began Feb 28, 2026). **4 transits logged Dec 10** (3 inbound, 1 outbound) vs ~88/day pre-crisis norm; down from 12 on Dec 9. Kpler: Hormuz clearances ~9.0M bpd week to Dec 1, ~53% of ~17.1M pre-war. ~230 ships anchored off Fujairah, 94% dark (Sentinel-1, Dec 9). | Physical flows remain severely impaired despite the price drop; the market is pricing politics, not tonnage. | **FACT** (Windward via thehormuzstrait.com SITREP Dec 11; Kpler via The National Dec 4) |
| 5 | **Hormuz: two tankers struck Dec 7** (UKMTO/JMIC — unknown projectiles; 3 tankers struck since Dec 1). JMIC Dec 10 update keeps **"severe" threat** rating; deliberate hostile action "highly likely." | Escalation on the water is ongoing, not easing — the price move is a premium unwind, not a risk reduction. | **FACT** (UKMTO/JMIC via Maritime News; The Energy Tribune) |
| 6 | **IRGC Navy claims two tankers exploded after striking naval mines** (one north of Qeshm Island, one eastern strait); warns AIS-off vessels on "unauthorised routes" face mine risk. | — | **UNVERIFIED** — UKMTO: Iranian mine-strike claims "had not been independently confirmed by official or national authorities"; vessel identities and damage unconfirmed. Do not treat as fact. |
| 7 | **US pressed shipowners to resume Hormuz transits.** At a CENTCOM-hosted London meeting (Dec 10–11), Energy Secretary Chris Wright urged shipowners/commodity traders to send more tankers through the strait; adviser reportedly suggested reluctant firms sell vessels to higher-risk operators. 130+ vessels attacked in the strait this year; foreign vessels hit at 3–5/day this month. | Washington is pushing commercial risk-taking to sustain flows; insurers push back ("the only number that matters is how many ships get hit"). If transits rise, flows recover; if a pushed transit is hit, the premium snaps back. | **FACT** (Wright statements Dec 11 via TT News; FT via cor.ax) |
| 8 | **Iran: vessels visiting Israeli ports from Jan 1, 2027 barred from Hormuz transit for up to 24 months** (announced this week). | Adds a 2027 compliance/insurance overhang for a slice of the fleet; watch for operator guidance. | **FACT** (per Mansfield Energy week-in-review; primary text not independently verified — treat the exact scope as **UNVERIFIED** in detail) |
| 9 | **Fed raised rates this week** (Dec 9–10 FOMC) and signaled more increases; dollar firmer, equities weak — cited as a macro layer in Friday's oil selloff alongside thin pre-Christmas liquidity and CTA/systematic selling (open interest near lowest since 2024). | Hawkish Fed = demand-growth concern + risk-off flow; amplified a fundamentally bearish day. Rates read itself is Desk 7's lane. | **FACT** (Investopedia Dec 11; Rigzone/Barchart) |
| 10 | **NVDA — fresh governance development (Dec 10).** Huang testified ~2.5 hrs in a closed-door classified House Intelligence Committee hearing; admitted "Regrettably, NVIDIA chips have been diverted to China" and proposed a retain-ownership model (NVDA keeps title to systems sold to foreign cloud providers, Fleet Intelligence tracking, physical inspections) starting with Vera Rubin. Lawmakers from both parties rejected the plan as inadequate. Probe widening: testimony sought from VP Vance, Sec. Rubio, Sec. Bessent, Deputy AG Blanche; Commerce Sec. Lutnick to testify before Senate Banking Dec 17. NVDA filed its 10-Q Dec 9 within the extension — repeats two material weaknesses, discloses a Dec 2025 grand jury subpoena re Megaspeed not in earlier filings. DOJ unsealed an indictment Dec 8 against an electronics exec for routing NVDA hardware via Megaspeed to China. NVDA closed Dec 10 at $125.57. | Governance overhang is escalating, not resolving: the retain-ownership proposal was rejected, the probe is expanding to cabinet-level officials, and the 10-Q carries a new subpoena disclosure. Watch Dec 17 Lutnick testimony and any NDAA chip-tracking provisions. | **FACT** (NVDA prepared remarks via VLSI; ChronicleAI; Chip Dispatch; Sharpe Terminal research — hearing was classified, no public transcript; quotes are from NVDA-shared prepared remarks) |
| 11 | **China demand signal.** Sinopec research institute: China oil consumption expected **−8% in 2026** (gasoline −9.8%, diesel −11.9%); China crude imports **−14% in Jan–Nov 2026**. | High prices accelerated China's EV shift; a structural demand drag, not a one-off. | **FACT** (Sinopec via Mansfield Energy) |

### Futures levels (Yahoo Finance v8 chart, front-month)

| Contract | Level | Prior close | Day change | As-of |
|---|---|---|---|---|
| WTI crude (CL=F) | **$77.01** | $81.91 | **−6.0%** | Fri Dec 11 close (Yahoo ts 21:18 UTC) |
| Brent crude (BZ=F) | **$82.83** | $90.18 | **−8.1%** | Fri Dec 11 close (Yahoo ts 21:18 UTC) |
| Natural gas (NG=F) | **$4.003** | $3.974 | +0.7% | Fri Dec 11 close |
| Gold (GC=F) | **$3,748.40** | $3,745.80 | +0.1% | Fri Dec 11 close |

Notes: WTI $77.01 corroborated by Finimize ($76.98) and Rigzone ("settle near $77", −5.8%). Brent prints vary by contract/timing across sources ($82.84 Barchart Feb contract matches Yahoo; $84.61 Finimize; $85.28 intraday TT News) — Yahoo's $82.83 is the reported level; treat cross-source Brent variance as contract/timing, not error. Week: WTI −7.6%, Brent −6.7% (Barchart); both benchmarks down ~7.5% on the week per Mansfield, second straight weekly decline; lowest since early/mid-August. Bearish WTI put skew: bearish options pricier than bullish calls for the first time in 11 months (TT News).

### What the curve appears to be pricing
- **Crude: de-escalation + surplus, not tightness.** Friday's −6% day unwound the war premium built since March (WTI had held above $80 since March) on political signals, while the physical strait stayed closed and attacks continued. IEA still sees a 2.5M b/d 2027 surplus; EIA showed a bigger-than-expected US build and record production; hedge-fund net length was already slashed to ~12k contracts (Dec 1) from ~106k in mid-September — so this was fresh selling, not a leveraged-long liquidation (Barchart).
- **Natgas/gold: quiet.** Natgas +0.7% and gold flat — no flight-to-safety bid in gold despite the equity selloff; nothing in today's data changes the winter gas read.
- **Ag: corn bearish tilt.** December WASDE loosened corn via exports, not supply; soy/wheat neutral. Cotton tightened (3.0M bales ending stocks, tightest of three years shown).

### What would change each read
- **Oil bearish read:** a confirmed tanker hit on a US-escorted or pushed transit, a Hormuz closure escalation, or an OPEC+ supply response would re-price the premium fast — the physical risk is unchanged while the price fell. Conversely, a funding/ceasefire deal or Senate passage of the war-powers resolution would extend the unwind.
- **EIA read:** next WPSR Wed Dec 16 — a draw after five straight builds would challenge the loose-balance narrative.
- **WASDE read:** final 2026 yields land with the Jan 12 Crop Production report; a yield cut would reverse the corn loosening.
- **NVDA read:** Lutnick testimony Dec 17 and NDAA chip-tracking text; any Commerce enforcement action or penalty disclosure.
- **Government-data watch:** the CR funding the federal government runs through **today, Dec 11**. Both scheduled releases this week (EIA Dec 9, WASDE Dec 10) published on time — no disruption observed. Whether a funding extension passes before Dec 12 determines whether next week's releases stay on schedule; no shutdown framing is warranted from this week's evidence.

### Desk verdict
Material week. The single most decision-relevant item: **oil's −6% Friday drop is a political-premium unwind layered on a genuinely looser physical balance (EIA build + record production + IEA surplus), while Hormuz on the water got worse, not better** — price and physical risk diverged. Second: **December WASDE loosened corn only** (exports, not yield). Third: **NVDA's Dec 10 testimony escalated the export-control probe** (diversion admitted, retain-ownership plan rejected, probe widening to cabinet officials, new grand-jury subpoena disclosed in the 10-Q). No new USDA/EIA disruption; no fresh logistics shock beyond Hormuz, which is ongoing, not new.

**Sources:** EIA WPSR Dec 9 (via oilpriceapi.com, getarcresearch.com, gsmglobalnews.com, toxictraders.com); USDA WASDE-678 Dec 10 (via iowafarmbureau.com, agoptimus.com, americanagnetwork.com, DTN); IEA Dec 11 (via Rigzone, TT News, Mansfield Energy); Windward/thehormuzstrait.com SITREP Dec 11; UKMTO/JMIC via maritimenews.com; Energy Sec. Wright statements Dec 11 (ttnews.com, FT via cor.ax); NVDA prepared remarks/House Intel hearing Dec 10 (vlsi.kr, chronicleai.org, chipdispatch.com, research.sharpeterminal.org); Yahoo Finance v8 chart (CL=F, BZ=F, NG=F, GC=F), Fri Dec 11 close.

---

## 6. Box / Parity Observer

**Bottom line:** No new parity-violation analysis or index-methodology change in the last ~48h. One live watch item carries forward: Cboe's new AM-settled SPX weekly root (SPXO) has its second listed expiry **Dec 16, 2026** — parity/box work on that date must use the SPXO (AM-settlement) root, not SPXW (PM-settlement); mixing roots mixes settlement bases.

**What was checked**
- Web sweep for fresh (last ~48h) published work on index-options parity, box spreads, and put-call parity violations — nothing new; the recent items are educational/evergreen (Quantopia parity guide, Nov 24, 2026; Summitward box-spread loan explainer, updated ~Aug 2026) and a crypto-venue parity scan (OptionsLab, Jul 2026 data), none of it equity-index or desk-relevant. **FACT.**
- Cboe index-methodology notices: no new S&P 500 methodology change. The standing item is Cboe's Nov 9, 2026 launch of SPXO AM-settled SPX weeklies (initial expirations Nov 18 and Dec 16, 2026, aligned to VIX settlement dates); SPXO stops trading 5:00 p.m. ET the day before expiry and settles to the SPX opening settlement price, vs SPXW's PM close settlement. Source: Cboe notice (ww2.cboe.com/notices/content/?id=62439) and Dec 1, 2026 write-up of the Dec 18 dual settlement (SPX AM vs SPXW PM straddles ~4.00 apart at the 7,350 strike on Nov 30 close — a settlement-basis gap, not a parity violation). **FACT** (as-of Nov 30 / Dec 1 sources; no update in the last 48h).
- Repo parity notes (read-only): latest are `docs/research/daily/parts/2026-09-22-parity.md` and `2026-09-23-quant-lab-parity.md` — September, nothing new. **FACT.**
- Data-vendor methodology note (minor, for the record): FlashAlpha's Dec 1–3 changelog says SPX/SPXW now price off the live index level carried forward, while NDX/RUT and others keep a put-call-parity forward refit from quotes — a vendor pricing change, not a market parity finding. **FACT.**

**Live parity check:** Not computed. **UNVERIFIED** — this run starts after the 16:00 ET close and the Dec 11 expiry died at the close, so no clean intraday quotes are available; post-close marks would be solver residuals, not tradeable prices. Next clean check: Monday's session on the Dec 18 expiry (note: Dec 18 lists under both SPX-AM and SPXW-PM roots — do not mix them in one parity computation).

**Watch item for the desk:** Dec 16 SPXO expiry (AM-settled, VIX-settlement-aligned) — first live test of the new root's settlement basis; flag any SPXO/SPXW same-date price gap that exceeds the settlement-basis expectation as a parity question, not as an arbitrage signal, until the basis is confirmed.

---

## 7. Bonds & Rates desk (Desk 7)

**Caveat first (Sentry W48):** `rates_desk.py` remains on conditional keep — F1–F9 findings unaddressed since Nov 18, so the module's fed-funds change and curve slope are not cited on the module's word alone. Both were cross-checked this session against a second basis: FRED direct CSV pulls (DFF, DGS2, DGS10, SOFR, EFFR) **and** Yahoo v8 chart (^TNX Dec 10 close 4.929% corroborates FRED 10Y 4.93%). The cross-check passes — the numbers below are stated as FACT with the cross-check noted, not on the module alone.

### The decision — the Dec 9 call HELD

**FACT:** The FOMC raised the target range 25bp to **4.00–4.25% on Dec 9, unanimous 12-0** — the second hike of 2026 (September hike, October hold). Corroborated across the Fed statement as quoted by Advisor Perspectives/J.P. Morgan and the FRED data: EFFR stepped 3.89% → **4.14% on Dec 10**, the hike landing in the effective rate. The Summary of Economic Projections: median 4.6% by end-2027 (was 4.1% in the September SEP) — 9 participants project two hikes in 2027, 8 project three. Next meeting Jan 26–27, 2027. The desk's Dec 9 call is closed as correct; the live question is now January.

### Rates table (module pull + FRED direct CSV, as_of Dec 11; latest obs Dec 10)

| Series | Read | Change vs Dec 3 read | Source / as-of |
|---|---|---|---|
| EFFR (DFF) | **4.14%** | +25bp step Dec 10 (was 3.89% through Dec 9) | FRED direct CSV, Dec 10; module agrees. Module's over-60-day change +0.26 is consistent with the verified +0.25 step. |
| 2Y (DGS2) | **4.78%** | −8bp (was 4.86%) | FRED, Dec 10 |
| 10Y (DGS10) | **4.93%** | −15bp (was 5.08%) | FRED, Dec 10; Yahoo ^TNX close 4.929% corroborates |
| 2s10s slope | **+15bp** (4.93 − 4.78) | Narrowed from +22bp Dec 3; curve still upward-sloping | FRED arithmetic, Dec 10; module spread 15.00bp agrees. (Module's `curve_slope` 0.01875 is the per-year slope, not the spread — do not quote it as bp.) |
| SOFR / EFFR / OBFR | 4.15 / 4.14 / 4.13% | SOFR–EFFR **+1bp** (was +4bp Dec 3) | FRED, Dec 10 |
| 13W bill (^IRX, front-end anchor) | **4.24%** | +2bp vs Dec 3 (4.213%) | Yahoo v8 chart, Dec 10 close; Dec 11 intraday 4.245% |

**INFERENCE:** Yields fell *after* the hike — the 10Y dropped 9bp on Dec 9 alone (5.01% → 4.92%) — the market had the hike priced and bought the outcome. Funding is calm: SOFR–EFFR compressed to +1bp; no stress signal in the funding spread.

### Core indicators — tally for the January decision: 4 HIKE / 1 CUT / 5 NEUTRAL (unchanged from Dec 6)

| Indicator | Trigger rule | Today's read | Verdict | Broker POV |
|---|---|---|---|---|
| Core PCE (PCEPILFE, BEA) | HIKE if y/y > 2.5% or m/m > +0.25% | Oct y/y +3.26%, m/m +0.29% (BEA rel. Nov 25; FRED). No new print. | **HIKE** | Anchor the discount rate to the higher regime. The decision variable is PCE; November PCE lands after this run and before Jan 27. |
| Breakevens (T5YIE / T10YIE) | HIKE if > 2.75% | **2.14% / 2.13%** (Dec 10; was 2.15/2.13 Dec 3) | NEUTRAL | Anchored: no credibility crisis, room for 25bp, not a forced 50bp. |
| Michigan expectations (MICH, U-M) | HIKE if yr-ahead > 3.5% | Dec prelim **3.5%** (Dec 4; Nov final 3.7%). Exactly at the tripwire, not above it. | NEUTRAL | The household-expectations leg has dropped out of the hike case. Dec 18 final at 3.6%+ restores HIKE — live for January. |
| Payrolls, 3-mo avg (PAYEMS, BLS) | CUT if < +50k | **+47k**; Nov −6k, Oct +144k (rev.), Sep +3k (rev.); combined revisions −78k (BLS USDL-26-1747, Dec 4). No new print. | **CUT** | Apply the rule as written. The revisions did as much damage as November. Counterweight: unemployment 4.0%, claims at a 57-year low — hiring stalled, layoffs absent. |
| Initial claims, 4-wk avg (ICSA, DOL) | CUT if > 300k | Weekly **193k** w/e Dec 5 (up from 181k); 4-wk avg **~192k** (202+191+181+193 ÷ 4; FRED, DOL rel. Dec 10) | NEUTRAL | No deterioration — the fastest signal tempers the payrolls CUT. The 57-year-low week is gone, but 192k is nowhere near the 300k tripwire. |
| Job openings (JTSJOL, BLS) | HIKE if 3-mo change positive | **7,739k**, Oct (Jul 7,335k → +404k; BLS USDL-26-1744, Dec 1). No new print. | **HIKE** | Demand has not rolled over; rules out the "labor is cracking" case on the demand side. |
| Real GDP (GDPC1, BEA) | HIKE if > 2.5% ann. | Q3 **+4.3%** annualized, 2nd estimate (BEA rel. Nov 25). No new print. | **HIKE** | Above-trend growth removes the "restraint is biting" objection. |
| Housing starts (HOUST, Census) | CUT if −5% over 3 mo | **1,309k**, Oct; −4.4% Jul→Oct. No new print. | NEUTRAL | Rate-sensitive sector soft but not firing CUT. |
| High-yield OAS (BAMLH0A0HYM2) | CUT if > 5.00% | **3.76%** (Dec 10), up from 3.48% Dec 3 — **+28bp in a week**, back to the Nov 12 level (3.77%) | NEUTRAL | No stress yet, but this is the watch item: 24bp from the 4.00% boundary and widening into the hike. A break above 4.00% changes the credit read. |
| FOMC vote & guidance | HIKE if dissents favor tightening / hawkish language | **Dec 9: 12-0 hike to 4.00–4.25%**; SEP median 4.6% end-2027 (two more hikes; 9 members project two, 8 project three) | **HIKE** | The Committee stated its lean unanimously — the October 10–2 split is gone. The SEP is the guidance for January: two more hikes is the median path. |

### Market pricing vs indicators — January is the decision now

- **Kalshi, Jan 27 (secondhand, timestamped; readings conflict):** 25bp hike **66%** (kalshiview snapshot Dec 11, 16:01 UTC; −8pts in 24h) vs **70%** (Kalshi news, Dec 9–10) vs **71%** (investin.news, Dec 11, 20:50 UTC) vs **73.5–75%** (predictionmarketspicks / kalshi.com page, Dec 11, 3:30 PM ET). Total hike any size ~68–78%; hold ~24–34%. Carry the range **66–75%**, not a point — the venue moved 8–9pts in a day and the reads disagree by timestamp.
- **FedWatch (secondhand):** 74.6% Jan 25bp (upstox citing CME) vs J.P. Morgan's "traders pricing 67%." Same 67–75% range.
- **March:** Kalshi 25bp 61%; expected rate 4.44% after March (kalshi.com).
- **Disagreement named:** futures-implied Jan 25bp is **20%** (predictionmarketspicks) against prediction markets' 73.5% — a 53.5pp cross-venue gap, far wider than December's ~2pp agreement. The futures construction differs from the prediction-market contracts, so this is a methodology gap to watch, not yet a tradable signal — but it is the largest venue disagreement on the path since the desk started tracking it.
- **Nov CPI (BLS, Dec 10 — after the decision, moves January):** headline −0.1% m/m, +3.7% y/y (in line); core +0.2% m/m, **+2.9% y/y, up from 2.6% in September** — highest since May; core running ~3.6% annualized over 3 months (WSJ). Supports the hike path; does not change the PCE anchor (PCE is the decision variable).

Markets and indicators agree on direction for January (another 25bp) and the indicator tally is unchanged at 4/1/5. The disagreement is inside the indicator set, as before: payrolls CUT dissents from PCE HIKE and JOLTS HIKE, claims NEUTRAL sides against the payrolls CUT, and HY OAS widening is the first credit crack to watch.

### Verdict

- **Thesis:** The Dec 9 25bp hike is delivered and unanimous; the same 4/1/5 tally now points to a second 25bp hike on Jan 27. The SEP's two-more-hikes median is the Committee telling the market the path, and prediction markets price January 25bp at 66–75%.
- **Evidence:** 12-0 vote; EFFR 3.89% → 4.14% on Dec 10; core PCE still fires both tripwires (+3.26% y/y, +0.29% m/m); JOLTS at a 2-year high; Nov core CPI accelerating to 2.9% y/y; claims 4-wk avg ~192k with no deterioration.
- **What would change it:** Dec 18 Michigan final at 3.6%+ (restores the HIKE read — strengthens the case, not weakens it); claims 4-wk avg above 300k (nowhere near, at ~192k); November PCE (late Dec) or December payrolls/CPI (before Jan 27) coming in soft enough to break the PCE anchor; HY OAS above 4.00% (now 3.76% and widening); a named speaker arguing for a pause — the blackout lifts after the decision, so speakers can now walk January back.

### Graham lens

10Y 5.08% (Dec 3) → **4.93%** (Dec 10). At assumed perpetual growth g = 3.00%, the Gordon multiple 1 ÷ (r − g) rises 48.08x → **51.81x, +7.8%** — arithmetic, not opinion. The margin of safety is slightly wider than Dec 3 on the bond side: the same earnings stream reprices higher at the lower discount rate. Duration ≈ 8 puts the −15bp move at about +1.2% on a 10-year position. Yahoo ^TNX intraday Dec 11 ~4.88% — the drift lower continues into today (intraday, not a close). The defensive read stands: the bond side pays ~4.9% on a contractual claim, so equity risk must still be compensated from price.

### Sources

Module pull: `rates_desk.rates_environment()`, REAL_FRED_RATES, as_of 2026-12-11, latest obs Dec 10. Cross-checks this session: FRED direct CSV (DFF, DGS2, DGS10, SOFR, EFFR, ICSA, BAMLH0A0HYM2, T5YIE, T10YIE); Yahoo v8 chart ^TNX/^IRX (UA only). FOMC outcome: Fed statement as quoted by Advisor Perspectives / J.P. Morgan / SEB / Fox Business, Dec 9–10. January pricing: kalshi.com, news.kalshi.com, kalshiview.com, predictionmarketspicks.com, investin.news, upstox.com (all secondhand, timestamped above). Nov CPI: BLS via Morningstar / CoinDesk / WSJ, Dec 10. Baseline reads carried from `desk7-core-indicators.md` (Dec 6 update) where no new print exists — flagged as such per line.

---

## Run notes

- All seven desks reported; no desk FAILED. IV inputs file `nightly/2026-12-10-iv-inputs.json` as_of 2026-12-10T21:58:35−07:00, ~15.5h old at run start — within the 26h guard, levels labeled STALE (yesterday's post-close).
- Corrections carried in this package: (1) IV window contaminant is Nov 23, not Nov 5 — the "clean read Dec 3/4" expectation is void; clean windows ~Dec 22 pull. (2) NVDA dividend anchor corrected $0.01 → $0.25/qtr (May 2026 raise). (3) AAPL dividend anchor corrected $0.26 → $0.27/qtr (Apr 2026 raise).
- Quant ledger appended: rows #601–#617 (`quant-lab-ledger.md`, now 616 rows).
- Government-data watch: the CR funds the federal government through today, Dec 11. EIA (Dec 9) and WASDE (Dec 10) published on time; whether a funding extension passes before Dec 12 determines whether next week's releases stay on schedule.
