# Hedge-Desk Daily Research — 2026-12-24

Research and input only. Paper-only. Value-investor lens: mispricings, intrinsic-value gaps, margin of safety; no risk-seeking framing, no trade authorization, no Risk of Ruin estimate. Watchlist: SPY, QQQ, AAPL, MSFT, NVDA, TSLA. Labels: FACT / INFERENCE / SPECULATION / UNVERIFIED. Christmas Eve: Nasdaq equities/options early close 13:00 ET Dec 24, closed Dec 25 (FACT, Nasdaq Trader Alert #2026-79); the 13:30 PT run is post-close, so spots are Dec 24 closing prints.

## Synthesis — decision-relevant items

1. **FACT: No binary event in-window, and no verified premium setup.** No watchlist earnings Dec 24–Jan 7 and no declared ex-dividend in the next 4 weeks. Anchor IV (Jan 22, 2027, 29 DTE) fell on all six names and sits below trailing RV20 on all six; IV rank is UNVERIFIED (no free IV history). INFERENCE: nothing to underwrite or avoid on events this week; the rich-looking Feb 19 single-name tenor is rich because it contains the Jan 27–28 earnings cluster (MSFT/TSLA/AAPL) — premium into that tenor is premium into a binary = avoid.
2. **FACT: Desk 7 unchanged 4 HIKE / 2 CUT / 4 NEUTRAL; Jan 27 25bp hike priced ~85–86% exactly-25bp** (Kalshi mids normalized 85.4%, FedWatch 86.1% secondhand). INFERENCE: market support is narrower than the price implies — core PCE +3.41% y/y, 12–0 vote/SEP, and claims at lows vs payrolls 3-mo +47k and housing −7.0% CUT legs. A soft December payrolls print is the unpriced tail. 10Y 5.02% (Dec 22 vintage) keeps margin of safety thin; it must come from price.
3. **INFERENCE: Prompt-tight, headline-calm futures.** Brent Feb-27 $90.80 (+0.17% same-contract) with Feb–Mar backwardation widening $2.20 → $2.58 on a day of fresh Oman vessel strikes, while ES/NQ rose and VIX fell to 14.82. The curve prices logistics scarcity; equities price no immediate escalation. Brent at that level/spread is an inflation input for Desk 7, not relief. Gas/grains soft on mild weather/supply.
4. **FACT: Funding watch, not stress.** SOFR−EFFR widened +3bp → +5bp (Dec 23) into year-end; 2s10s +17bp (Dec 22). What would change it: SOFR−EFFR ≥ +10bp or OBFR above EFFR over the Dec 31 turn.
5. **FACT: Quiet quant sweep.** 4 new candidates #687–#690 appended to the ledger, all WATCH, none TEST/INTEGRATE. Top: queue-position estimation (#687, 62) and distance-to-drift trigger calibration (#688, 57) — the latter is a template for Desk 7 gauges. Parity: nothing material new; SPY's undeclared potential Dec 31 excise distribution is a small unknown in Dec 31 SPY parity (cross-desk).

Contradictions resolved: equity calm vs Brent backwardation are different claims (immediate escalation vs prompt physical tightness) and can both hold. IV below RV everywhere proves realized was violent (jump regime still in window; SPY/NVDA/TSLA WINDOW-CONTINGENT), not that IV is cheap. Earnings-date estimates disagree across calendars (AAPL Jan 28 vs Feb 4; NVDA Feb 24 vs Feb 17) but every variant is ≥3 weeks beyond Jan 7, so the in-window verdict is estimate-independent.

---

## 1. Earnings Event Desk

**Thesis (FACT): No watchlist earnings Dec 24, 2026 – Jan 7, 2027; unchanged from Dec 23 on a fresh pull.** SPY/QQQ are ETFs. Single names next report an estimated 34–62 days out. No release in-window, so no teardown applies.

| Symbol | In window? | Next est. date | Timing | Consensus EPS / Revenue (Yahoo) | Spot Dec 24 close |
|---|---|---|---|---|---|
| SPY / QQQ | No — ETFs | — | — | — | — |
| MSFT | No | Wed 2027-01-27 | After close (est.) | $4.85 / $96.67B | $466.63 |
| TSLA | No | Wed 2027-01-27 | After close (est.) | $0.50 / $29.13B | $393.52 |
| AAPL | No | Thu 2027-01-28 | After close (est.) | $2.92 / $156.58B | $345.67 |
| NVDA | No | Wed 2027-02-24 | After close (est.) | $2.87 / $130.45B | $141.83 |

- FACT: Yahoo `quoteSummary` calendarEvents/earningsTrend/price (cookie+crumb), pulled 2026-12-24T21:27Z. All dates `isEarningsDateEstimate: true`, none company-confirmed. Ranges: AAPL EPS $2.84–$3.18, rev $155.08–$158.13B; MSFT $4.78–$4.97, $95.58–$97.87B; TSLA $0.36–$0.88, $26.68–$32.68B; NVDA $2.54–$3.11, $116.67–$138.00B. NVDA revenue consensus moved $130.27B → $130.45B (+0.14%) vs Dec 23; all else identical. NVDA dispersion widest (~16% of mean).
- FACT (corroboration with disagreements): calendars agree MSFT/TSLA Jan 27, AAPL Jan 28 (fin-node, Synoptic); MarketBeat/WallStreetZen/GoBull put AAPL Feb 4; one calendar MSFT/TSLA Jan 26 / AAPL Jan 27. NVDA Feb 24 corroborated (Zacks, MarketBeat, TipRanks); Seeking Alpha alone Feb 17. After-close timing is INFERENCE from past slots.
- FACT (source failure): Nasdaq earnings-calendar API timed out (HTTP 000/15s), same as Dec 23 — Nasdaq leg UNVERIFIED; Yahoo + web calendars used.
- Implied expected move: NOT APPLICABLE in-window; UNVERIFIED for Jan/Feb (5–9-week straddle prices tenor vol, not the jump — basis mismatch). Historical avg earnings-day move: UNVERIFIED this run.
- INFERENCE: planning item only — do intrinsic-value work before the Jan 27–28 cluster; premium into expiries covering it (or late-Feb NVDA) is into a binary = avoid.
- What would change it: confirmed date pulled into window or unscheduled 8-K/pre-announcement — neither observed.

Sources: Yahoo query2 `v10/finance/quoteSummary/{AAPL,MSFT,NVDA,TSLA}` 2026-12-24T21:27Z; https://m.nasdaqtrader.com/TraderNews.aspx?id=ETA2026-79 ; https://www.fin-node.net/finance/earnings ; https://www.marketbeat.com/compare-stocks/?Symbols=NASDAQ:AAPL,NASDAQ:MSFT,NASDAQ:TSLA ; https://seekingalpha.com/symbol/NVDA/earnings

## 2. Dividend Opportunity Desk

**FACT: No declared regular ex-dividend for any watchlist name Dec 24, 2026 – Jan 21, 2027.** Only in-window items: SPY potential (undeclared) excise ex Dec 31, 2026; QQQ pay Jan 11, 2027. No change vs Dec 23 except NVDA Dec 23 pay now past. Nasdaq dividends API timed out empty (25s) — UNVERIFIED via Nasdaq; Yahoo actions + issuer sources used. Prices Yahoo v8, Dec 24 early close.

| Symbol | Next declared ex | Amount | Pay | Yield (basis) |
|---|---|---|---|---|
| SPY | None declared; last ex Dec 18, 2026; potential excise ex Dec 31, 2026 amount UNVERIFIED | $2.33653 last | Jan 29, 2027 | 1.07% TTM ($7.93/$740.23) |
| QQQ | None declared; last ex Dec 21, 2026 | $1.18121 last | Jan 11, 2027 | 0.51% TTM ($3.48/$680.84) |
| AAPL | Not declared; last ex Nov 12, 2026 | $0.27 | Nov 16, 2026 last | 0.31% forward ($1.08/$345.67) |
| MSFT | Feb 18, 2027 declared (outside window) | $0.98 | Mar 11, 2027 | 0.84% forward ($3.92/$466.63) |
| NVDA | Not declared; last ex Dec 2, 2026 | $0.25 | Dec 23, 2026 last | 0.71% forward ($1.00/$141.83) |
| TSLA | None — no dividend | $0 | — | 0.00% |

- FACT: SPY Dec distribution +23.7% vs Sep ($1.889), QQQ +57.3% vs Sep ($0.751) — INFERENCE: seasonal December ETF bulges, not raises; annualizing overstates run rate. SSGA schedule lists potential excise ex/record Dec 31, 2026, payable Jan 29, 2027, no amount — UNVERIFIED whether paid. Cross-desk: Dec 31 SPY parity carries this unknown.
- FACT: MSFT declared $0.98 Dec 2, 2026, same as Sep 2026 raise ($0.91 → $0.98, +7.7%); 24 consecutive annual increases per `dividend-count-standard.md`; Dec 2 is not a 25th increase. AAPL 2026 increase $0.26 → $0.27 (+3.8%); February next declaration is SPECULATION from cadence. NVDA $0.25/qtr since Jun 2026 ex (from $0.01 May 2026). No cuts, no declared specials.
- Verdict: nothing dividend-actionable in 4 weeks; 0.31–1.07% yields add no margin of safety at Dec 24 prices. What would change it: nonzero SPY excise declaration; any in-window declaration/cut/special.

Sources (Dec 24, 2026): Yahoo v8 chart `events=div`; https://news.microsoft.com/source/2026/12/02/microsoft-announces-quarterly-dividend-30/ ; https://investor.apple.com/dividend-history/default.aspx ; https://www.ssga.com/library-content/products/fund-data/etfs/us/distribution/SPDR_Dividend_Distribution_Schedule.pdf ; https://stockanalysis.com/etf/spy/dividend/ ; https://stockanalysis.com/etf/qqq/dividend/

## 3. Overnight Premium Desk (IV)

**Freshness guard (FACT):** `nightly/2026-12-23-iv-inputs.json`, `as_of` 2026-12-23T14:54:30-07:00 (13:54 PT Dec 23), age ~23.6h at Dec 24 13:30 PT — PASS inside 26h. But `atm_iv` null for all six (Dec 23 expiry already expired at pull; expiry-day guard failed closed, named in file) and realized window ends Dec 21. IV levels below are a labeled live Yahoo pull 2026-12-24T21:27Z at Dec 24 early-close marks — yesterday's IV is not presented as today's.

**Stale-jump screen (FACT, file):** max-single-day variance share SPY 31.6% WINDOW-CONTINGENT, NVDA 32.8% WINDOW-CONTINGENT, TSLA 48.9% WINDOW-CONTINGENT; QQQ 27.9%, AAPL 27.9%, MSFT 14.8% not contingent. Live RV recompute reproduces the same set — no clean IV-vs-realized verdict for SPY/NVDA/TSLA. IV rank UNVERIFIED all six (no free IV history).

| Sym | Spot Dec 24 | Dec 28 (4 DTE) | Dec 31 (7 DTE) | Jan 22, 2027 (29 DTE) anchor | Feb 19, 2027 (57 DTE) |
|---|---|---|---|---|---|
| SPY | 740.23 (+0.79%) | 5.1% | 8.9% | 11.7% | 13.7% |
| QQQ | 680.84 (+0.53%) | 7.4% | 13.0% | 16.8% | 19.6% |
| AAPL | 345.67 (+0.95%) | 9.5% | 15.3% | 20.0% | 25.5% |
| MSFT | 466.63 (+1.40%) | 13.4% | 24.0% | 26.5% | 35.2% |
| NVDA | 141.83 (+0.72%) | 23.1% | 37.0% | 45.7% | 47.3% |
| TSLA | 393.52 (−0.13%) | 17.3% | 27.8% | 35.0% | 41.6% |

Basis: all magnitudes anchored at common Jan 22, 2027 (29 DTE). Dec 28 tenor spans holiday+weekend (one session in 4 calendar days) — annualized front IV is a calendar artifact; levels published labeled, no gap/slope drawn. Straddle check at anchor (FACT): straddle-mid implied IV vs vendor mean within 0.3pp all six (SPY 11.8/11.7, QQQ 17.0/16.8, AAPL 19.8/20.0, MSFT 26.2/26.5, NVDA 45.7/45.7, TSLA 35.3/35.0) — anchor validated. Parity sanity: C−P exceeds S−K by +0.3 to +1.6 all six, consistent with forward carry; no violation.

| Sym | Anchor IV | RV20 live (Nov 25–Dec 24) | Ex-max-day RV | Max-day share | Read |
|---|---|---|---|---|---|
| SPY | 11.7% | 21.0% | 18.0% | 31.4% | IV < RV — WINDOW-CONTINGENT |
| QQQ | 16.8% | 29.2% | 25.8% | 28.4% | IV < RV |
| AAPL | 20.0% | 21.0% | 18.3% | 28.9% | IV < RV; only IV > ex-jump RV |
| MSFT | 26.5% | 38.2% | 36.5% | 14.8% | IV < RV |
| NVDA | 45.7% | 69.5% | 56.5% | 33.8% | IV < RV — WINDOW-CONTINGENT |
| TSLA | 35.0% | 56.7% | 39.7% | 49.2% | IV < RV — WINDOW-CONTINGENT |

- FACT: anchor IV fell all six vs Dec 23 Jan 22 read (−0.9 to −1.8pp, partly 30→29 DTE roll) while five of six spots rose. INFERENCE: holiday vol bleed, not event bid; front IV is not "cheap vol."
- FACT: no earnings inside Jan 22 anchor (MSFT/TSLA Jan 27, AAPL Jan 28, NVDA Feb 24 est.). INFERENCE: Feb 19 step-up MSFT/TSLA/AAPL is the earnings binary in that tenor = avoid premium there. NVDA Feb 19 precedes its Feb 24 print by 5 days.
- Verdict: no verified elevated-IV premium setup. What would change it: real IV-history series; front vol staying elevated Dec 28–31 full sessions; jump day rolling out mid-January with anchor IV still above cleaned RV (AAPL closest watch); confirmed earnings moving inside a priced tenor.

Sources: Yahoo v7 options + v8 chart + v10 quoteSummary (cookie+crumb) 2026-12-24T21:27Z, https://query1.finance.yahoo.com/v7/finance/options/{SPY,QQQ,AAPL,MSFT,NVDA,TSLA} ; `nightly/2026-12-23-iv-inputs.json` as_of above; Dec 23 package §3.

## 4. Open Quant/AI Model Lab

Sweep as of Dec 24 ~13:27 PT: arXiv Dec 23 q-fin + Dec 22 misses, SSRN earnings-drift/dividend, purged walk-forward, free options-API. Deduped vs ledger. FACT: no new earnings-drift, dividend-forecasting, purged-CV, or free-API candidate. Scores via `hedge_desk.research_intelligence.assess_source` (read-only, ran clean); all reproducible=False, LICENSE_REVIEW_REQUIRED. Appended #687–#690 + run-log line to `quant-lab-ledger.md`, verified on disk.

| # | Candidate | Score / Disp. | Read |
|---|---|---|---|
| 687 | Firoozye/Treleaven, Online Queue-Position Estimation from L2 Books Using L3 Supervision, arXiv:2612.36065v1, Dec 22 — https://arxiv.org/abs/2612.36065v1 | 62 WATCH (run top) | FACT (abstract): median queue-position error 6.57% → 2.98%, Brier 0.0550, 71 US equities + CME ES; cancel-size matching drives gain (source-reported, UNVERIFIED). INFERENCE: fixed queue-fraction heuristics overstate passive-fill quality; desk is paper/daily-bar, so WATCH not TEST. |
| 688 | Karasan/Weber, Distance to Drift for Financial Boundary Monitoring, arXiv:2612.39067v1, Dec 23 — https://arxiv.org/abs/2612.39067v1 | 57 WATCH | FACT (abstract): adaptive boundaries crossed 0.85–1.19× target vs up to 3× normal-based, 150 series (UNVERIFIED). INFERENCE: template for Desk 7 gauges — calibrated crossing probability, not raw proximity. |
| 689 | Ma et al., SHARP: Structured Hierarchical Agentic Reasoning for Corporate Bond Pricing, arXiv:2612.37911v1, Dec 22 — https://arxiv.org/abs/2612.37911v1 | 48 WATCH | FACT (abstract): multi-agent LLM pricer, TRACE Feb–May 2026 stated post-cutoff; effect sizes UNVERIFIED. INFERENCE: transferable part is evaluation hygiene, not bond pricing; deterministic math outranks LLM output. |
| 690 | Di Paolo/Muñoz González/Pinasco, Loss-Versus-Rebalancing for Proprietary AMMs, arXiv:2612.39489v1, Dec 23 — https://arxiv.org/abs/2612.39489v1 | 47 WATCH | FACT (abstract): LVR theory, crypto venue (UNVERIFIED beyond abstract). INFERENCE: only transfer is strangle-pricing stale-quote adverse selection; no watchlist application today. |

Verdict: quiet holiday sweep; #687/#688 have desk leverage, both WATCH pending code. What would change it: code/data release (rescore reproducible=True lifts #687 toward TEST) or full-paper effect sizes for #689.

## 5. Weather/War/Logistics Futures Event Desk

Thesis (INFERENCE): prompt-tight, headline-calm — Brent front rose slightly and backwardation widened despite two more vessel strikes off Oman, while WTI eased, gas fell on mild weather, grains slipped, equity futures rose, VIX down. Delta vs Dec 23 (same-contract): Brent Feb +$0.15 (+0.17%), WTI Feb −$0.36 (−0.44%), Brent Feb–Mar $2.20 → $2.58, Brent–WTI Feb $9.36 → $9.87. Basis trap: continuous prints ~$87–88 are Mar Brent, not Feb.

Yahoo v8 named contracts, Dec 24 ~21:25 UTC, % recomputed same-contract Dec 24 vs Dec 23 close:

| Contract | Dec 24 | Dec 23 | Change |
|---|---:|---:|---:|
| WTI Feb-27 (CLG27) | $80.93 | $81.29 | −0.44% |
| WTI Mar-27 (CLH27) | $80.03 | $80.45 | −0.52% |
| Brent Feb-27 (BZG27) | $90.80 | $90.65 | +0.17% |
| Brent Mar-27 (BZH27) | $88.22 | $88.45 | −0.26% |
| NatGas Jan-27 (NGF27) | $3.444 | $3.543 | −2.79% |
| NatGas Feb-27 (NGG27) | $3.125 | $3.181 | −1.76% |
| NatGas Mar-27 (NGH27) | $2.336 | $2.370 | −1.43% |
| Gold Feb-27 (GCG27) | $3,646.70 | $3,618.60 | +0.78% |
| Silver Mar-27 (SIH27) | $42.753 | $41.807 | +2.26% |
| Copper Mar-27 (HGH27) | $5.5135 | $5.4715 | +0.77% |
| ES Mar-27 / NQ Mar-27 | 7,494.25 / 28,272.50 | 7,441.50 / 28,142.50 | +0.71% / +0.46% |
| Wheat / Corn Mar-27 | 550.25¢ / 445.75¢ | 553.25¢ / 447.00¢ | −0.54% / −0.28% |
| Soy Jan-27 / Mar-27 | $12.79 / $12.765 | $12.8475 / $12.8425 | −0.45% / −0.60% |
| VIX / DXY | 14.82 / 106.064 | 15.68 / 106.37 | −5.48% / −0.29% |

- FACT curve: WTI Feb–Mar backwardation $0.90 (was $0.84); Brent $2.58 (was $2.20); NatGas Jan–Mar $1.108 winter premium intact. INFERENCE: no supply normalization (that would collapse front spreads toward contango).
- FACT (UKMTO via Reuters Dec 24): two incidents off Oman — anchored tanker 22nm north of Sohar struck, multiple casualties; off Shinas projectile hit tug attached to tanker, crew safe. Casualty hull attribution UNVERIFIED; Houthi Saudi-site claims damage UNVERIFIED.
- FACT (conflicting flow claims): Trump late Dec 23 said more oil moving through Hormuz than pre-war; Goldman ~10M b/d week to Dec 14 vs ~20M norm, Kpler ~11.7M b/d past month, Windward 14 transits Dec 23 vs ~88/day norm (single-source). Flow level UNVERIFIED to primary standard. INFERENCE: shuttle/STS + bypass routes can reconcile both.
- FACT EIA/USDA: no new release Dec 24 — holiday-advanced to Dec 23 (federal offices closed Dec 24; holiday shift, not blackout). Dec 23 prints stand (crude +0.828M bbl to 423.3M; gas −101 Bcf to 3,655 Bcf; corn sales 2.038M t, soy 421.6k t, wheat 458.8k t). Next EIA gas date UNVERIFIED (calendars conflict). Appropriations beyond Dec 11 CR: UNVERIFIED, not asserted.
- FACT weather/gas: northern US warmer than normal Dec 26–Jan 7, light demand; Jan gas −2.8% to $3.444, storage +227 Bcf vs 5-yr avg. Week-2 model split (GFS mild vs ECMWF cold) = SPECULATION-grade detail.
- FACT grains small/lower, no USDA flash sales Dec 24. FACT Ukraine 48-hour Christmas ceasefire reported holding Thu afternoon; no extension decision.
- Transmission (INFERENCE): modest tailwind to SPY/QQQ/AAPL/MSFT/NVDA discount/input assumptions, offset by gold/silver up and Brent backwardation. TSLA net UNVERIFIED. Nothing widens margin of safety by itself.
- What would change it: verified sustained Hormuz flow recovery, Brent Feb–Mar collapsing to contango, repeated EIA draws — vs strike disabling transfer capacity, Brent Feb re-taking Dec 22 close $93.90, or cold flip repricing Jan gas through Dec 22 close $3.579.

Sources: Yahoo v8 named-contract pull Dec 24; Reuters via https://live.euronext.com/en/financial-news/oil-slips-trump-eases-iran-fears-set-big-annual-gain ; https://gcaptain.com/two-tankers-attacked-off-oman-ukmto-says/ ; https://www.dtnpf.com/agriculture/web/ag/news/world-policy/article/2026/12/24/oil-ends-christmas-week-lower-amid ; https://www.wsj.com/finance/commodities-futures/u-s-natural-gas-futures-lower-on-weather-outlook-c7b94bd7 ; EIA WNGSR Dec 23 via eia.gov; USDA FAS Export Sales Dec 23; https://investinglive.com/commodities/hormuz-oil-flows-look-weak-but-gulf-exports-are-holding-up-goldman-sachs-data-shows/ ; https://www.cnn.com/2026/12/24/europe/ceasefire-ukraine-russia-hope-intl?cid=external-feeds_iluminar_meta

## 6. Box/Parity Observer

- FACT (nothing material new): no new index-methodology document affecting the watchlist and no new published parity-violation analysis Dec 17–24, 2026. Dec 21 S&P Growth/Value + Nasdaq-100 reconstitution items not repeated. Search as of Dec 24 ~13:26 PT.
- FACT/UNVERIFIED (process): FTSE Russell Oct 19, 2026 style consultation (sales-to-price in value score; growth/value split drift to 60/40) — primary doc states Dec 11 close, secondary says extended to Dec 22 (extension UNVERIFIED), no outcome found Dec 24. INFERENCE: channel is style-index flow (incl. MSFT Russell 1000 Value exposure), not parity; no rule in force.
- UNVERIFIED (box pricing, not a violation): secondary Dec 23 summary off rounded Boxtrades chart levels puts SPX box implied ~4.7% (3M), ~4.9% (6M), ~5.2% (1Y) vs Treasuries 4.46%/4.66%/4.75% (~24–45bp premium). No strikes/expiries/timestamps/widths — not executable evidence, no parity violation established. INFERENCE: consistent with Treasury convenience-yield/dealer balance-sheet wedge.
- What would change it: primary FTSE Russell decision; simultaneous executable four-leg box quotes outside no-arbitrage bounds after dividend/American-exercise adjustments — none observed.

Sources: https://research.ftserussell.com/products/index-notices/home/getmethodology/?id=2622268 ; https://www.lseg.com/en/insights/ftse-russell/a-targeted-approach-to-style-insights-from-the-december-2026-russell-reconstitution ; https://alphio.ai/blog/box-spread

## 7. Bonds & Rates Desk

Delta vs Dec 23 (FACT): tally unchanged 4 HIKE / 2 CUT / 4 NEUTRAL, no flips. No new core prints Dec 24. Breakevens/HY OAS and SOFR/EFFR/OBFR now Dec 23; Treasury yields still Dec 22 (FRED publication lag, labeled).
FOMC (FACT): Dec 9, 2026 hike 25bp to 4.00–4.25%, 12–0; Dec SEP median end-2027 4.6%. Next meeting Jan 26–27, 2027; next PCE Jan 28, 2027 — November PCE (Dec 23) is the last PCE before the January decision.

Rates — repo module `rates_desk.rates_environment()` this session, REAL_FRED_RATES, as_of 2026-12-24, fred-public-csv-http-200 (FACT):

| Series | Level | As-of |
|---|---|---|
| Fed funds effective (DFF) | 4.14% | Dec 22 |
| EFFR | 4.14% | Dec 23 |
| SOFR / OBFR | 4.19% / 4.13% | Dec 23 |
| Treasury 2Y (DGS2; ^FVX is 5Y, not used) | 4.85% | Dec 22 |
| Treasury 10Y (DGS10) | 5.02% | Dec 22 |
| 2s10s | +17bp UPWARD_SLOPING | Dec 22 (+16 Dec 21, +17 Dec 18, +14 Dec 9) |
| SOFR − EFFR | +5bp | Dec 23 (+3bp Dec 22) |

INFERENCE: long end flat on week, no new bear-steepening in published vintages; SOFR−EFFR widening into year-end is the funding move to watch, orderly so far.

Core indicators (triggers per `desk7-core-indicators.md`; FRED keyed pull this session):

| Indicator | Read (source, as-of) | Score | Broker POV |
|---|---|---|---|
| Core PCE (PCEPILFE) | Nov +3.41% y/y, +0.246% m/m; BEA Dec 23 | HIKE | Anchor hardened; keep higher-regime discount rate |
| Breakevens 5Y/10Y | 2.18% / 2.17% Dec 23 | NEUTRAL | Anchored; 10Y mostly real yield; tripwire >2.75% far |
| Michigan yr-ahead | Dec final 3.5% (U-M Dec 18; FRED MICH lags Nov 3.7%) | NEUTRAL | At, not above, >3.5% tripwire; Jan 8 prelim >3.5% restores HIKE |
| Payrolls 3-mo avg | +47k (Nov −6k, Oct +144k, Sep +3k) | CUT | Strongest anti-hike evidence; Dec payrolls highest-variance input |
| Claims 4-wk avg | 184.5k w/e Dec 19 | NEUTRAL | Contradicts payrolls stall; flip only >300k |
| JOLTS openings | 7,739k Oct (stale) | HIKE | Demand not rolled over; Nov JOLTS two-sided |
| Real GDP | Q3 +4.3% ann. | HIKE | Above-trend backdrop |
| Housing starts | Nov 1,191k, −7.0% Aug→Nov | CUT | Transmission working; argues pace, not lower anchor |
| HY OAS | 3.55% Dec 23 (peak 3.91% Dec 15) | NEUTRAL | No credit stress; watch >5.00% |
| FOMC vote/guidance | 12–0 hike Dec 9, SEP 4.6% end-2027 | HIKE | Committee lean stated, not walked back |

Market pricing Jan 27 (FACT, Kalshi direct `KXFEDDECISION-27JAN`, `_dollars`): lasts hike-25 $0.88, hold $0.13, hike->25 $0.02, cut-25 $0.01, cut->25 $0.01, sum $1.05 → normalized exactly-25bp 83.8%, any-hike 85.7%. Mids 0.875/0.125/0.015/0.005/0.005, sum 1.025 → exactly-25bp 85.4%, any-hike 86.8%. FedWatch 86.1% exactly-25bp (FXStreet Dec 24 secondhand). INFERENCE: venues agree within ~1pp same basis; disagreement is market ~85–86% vs tally 4/2/4.
Graham lens (FACT inputs): 10Y 5.02% → Gordon multiple at g=3.00% = 49.5x, unchanged. Earnings-yield vs bond-yield spread UNVERIFIED (no primary pull).
Verdict: 25bp hike Jan 27 base case, support narrower than price. What would change it: Dec payrolls crossing +50k/+150k 3-mo thresholds; claims >300k; Michigan Jan prelim >3.5% (5/2/3) or <~3.2%; Nov JOLTS −500k/3mo; HY OAS >5.00%; breakevens >2.75%; minutes/speaker framing pause; SOFR−EFFR ≥+10bp.
Named failure: FRED public CSV hung >3 min, killed; keyed helper used, no number rests on failed route.

Sources: repo module output this session; FRED keyed helper (T5YIE, T10YIE, BAMLH0A0HYM2, PCEPILFE, PAYEMS, ICSA, JTSJOL, HOUST, GDPC1, MICH) Dec 24 PT; Kalshi `api.elections.kalshi.com/trade-api/v2/markets?event_ticker=KXFEDDECISION-27JAN`; https://www.bea.gov/news/2026/personal-income-and-outlays-november-2026 ; http://www.sca.isr.umich.edu/ ; https://www.fxstreet.com/news/forex-today-us-dollar-softens-in-subdued-pre-christmas-trading-202612240654

---

All seven desks reported; none FAILED. Named source failures: Nasdaq earnings + dividends APIs timed out (UNVERIFIED legs, Yahoo/issuer fallback); IV-inputs file atm_iv null all six (expiry-day guard, live pull substituted and labeled); FRED public CSV hung (keyed helper substituted). Research only — no git/GitHub operations, no PRs, no code changes.
