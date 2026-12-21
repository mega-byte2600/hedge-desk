# Hedge-Desk Daily Research — 2026-12-21 (Mon, 13:30 PST run)

Watchlist: SPY, QQQ, AAPL, MSFT, NVDA, TSLA. Research/input only, paper-only. No trade authorization, no Risk of Ruin estimate. Lens: value / margin of safety. Labels: FACT / INFERENCE / SPECULATION / UNVERIFIED.

## Synthesis — decision-relevant items
1. **Rates (Desk 7):** Jan 26–27, 2027 25bp hike is base case, priced ~82–85% (Kalshi $0.85, FedWatch ~83.8%), but indicator tally weakened to **4 HIKE / 2 CUT / 4 NEUTRAL** — housing starts flipped to CUT. Anchor discount rate to 10Y **4.98%** (Dec 18), not Dec 3 peak 5.08%. Dec 23 core PCE is next decisive print.
2. **Premium (Desk 3):** No rich premium at 2027-01-15 (25 DTE) anchor — IV below trailing RV20 on all six; AAPL fair (−0.9pp, clean), MSFT cheap vs realized (−9.7pp, clean), SPY/QQQ/NVDA/TSLA WINDOW-CONTINGENT. Jan29 IV jump in MSFT/TSLA/AAPL is earnings premium — binary, avoid framing.
3. **Earnings/dividends (Desks 1–2):** No watchlist earnings 2026-12-21–2027-01-04; next cluster late Jan 2027 (estimated). Only QQQ ex-dividend in next 4 weeks (today, $1.18121); no cuts/specials declared.
4. **Futures (Desk 5):** Oil premium is geopolitical/headline, not verified physical shortage — Feb Brent $90.61 / WTI $81.67 settlements Dec 21 on shipping attacks, while EIA Dec 11 draw was trade-led and 2027 surplus narrative persists (exact surplus UNVERIFIED). Gas storage surplus caps NG.
5. **Quant/Parity (Desks 4, 6):** No TEST/INTEGRATE quant candidate; #672 PEAD-window truncation is measurement hygiene. No Dec 2026 parity violation; Nasdaq-100/S&P reconstitutions effective today are composition flows, not parity alpha.

Cross-desk contradiction resolved: Desk 3 Jan29 IV elevation vs Desk 1 "no earnings in 2 weeks" — consistent: Jan29 expiry contains late-Jan estimated prints, Jan15 anchor does not. Desk 5 oil strength vs Desk 7 anchored breakevens (2.13–2.14%) — market not pricing oil shock into long-run inflation yet; watch breakevens >2.75% tripwire.

---

## 1. Earnings Event desk
**Verdict FACT:** No SPY/QQQ/AAPL/MSFT/NVDA/TSLA earnings 2026-12-21 to 2027-01-04 (Yahoo live pull 2026-12-21 ~13:26 PST). SPY/QQQ empty calendarEvents (ETFs). Next estimated (`isEarningsDateEstimate:true`): MSFT Wed 2027-01-27 EPS $4.85/rev $96.67B; TSLA Wed 2027-01-27 $0.50/$29.09B; AAPL Thu 2027-01-28 $2.92/$156.58B; NVDA Wed 2027-02-24 $2.87/$130.27B. Timing after-close = INFERENCE (secondary; Yahoo no session). Options-implied/historical move UNVERIFIED — no in-window event, dates unconfirmed.
Cross-check disagreements named: AAPL Jan28 Yahoo vs Feb4 MarketBeat/WallStreetZen; MSFT Jan27 vs Jan26 TipRanks; TSLA Jan27 vs Feb3 TipRanks; NVDA Feb24 vs Feb17 Finviz/SeekingAlpha. Specific day UNVERIFIED; "nothing ≥3 weeks" FACT across sources. Nasdaq earnings API timed out/empty — source failure, not absence evidence.
INFERENCE: No earnings-crush distortion next 2 weeks; size implied/historical moves once late-Jan dates company-confirmed. What would change: 8-K/IR confirmation pulling a name into window.
Sources: Yahoo quoteSummary calendarEvents `https://query2.finance.yahoo.com/v10/finance/quoteSummary/{sym}?modules=calendarEvents,price` (cookie+crumb); https://www.fin-node.net/finance/earnings ; https://www.marketbeat.com/compare-stocks/?Symbols=NASDAQ:AAPL,NASDAQ:MSFT,NASDAQ:TSLA ; Nasdaq API attempted failed.

