# Hedge-desk daily research input — 2026-12-28 (Mon, 13:30 PT run)

Research/input only, paper-only. No trade authorization, no Risk of Ruin estimate. Watchlist: SPY, QQQ, AAPL, MSFT, NVDA, TSLA. Lens: value / margin of safety. Labels: FACT (source+as-of) / INFERENCE / SPECULATION / UNVERIFIED.

## Synthesis — decision-relevant items

1. **FACT/INFERENCE — Rates: January hike priced near-settled, indicator support narrower.** Desk 7 tally 4 HIKE / 2 CUT / 4 NEUTRAL (housing flipped to CUT; Michigan Dec final 3.5% stayed at, not above, tripwire), while Kalshi normalized exactly-25bp for Jan 27 is 87.2% and futures-implied 84.0%. Discount-rate anchor remains a 5%-handle 10Y (5.04% Dec 24); margin of safety must come from price, not hoped-for relief.
2. **FACT — No earnings binary and no ex-dividend in the near windows.** Next estimated earnings cluster Jan 27–28, 2027 (MSFT/TSLA Jan 27, AAPL Jan 28, all estimates, AMC inferred); NVDA est. Feb 24. No watchlist ex-div to Jan 25; only QQQ cash pay Jan 11 (ex Dec 21 already passed).
3. **INFERENCE — No clean rich-premium signal.** At the common 2027-01-15 anchor (18 DTE), IV < RV20 on all six, but SPY/QQQ/NVDA/TSLA are WINDOW-CONTINGENT (single day 32–55% of RV variance). Only MSFT is clean (IV 29.46% vs RV 39.16%) and AAPL near parity — both argue against, not for, premium-selling margin of safety. Feb tenor humps in AAPL/MSFT/TSLA are earnings event premium, not harvestable richness.
4. **FACT/INFERENCE — Futures price less event risk, not more; NVDA regulatory channel is the watch item.** Oil down ~1% despite Hormuz tanker attacks (claims partly UNVERIFIED), Feb natgas −12.2% same-contract on warm January forecast + storage surplus, grains down on China-demand fear/Brazil rain, ES −0.13% / NQ −0.24%. Chip-export bill reportedly caps China licensing / blocks Blackwell — effective date UNVERIFIED (Jan 1 vs Jan 2 reports); that, not grains, is the NVDA-relevant input.
5. **FACT — Nothing adoptable elsewhere.** Quant lab: 3 new WATCH (#702–704), best is a negative result disciplining option-feature vol claims. Parity: nothing material; SPX 23/5 calculation (eff. Dec 6) makes timestamp alignment matter for apparent residuals.

Contradictions resolved: Desk 1 and Desk 3 agree on estimated earnings dates and that none sit inside Jan 15 anchor. Desk 5 Brent/soybean percents withheld on basis conflicts rather than quoted. Desk 7 Kalshi direct API 429 — legs are secondhand, normalized, basis-separated; no any-hike cross-venue subtraction.

---

## Desk 1 — Earnings Event

**Question:** Any earnings 2026-12-28→2027-01-11, and priced vs history for next prints? **Answer: none in window.** FACT: Yahoo calendarEvents pull 2026-12-28 ~13:30 PT, all next dates estimates (`isEarningsDateEstimate=True`). Nasdaq earnings API timed out all window dates — UNVERIFIED source this run; EDGAR cadence cross-check below.

| Symbol | Next est. | Timing | Spot 12-28 | Earnings-only implied move* | Hist avg \|next-day\| last 8 (median) |
|---|---|---|---:|---:|---:|
| MSFT | 2027-01-27 | AMC inferred | 463.73 | ~5.9% | 6.28% (5.06%) |
| TSLA | 2027-01-27 | AMC inferred | 385.83 | ~5.8% | 5.42% (3.51%) |
| AAPL | 2027-01-28 | AMC inferred | 343.76 | ~3.0% | 2.53% (2.20%) |
| NVDA | 2027-02-24 | AMC inferred | 141.85 | ~5.3% rough UNVERIFIED precision | 4.32% (3.20%) |
| SPY/QQQ | — ETF | — | 738.64 / 678.67 | — | — |

\*INFERENCE basis: 0.798×√(T·(IV_post²−IV_pre²)), Jan-22 vs Jan-29 ATM IV, T=32/365; straddle-checked within quote width. Do not compare 32-day total straddle (MSFT 8.93%, TSLA 10.59%, AAPL 5.46%) to 1-day history — different horizons.
FACT: EDGAR 8-K Item 2.02 acceptance times last 3 prints each all after 16:00 ET (AAPL 20:30–21:30Z, MSFT ~20:04Z, NVDA 20:21–21:21Z, TSLA 20:35–20:41Z); AMC is inference from pattern. Means > medians on fat tails (MSFT +15.51% Jul 29 print; TSLA −14.52% Jul 22; AAPL −7.35% Jul 30; NVDA +8.74% Aug 26). Most recent next-day: AAPL −1.90% (Nov 2), MSFT −0.16% (Oct 28), NVDA −2.89% (Nov 17), TSLA −3.08% (Oct 21).
**Verdict:** No binary in window; Jan 27–28 cluster priced modestly above median, at/below mean (MSFT/TSLA), above both (AAPL). No obvious cheap-event mispricing 30d out. What would change: confirmed dates moving, Jan-22/29 term structure steepening near print (re-solve then), pre-announcement 8-Ks.
Sources: Yahoo quoteSummary calendarEvents + v7 options + v8 closes (query1.finance.yahoo.com, cookie+crumb, 2026-12-28); SEC EDGAR submissions API data.sec.gov; Nasdaq api.nasdaq.com timed out.

## Desk 2 — Dividend Opportunity

**Question:** Ex-div in next 4 weeks (to 2027-01-25), increases/cuts/specials? **Answer: none in window.** FACT MSFT declared next ex 2027-02-18; INFERENCE others won't insert off-cycle ex-date (quarterly cadence). No cuts/specials found in sources checked.

| Symbol | Ex in window | Most recent ex / amt | Next declared/expected | Flag |
|---|---|---|---|---|
| SPY | None | 2026-12-18 / $2.337 | undeclared ~Mar est UNVERIFIED; pays $2.3365 Jan 29 | variable distribution |
| QQQ | None | 2026-12-21 / $1.181 | undeclared ~Mar est; **pays $1.1812 Jan 11** | variable |
| AAPL | None | 2026-11-12 / $0.27 paid Nov 16 | undeclared ~Feb est | 2026 raise $0.26→$0.27 (+3.8%) May |
| MSFT | None | 2026-11-19 / $0.98 paid Dec 10 | **declared ex 2027-02-18 / $0.98, pay Mar 11** | 2026 raise $0.91→$0.98 (+7.7%) Sep 15; Dec held |
| NVDA | None | 2026-12-02 / $0.25 paid Dec 23 | undeclared ~Mar est | 2026 raise $0.01→$0.25 May 18 board |
| TSLA | None | none in 5y actions | none | non-payer |

FACT: MSFT 24 consecutive annual increases per dividend-count-standard.md (read this run); Dec 2 unchanged declaration does not increment. https://news.microsoft.com/source/2026/12/02/microsoft-announces-quarterly-dividend-30/ FACT AAPL via Nasdaq API live: https://api.nasdaq.com/api/quote/AAPL/dividends?assetclass=stocks (other Nasdaq symbols timed out — absence bounded). NVDA increase per 10-Q qtr ended Jul 26, 2026. INFERENCE yields at session spots: SPY ~1.07% TTM, QQQ ~0.51%, AAPL ~0.31%, MSFT ~0.85%, NVDA ~0.70% indicated — income garnish, not margin of safety. UNVERIFIED exact undeclared ex-dates.
**Verdict:** No dividend-capture question in window. What would change: January off-cycle declaration, TSLA initiation, cut/special. Sources: Yahoo v8 events=div live 2026-12-28; Nasdaq AAPL; Microsoft release; NVDA 10-Q.

## Desk 3 — Overnight Premium (IV)

**Freshness FACT:** latest file nightly/2026-12-27-iv-inputs.json as_of 2026-12-27T14:54:29-07:00, 23.6h old at research start — inside 26h guard, not STALE/MISSING. Its IVs were Dec 28 expiry (1 DTE) — not presented as today's. Levels below: labeled live Yahoo supplement 2026-12-28 13:27 PT cookie+crumb. RV20: 19 log returns, closes 2026-11-27→12-24, ×√252. Anchor common expiry 2027-01-15 (18 DTE); Dec 31 front level only, gap/slope withheld. IV rank UNVERIFIED (no free history).

| Symbol | Spot | Anchor ATM IV | Straddle-approx | RV20 | IV−RV pp | Max 1d var share | Label |
|---|---:|---:|---:|---:|---:|---:|---|
| SPY | 738.64 | 11.83% | 12.13% | 21.07% | −9.24 | 33.08% | WINDOW-CONTINGENT |
| QQQ | 678.67 | 17.02% | 17.37% | 28.68% | −11.66 | 31.69% | WINDOW-CONTINGENT |
| AAPL | 343.76 | 20.04% | 20.44% | 21.29% | −1.25 | 29.54% | clean, borderline |
| MSFT | 463.73 | 29.46% | 29.27% | 39.16% | −9.70 | 14.86% | clean |
| NVDA | 141.85 | 48.79% | 49.73% | 71.20% | −22.41 | 33.94% | WINDOW-CONTINGENT |
| TSLA | 385.83 | 37.27% | 37.92% | 55.11% | −17.84 | 55.06% | WINDOW-CONTINGENT |

FACT straddle check within 0.94pp all six; single-leg call−put IV gaps up to +3.84pp — use mean/straddle only, parity math outranks vendor leg. Term structure anchor→2027-02-19: SPY +1.66pp, QQQ +2.20, AAPL +5.60, MSFT +6.81, NVDA −0.75, TSLA +5.68. INFERENCE Feb humps = Jan 27–28 estimated earnings inside Feb tenor (avoid as harvestable); NVDA flat, earnings est after Feb 19. No earnings est inside Jan 15 anchor. NVDA Dec 31 ATM call crossed (bid 2.48/ask 2.43) — suspect front quote.
**Verdict:** No clean rich-premium signal; elevated absolute NVDA/TSLA unranked vs history. What would change: jump rolling out of RV window with IV then above clean RV; confirmed earnings inside anchor; verified IV history; MSFT/AAPL IV rising through clean RV.
Sources: nightly/2026-12-27-iv-inputs.json; https://query1.finance.yahoo.com/v7/finance/options/{symbol} live; quoteSummary calendarEvents.

## Desk 4 — Open Quant/AI Model Lab

Three new candidates, all WATCH, scored this session via hedge_desk.research_intelligence.assess_source (MONITOR_FOR_EVIDENCE). Dec 14–24 headlines already ledgered — deduped. No new dividend-forecasting candidate.

| # | Candidate | Score/Disp | Read |
|---|---|---|---|
| 702 | Wang DualForce-LSTM, SSRN 7802678, 19 Dec 2026 https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7802678 | 46 WATCH | FACT abstract: SPY 1-min causal LSTM, Brier 0.11980 holdout — source-reported UNVERIFIED, no code verified. Needs purged replication. |
| 703 | Djanga et al. Learning from Options (crypto), SSRN 7804099, 21 Dec https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7804099 | 48 WATCH | FACT abstract: option features raise RV forecast error +20% 1d/+12% 1wk, −22% 1mo; no robust gains — UNVERIFIED. INFERENCE useful negative prior; crypto basis ≠ SPY/QQQ. |
| 704 | Karmane deribit-crypto-options-daily HF, upd 2026-12-24 https://huggingface.co/datasets/Karmane/deribit-crypto-options-daily-2024-2026 | 61 WATCH | FACT card: 63,994 rows cc-by-4.0; survivorship tilt, expired absent, snapshot columns repeated. Methods fixture only. |

Ledger #702–704 appended to ~/workspace/hedge-desk-research/quant-lab-ledger.md, verified on disk. Legs checked: arXiv q-fin vol/options, PEAD, SSRN dividend/microstructure, purged-CV, HF datasets, Dec 27–28 freshness.
**Verdict:** Holiday literature adds no adoptable signal. What would change: #702 code + Brier replication vs HAR-20d purged (→TEST), clean-license equity-options equivalent of #704.

## Desk 5 — Weather/War/Logistics Futures Event

Yahoo v8 pull ~13:16 PT Dec 28; prior session Dec 24. Continuous tickers are vendor mappings; percents same-contract only.

| Contract | Level | Prior | Move |
|---|---:|---:|---:|
| WTI Feb27 CL=F | $80.19 | $80.93 | −0.91% |
| Brent BZ=F month UNVERIFIED | $88.18 | — | withheld (roll gap vs Feb $90.80) |
| Natgas Feb27 NG=F | $2.745 | $3.125 Feb settle | −12.2% (not −20.3% vs Jan spliced bar) |
| Gold Feb27 GC=F | $3,609.50 | $3,646.70 | −1.02% |
| Corn Mar27 ZC=F | 438.0¢ | 445.75¢ | −1.74% |
| Soy Mar27 ZS=F | 1,254.5¢ | conflicting | withheld |
| Wheat Mar27 ZW=F | 537.5¢ | 550.25¢ | −2.32% |
| ES Mar27 | 7,484.50 | 7,494.25 | −0.13% |
| NQ Mar27 | 28,205.50 | 28,272.50 | −0.24% |

FACT: tankers reported hit near Hormuz/Jubail Dec 25–27 (UKMTO-sourced); Houthi/Iranian claims UNVERIFIED. INFERENCE curve prices de-escalation/inventories over flow interruption; verified flow impact UNVERIFIED. FACT EIA crude wk ending Dec 18: +0.828 MMbbl to 423.3 vs expected draw; next WPSR Wed Dec 30 10:30 ET. FACT gas storage −101 Bcf to 3,655 (+6.6% vs 5y avg), record Dec production 115.81 Bcf/d, CPC warm into Jan 10; next storage Thu Dec 31. FACT Dec WASDE corn ending stocks 1.858 Bb; next WASDE Jan 12, 2027 12:00 ET (usda.gov schedule). Inspections wk Dec 24: corn 1.161 MMT, soy 1.513, wheat 0.225. FACT chip bill: Trump said Dec 27 will let Export Controls Modernization Act become law unsigned; reports cap China licensing 50% / block Blackwell; effective Jan 1 vs Jan 2 UNVERIFIED. INFERENCE NVDA direct exposure; grain selloff prices possible retaliation, no cancellation reported. FACT funding H.R.1520 signed Dec 12 through Mar 19, 2027 — no shutdown, releases on schedule.
**Verdict:** Futures price less event risk; nothing alone moves watchlist margin of safety except NVDA regulatory channel. What would change: verified Hormuz flow interruption / oil up through Dec 24 settlements, large Dec 30 draw, cold reversal, actual China cancellations, Jan 12 WASDE, chip licensing implementation.
Sources accessed Dec 28: wsj.com oil Dec 28; eia/usda schedules via reports; profarmer.com grains Dec 28; Yahoo v8 chart CL/BZ/NG/GC/ZC/ZS/ZW/ES/NQ=F. Full URLs in desk return; primary schedule https://www.usda.gov/about-usda/general-information/staff-offices/office-chief-economist/commodity-markets/wasde-report

## Desk 6 — Box/Parity Observer

FACT: No new parity-violation analysis or box methodology change in Dec 2026 sweep. Latest Cboe Quoted Spread Book FAQ upd Oct 2, 2026 (SPX designated boxes). https://cdn.cboe.com/resources/techspec/technical-specifications-cboe-titanium-cboe-quoted-spread-book-faq.pdf FACT: SPX/other S&P DJI indices to 23-hour 5-day calculation eff Dec 6, 2026. https://www.cboe.com/indices/notices/general-notices/derivative/2026/ INFERENCE timestamp alignment now critical vs options/futures/SPY/QQQ — nonsynchronous comparison can fake a residual. FACT Nasdaq-100 membership eff before Dec 21 open; no QQQ methodology change found. UNVERIFIED current box-implied financing vs SOFR/Treasury (no synchronized executable quotes pulled, light touch).
**Verdict:** Nothing material. What would change: primary methodology notice on settlement/exercise/calculation, or synchronized executable box inconsistent with fixed payoff after financing/fees. Queries checked Dec 28 listed in desk return (Cboe/CME/Nasdaq methodology, parity papers).

## Desk 7 — Bonds & Rates

Module pull this session: rates_desk.rates_environment() mode REAL_FRED_RATES as_of 2026-12-28, fred-public-csv-http-200. FACT.

| Series | Read | As-of |
|---|---:|---|
| DFF/EFFR | 4.14% | Dec 25 / Dec 24 |
| DGS2 2Y | 4.85% | Dec 24 |
| DGS10 10Y | 5.04% | Dec 24 |
| 2s10s | +19bp upward | Dec 24 (was +22bp Dec 3 — flattened 3bp; 10Y dipped 4.84% Dec 15 then +20bp) |
| SOFR / OBFR | 4.22% / 4.14% | Dec 24 |
| SOFR−EFFR | +8bp | Dec 24 (was +4bp Dec 3 — drifting wider, INFERENCE not yet stress) |

Core indicators, trigger rules per desk7-core-indicators.md, FRED keyed helper --limit=14 this session unless noted. **Tally 4 HIKE / 2 CUT / 4 NEUTRAL** (was 4/1/5 Dec 6).

| Indicator | Read | Score | Broker POV |
|---|---|---|---|
| Core PCE | Nov y/y +3.41%, m/m +0.246% | HIKE | Anchor fires, y/y widened from +3.26%; don't lower discount rate |
| Breakevens T5/T10 | 2.16% / 2.17% Dec 24 | NEUTRAL | Anchored; tripwire >2.75% |
| Michigan yr-ahead | Dec final 3.5% (Nov 3.7; FRED MICH lags, manual marker) | NEUTRAL at tripwire | Did not restore HIKE; ~133bp above 10Y breakeven |
| Payrolls 3mo | +47k (Nov −6, Oct +144, Sep +3) | CUT | Caps Jan at 25bp, hold arguable |
| Claims 4wk | 184.5k w/e Dec 19 | NEUTRAL | No layoff signal; flip >300k |
| JOLTS | Oct 7,739k, +404k/3mo | HIKE | Oldest print, least Jan weight |
| Real GDP | Q3 +4.25% ann recomputed | HIKE | Backdrop; Q4 adv after meeting |
| Housing starts | Nov 1,191k, −7.0%/3mo | CUT flipped | Transmission visible; path after Jan flattens |
| HY OAS | 3.53% Dec 24 | NEUTRAL | Mid-Dec 3.91% retraced; watch >5% |
| FOMC vote/guidance | Dec 9 +25bp to 4.00–4.25%, 12–0, IORB 4.15% | HIKE | Unanimity strongest signal; SEP median 4.6% end-2027 secondhand UNVERIFIED |

Market pricing Jan 27, 2027: direct Kalshi API HTTP 429 — hard stop; legs secondhand tracker Dec 28 12:30 ET, one price type (%): cut>25 0.5, cut25 0.5, hold 10.5, hike exactly25 88.5, hike>25 1.5; **sum 101.5**; normalized exactly-25 **87.2%**, any-hike **88.7%**, hold 10.3%, any-cut 1.0%. Futures-implied exactly-25 84.0%, hold 16.0% (sum 100 as printed, no tails; direct FedWatch UNVERIFIED). Exactly-25 venue gap 3.2pp; any-hike cross-venue subtraction not made (futures tail unpublished). Disagreement: market near-settled while tally weakened — pricing vote/PCE/dots, not labor/housing flow (INFERENCE).
Graham arithmetic: Gordon 1/(r−g) at 10Y 5.04%, g 3% = 49.02x vs 48.08x at Dec 3 5.08% — headwind eased ~2%, anchor still 5% handle.
**Verdict thesis:** Jan 25bp base case, support narrower than pricing. Evidence PCE/vote/JOLTS/GDP vs payrolls+housing CUT, Michigan at tripwire, claims/OAS calm. What would change: Dec payrolls 3mo <50k + claims toward 250k+, Nov JOLTS −500k/3mo, Dec core PCE m/m ≤0.15% y/y falling, Michigan Jan prelim Jan 8 >3.5% restoring HIKE, HY OAS >5% / SOFR−EFFR widening well beyond +8bp.
Sources: rates module FRED pull; FRED helper PCEPILFE/T5YIE/T10YIE/MICH/PAYEMS/ICSA/JTSJOL/GDPC1/HOUST/BAMLH0A0HYM2; federalreserve.gov Dec 9 statement; U-M sca.isr.umich.edu Dec final; Kalshi/futures secondhand tracker after 429.

---
All seven desks reported; none FAILED. Nasdaq calendar timeouts (Desks 1–2) and Kalshi 429 (Desk 7) are source limitations labeled above, with fallbacks used and labeled.
