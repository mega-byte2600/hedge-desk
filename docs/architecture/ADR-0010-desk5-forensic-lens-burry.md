# ADR-0010: Desk 5 forensic lens, grounded in *Cassandra Unchained* and validated by filings

- Status: Proposed (2026-12-04). The GP accepts. Issue #185. Extends ADR-0007 and does not
  relax it.
- Source the GP named: Michael Burry, *Cassandra Unchained* (https://michaeljburry.substack.com).
  Read via its public RSS feed on 2026-12-04. Most posts are paywalled; only free text is used.
  Methods are paraphrased with post links. Nothing is reproduced (AGENTS.md: licensed material).

## Context
Desk 5 today is an **evidence-completeness gate** (ADR-0007, `short_research.py`). It checks that
a case has a thesis, SEC evidence, dated short interest, a counter-thesis and invalidation, but
nothing helps the desk **find** the evidence. Burry's published work points to concrete,
filing-checkable warning signs.

## Decision: forensic signals (each computed from SEC XBRL, each with its source)
| Signal | Computed from (EDGAR XBRL company facts, 10-K/10-Q) | Burry method it operationalizes (free post) |
|---|---|---|
| Depreciation strain | Capex ÷ D&A, its trend, and **useful-life policy changes** in the notes | AI-capex depreciation angle, referenced in [Big, Safe Stocks?](https://michaeljburry.substack.com/p/big-safe-stocks-ranking-the-stock) |
| Customer or vendor financing | Guarantees, financing receivables and related-party commitments versus revenue | NVIDIA customer-financing guarantees ([Say It Ain't So](https://michaeljburry.substack.com/p/say-it-aint-so-nvidia-on-fire-read)) |
| Commitment overhang | Purchase obligations versus revenue and inventory | Supply commitments "coming at" NVIDIA (same post) |
| Disclosure change | A segment or geographic basis change between filings | NVIDIA geographic revenue basis change ([How NVIDIA's Changed Asian Revenue Reporting](https://michaeljburry.substack.com/p/how-nvidias-changed-asian-revenue)) |
| Adjusted-earnings gap | Non-GAAP versus GAAP earnings (8-K exhibit 99), GAAP net loss, net debt ÷ market cap | Global Payments ([Trading Post Nov 2](https://michaeljburry.substack.com/p/trading-post-global-payments-buyout)) |
| Earnings quality | Accruals ratio ((NI − CFO) ÷ avg assets), DSO trend, inventory versus revenue growth, SBC ÷ revenue and ÷ FCF | "Earnings Quality" ([Trading Post Nov 12](https://michaeljburry.substack.com/p/trading-post-november-12-2026-enough)) and standard forensic accounting (Sloan 1996) |
| Narrative premium | Valuation multiple versus own history and fundamentals (the "Generals") | [Big, Safe Stocks?](https://michaeljburry.substack.com/p/big-safe-stocks-ranking-the-stock) |
| History base rate | Dated historical analogues with sample size, shown as context only | "History Rhymes" series |

## Rules
1. **Burry's posts are leads, not evidence.** A signal enters a case only through the filing data
   it is computed from (accession number, period, XBRL concept). This matches the desk's rule that
   social posts are leads, not proof.
2. **No composite score, rank, probability or price target** (ADR-0007). Each signal is shown on
   its own with its value, threshold rationale, period and source, plus the **benign
   explanation** a counter-thesis must address.
3. **Point-in-time:** only filings dated on or before the case's `as_of`. Restatements are noted.
4. **Free sources only:** SEC EDGAR (keyless, 10 requests/second, declared User-Agent; CarpeDATA
   rules), via a new adapter onboarded with `/carpedata onboard`. Existing SEC client behaviour
   is unchanged without the GP's yes.
5. The **defined-risk expression** is priced by ADR-0009 for reference only. Borrow stays
   broker-specific and unknown unless confirmed.
6. **Validation:** each signal has fixture tests built from real, dated filings. A back-check
   records which signals were present before past, documented short outcomes (hindsight-labelled,
   never a performance claim). An independent review is required before merge.