## 2. Dividend Opportunity desk
**FACT:** Only QQQ ex in 2026-12-21–2027-01-18: today 2026-12-21, $1.18121, declared Dec18, pay 2027-01-11, +57.2% vs Sep $0.75143 (Nasdaq API). SPY ex 2026-12-18 pre-window $2.33653 pay 2027-01-29 +23.7% vs Sep. AAPL last ex 2026-11-12 $0.27 flat (raise Apr2026 $0.26→$0.27). MSFT next ex 2027-02-18 $0.98 declared Dec2 flat, pay 2027-03-11; 24 consecutive annual increases per dividend-count-standard.md (Sep15 2026 $0.91→$0.98). NVDA ex 2026-12-02 $0.25 flat, pay 2026-12-23 in window; raise May2026 $0.01→$0.25. TSLA none. No cuts/specials FACT.
INFERENCE: QQQ/SPY Dec jumps are ETF distribution seasonality, not corporate raises; annualizing overstates yield (QQQ trailing ~$3.48, SPY ~$7.93). SPY possible Dec31 excise distribution UNVERIFIED (State Street schedule, amount/name unconfirmed).
Thesis: nothing changes intrinsic value; QQQ ex is ~0.17% mechanical adjustment. What would change: declared special/excise amount, off-cycle raise/cut.
Sources: Nasdaq `api.nasdaq.com/api/quote/{QQQ,MSFT,AAPL,NVDA,TSLA}/dividends`; Yahoo v8 chart events=div; https://www.marketbeat.com/stocks/NASDAQ/QQQ/dividend/ ; https://stockanalysis.com/etf/spy/dividend/ ; State Street SPDR schedule PDF.

## 3. Overnight Premium desk (IV)
Freshness FACT: latest `nightly/2026-12-20-iv-inputs.json` as_of 2026-12-20T14:54:31-07:00, ~23.6h at run — PASS <26h. Its IVs were Dec21 expiry (expired today), superseded by labeled live Yahoo pull ~13:27–13:35 PST Dec21. File stale-jump (2026-11-20→12-18): WINDOW-CONTINGENT SPY 39.0%, QQQ 40.2%, NVDA 66.6%, TSLA 33.0%; clean AAPL 26.4%, MSFT 14.7%.
Live anchor 2027-01-15 (25 DTE), ATM IV mean call/put, straddle σ agrees ≤0.4pp all six; RV20 recomputed thru Dec21 (window 2026-11-23→12-21):

| Sym | Spot | IV Dec24 | IV Dec31 | IV Jan15 | IV Jan29 | Straddle Jan15 | RV20 | IV−RV | Max-share | Label |
|---|---|---|---|---|---|---|---|---|---|---|
| SPY | 731.48 | 11.2% | 12.7% | 13.8% | 14.5% | 2.91% | 21.6% | −7.8pp | 31.6% | WINDOW-CONTINGENT |
| QQQ | 677.99 | 15.5% | 17.4% | 18.8% | 20.2% | 3.98% | 30.6% | −11.8 | 27.9% | WINDOW-CONTINGENT (file; roll clears) |
| AAPL | 342.01 | 19.0% | 19.1% | 21.2% | 24.5% | 4.44% | 22.1% | −0.9 | 27.9% | clean |
| MSFT | 458.76 | 25.7% | 26.5% | 29.4% | 37.9% | 6.13% | 39.1% | −9.7 | 14.8% | clean |
| NVDA | 141.44 | 43.7% | 44.5% | 47.9% | 48.0% | 10.09% | 71.4% | −23.4 | 32.8% | WINDOW-CONTINGENT |
| TSLA | 391.54 | 34.9% | 36.0% | 38.7% | 46.1% | 8.14% | 58.5% | −19.7 | 48.9% | WINDOW-CONTINGENT |

