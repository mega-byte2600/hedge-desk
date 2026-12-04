---
name: burry-forensics
description: Desk 5 forensic signals grounded in Michael Burry's Cassandra Unchained and validated only by SEC filings (ADR-0010). Use to compute, review or extend short-research signals (depreciation strain, customer financing, commitment overhang, disclosure changes, adjusted-earnings gap, earnings quality, narrative premium), and to read new Cassandra Unchained posts for methods. Modes - scan <symbol>, method-watch, validate.
---

# burry-forensics: Burry's methods, the filings' evidence

Governing decisions: ADR-0007 (Desk 5 limits) and ADR-0010 (this lens). Data: SEC EDGAR XBRL
(keyless), onboarded with `/carpedata`.

## Invariants
1. **Posts are leads; filings are evidence.** Every signal value carries its accession number,
   period, XBRL concept and filing date at or before `as_of`.
2. **No composite score, rank, probability or price target** (ADR-0007). Each signal stands
   alone with its benign explanation, which the counter-thesis must address.
3. **No copying paywalled or copyrighted text.** Paraphrase methods and link the post.
4. **Free data only; CarpeDATA rules.** A declared User-Agent, at most 10 requests/second to
   SEC, a 403 or 429 stops the call, and the cache records an as-of date.

## Modes
- **`scan <symbol>`:** compute every signal from XBRL company facts and recent 10-K/10-Q/8-K
  filings. Output a table: signal | value | trend | filing evidence | Burry method link |
  benign explanation. Feeds `desk5-short-case`.
- **`method-watch`** (loop): read the RSS feed (`https://michaeljburry.substack.com/feed`). For
  each NEW free post, extract any new filing-checkable method as a one-line lead with its link.
  Never treat a stated position (for example "holds puts") as evidence; never copy text.
  Propose a new signal only as a backlog item that must pass `validate`.
- **`validate`:** for each signal, build fixture tests from real dated filings, and a hindsight
  back-check listing which signals were present before documented past short outcomes. It is
  labelled hindsight, never a performance claim. Independent review is required.