^VIX 17.01 Dec21 −2.19% FACT. IV rank UNVERIFIED (no free history).
FACT term contango Dec24→Jan15 all six, no front hump; Jan29 jumps MSFT +8.5pp, TSLA +7.4, AAPL +3.4, NVDA flat. INFERENCE Jan29 = earnings premium (MSFT/TSLA ~Jan27, AAPL ~Jan28 est.; NVDA Feb24 beyond). INFERENCE premium not rich vs realized, no short-premium margin of safety; contingent gaps overstate cheapness (NVDA +11.1% Dec17, TSLA −10.9% Dec7). SPECULATION RV falls mechanically as jumps age out.
What would change: IV > jump-cleaned RV, earnings moved into Jan15, VIX/term inversion.
Sources: Yahoo v7 options cookie+crumb, v8 chart, v10 calendarEvents, pulled 2026-12-21 ~13:30 PST; nightly file above.

## 4. Open Quant/AI Model Lab
No TEST/INTEGRATE; one measurement check. Deduped vs ledger; GitHub leg skipped per brief, code links NOT verified. Scored via `hedge_desk.research_intelligence.assess_source(ResearchSource(...))` this session; appended #672–#677 to `~/workspace/hedge-desk-research/quant-lab-ledger.md` (verified rows present).

| # | Candidate | Date | Score | Disposition |
|---|---|---|---|---|
| 672 | Bonaparte "Pricing the Next Surprise: Earnings Persistence and Post-earnings Drift Window" SSRN 7598198 | 2026-10-12 | 60 | WATCH |
| 673 | Thompson "Settlement Speed and PEAD: SEC T+1" SSRN 7490899 | 2026-09-21 | 57 | WATCH |
| 676 | Guerini Chebyshev stochastic vol arXiv:2612.29167 | 2026-12-17 | 54 | WATCH |
| 674 | Muralidharan Beyond DeepLOB arXiv:2612.31148 | 2026-12-18 | 51 | WATCH |
| 675 | Ma/Gao TREFIN arXiv:2612.29895 | 2026-12-18 | 48 | WATCH |
| 677 | Ojo/Adjei Dividend Behavior Emerging Markets OpenAlex W7136888856 | listed 2026-12-21, DOI 2023 conflict | 34 | ARCHIVE |

#672 FACT abstract: 475,690 announcements 1992–2025, controlling next surprise cuts drift coef 58%, pricing stops ~10d before next print — UNVERIFIED abstract-only. INFERENCE truncate PEAD ~10d before next print. #673 T+1 compressed 3d PEAD not 5–60d, split pre/post May2024. #676 wing-pricing numerics only, parity outranks. #674/#675 no watchlist mapping / no purged WF. #677 date provenance UNVERIFIED, no transfer.
What would change: code/data release, full reads confirming large-cap.
Sources: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7598198 ; ...7490899 ; https://arxiv.org/abs/2612.31148v1 ; https://arxiv.org/abs/2612.29895v1 ; http://pith.science/paper/2612.29167 ; https://openalex.org/W7136888856

## 5. Weather/War/Logistics Futures Event desk
INFERENCE verdict: geopolitical oil premium, not verified physical shortage; headline-inflation/discount-rate risk, not durable supply shock. Gas/grains looser.
Yahoo v8 continuous Dec18→Dec21 FACT: WTI CL=F $81.25→$81.77 +0.64%; Brent BZ=F $90.02→$88.69 −1.48% (basis warning: named Feb Brent settlement $90.61 +0.7%, Feb WTI $81.67 +1.2%, Jan WTI $81.94 — do not mix); NG $3.571→$3.484 −2.44%; corn 441.25→448.25¢ +1.59%; wheat +1.23%; soy +1.69%; RBOB +1.15%; HO +1.33%; gold −1.09%; copper +2.08%.
FACT tankers targeted off Iraq/Hormuz/Gulf of Oman, Houthi hit Jazan port Dec21. Flow numbers conflict (Kpler ~23M b/d early Dec vs IEA Hormuz 9.1M b/d Q3 vs 21.4M yr ago) — different definitions, UNVERIFIED reconciled. EIA week ending Dec11 (rel Dec16): crude ex-SPR −2.1M to 422.5M (~1% below 5yr avg), gasoline +3.1M, distillate +0.6M, utilization 96.9%, production 14.2M b/d, imports 5.5M, exports 4.3M, SPR −4.0M to 263.1M. INFERENCE draw trade-led. Next EIA Dec23. 2027 surplus 3.81M b/d / Brent $77 Q4'27 secondary UNVERIFIED primary not opened.
Gas FACT storage week ending Dec11 −55 Bcf to 3,756 Bcf, +219 Bcf/+6.2% vs 5yr avg; NG settled ~$3.499 −2% Dec21 milder weather; LNG feedgas ~19.9 Bcf/d mid-Dec. Next storage working date Dec23 noon ET UNVERIFIED conflict Dec24.
USDA Dec10 WASDE FACT corn ending stocks +100M bu to 1.858B (exports −100M), price $4.60; soy 300M $12.10; wheat 748M $6.10. Next WASDE Jan12 2027 noon ET (usda.gov). Export sales Dec4–10 soy 1.0265 MMT −55% w/w, corn 1.0205 +7%.
Logistics FACT secondary: Suez Asia-Europe capacity ~80% by late Jan, Bab el-Mandeb restricted; Panama Neopanamax draft 50→49ft Dec27.
What would change: verified multi-day export loss, demand-driven EIA draw, gas draw >> norm + cold, sustained export strength to Jan WASDE, Suez reversal.
Sources: https://ir.eia.gov/wpsr/overview.pdf ; https://www.rigzone.com/news/wire/oil_extends_gains_as_supply_risks_mount-21-dec-2026-185368-article/ ; https://www.barchart.com/story/news/9384439/crude-oil-prices-rise-amid-fresh-attacks-on-middle-east-shipping ; https://www.usda.gov/about-usda/general-information/staff-offices/office-chief-economist/commodity-markets/wasde-report ; Yahoo v8 chart.

## 6. Box/Parity Observer
Verdict: no published Dec2026 put-call/box parity violation requiring action; material item is index composition effective today. Parity C−P=S−PV(K), box=PV(width) outranks models.
FACT Nasdaq-100 reconstitution effective pre-open today (announced Dec11): add ANT,GM,HLT,KMB,MDLN; remove ALNY,CRWV,DXCM,MCHP,ODFL; first Dec test of May2026 methodology (secondary summaries). INFERENCE QQQ flow/composition, not parity. FACT S&P500 adds LNG,ROIV removes ARE,MOS effective today. S&P Growth/Value methodology revision effective Dec21 secondary-reported, primary UNVERIFIED; style indexes not SPY. Cboe SPX 23/5 calculation effective Dec6 (notice Nov30, indexed text; detail UNVERIFIED).
FACT no new Dec2026 parity-violation analysis found (search basis in agent return). Shin Aug2026: 2–3bp SPX/RUT funding basis rise crossing Dec31 — year-end box wedge is friction not alpha. Live box rate UNVERIFIED (secondary 4.75–4.82% mid-Dec, no synchronized chain pulled; delayed quotes fabricate violations).
What would change: synchronized executable quotes deviating > bid-ask+fees+dividend/borrow uncertainty; primary methodology contradicting secondary.
Sources: https://arxiv.org/html/2609.20224 ; https://www.cboe.com/indices/notices/general-notices/derivative/2026/ ; https://go.cboe.com/spx-box-spreads ; secondary reconstitution summaries cited by desk.

## 7. Bonds & Rates desk
Question: after Dec9 hike, does indicator set support another 25bp Jan26–27 2027, what discount anchor? INFERENCE: Jan 25bp base case ~82–85% priced, tally weakened **4 HIKE/2 CUT/4 NEUTRAL** (Dec6 4/1/5), housing flipped CUT. Anchor 10Y 4.98% Dec18.

Rates FACT module `rates_desk.rates_environment()` REAL_FRED_RATES as_of 2026-12-21, latest obs Dec18: DFF/EFFR 4.14%; DGS2 4.81% (Dec11 4.74, Dec3 4.86); DGS10 4.98% (4.88, 5.08); SOFR 4.18%; OBFR 4.13%; **2s10s +17bp** UPWARD, steepened +3bp w/w, −5bp vs Dec3; **SOFR−EFFR +4bp** unchanged, no funding stress.

| Indicator | Read | Score | Broker POV |
|---|---|---|---|
| Core PCE | Oct y/y +3.26%, m/m +0.29%, both tripwires; Nov due Dec23 | HIKE | Anchor holds, don't lower discount regime |
| Breakevens 5/10y | 2.13%/2.14% Dec18 | NEUTRAL | Anchored, no 50bp forcing; >2.75% tripwire |
| Michigan yr-ahead | Dec final 3.5% (Nov 3.7), at tripwire; FRED MICH lags Nov | NEUTRAL | No HIKE restoration; household/market gap narrowing |
| Payrolls 3mo | +47k (Nov −6k, Oct +144k, Sep +3k) | CUT | Caps Jan at 25bp; claims contradict deterioration |
| Claims 4wk | 187k | NEUTRAL | No layoff wave; >300k flips |
| JOLTS | Oct 7,739k, +404k/3mo | HIKE | Demand not rolled over |
| Real GDP | Q3 +4.3% ann. recomputed | HIKE | Above trend backdrop |
| Housing starts | Nov 1,191k, −7.0%/3mo (Aug 1,280k) | CUT flipped | Transmission biting; revision-prone, rebound ~1,280k un-flips |
| HY OAS | 3.65% Dec18 | NEUTRAL | No credit stress; >5% watch |
| FOMC vote/guidance | Dec9 +25bp to 4.00–4.25% 12–0; SEP end-2027 median 4.6% | HIKE | Dots: regime rises further 2027 |

Market vs indicators: Kalshi direct 2026-12-21 21:28 UTC KXFEDDECISION-27JAN hike25 last $0.85 bid/ask .84/.85, hold $0.16, >25 $0.01, cuts $0.01. FedWatch secondhand 83.8% hike. Agreement within 1–3pp, both up from ~56–66% Dec6. Disagreement named: market near-settled while tally weakened — pricing PCE+vote+dots, data dissent as size cap; little cushion if Dec23 PCE / Jan8 jobs soft, hold 16¢ is surprise landing.
Graham INFERENCE: Gordon 1/(r−g) g=3% at 4.98% =50.51x vs 48.08x at 5.08% (+5% mechanical); don't chase, SEP path rises, 10Y >5.08% erases. Earnings-yield spread UNVERIFIED.
Thesis Jan25bp to 4.25–4.50%, anchor at/above current. What would change: Nov core PCE Dec23 m/m ≤+0.15% y/y→3.0%; Dec payrolls Jan8 negative/claims >250k→300k; Dec CPI Jan13 breakevens <2.0%; speaker arguing hold; housing rebound strengthens.
Sources: module output; FRED helper `--limit=N` PCEPILFE/T5YIE/T10YIE/PAYEMS/ICSA/JTSJOL/GDPC1/HOUST/BAMLH0A0HYM2/MICH; https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm ; SEP table; https://www.sca.isr.umich.edu/ ; Kalshi API event KXFEDDECISION-27JAN; FedWatch secondhand Phemex. Methodology desk7-core-indicators.md read not edited.
