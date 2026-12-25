# Prompts for the #185 rollout (copy, paste, run)

**Drive the rollout, one gated item per iteration:**
```
/loop /desk-loop
```
**Status:**
```
/desk-loop status
```
**The equation:**
```
/bsm-engine verify
```
```
/bsm-engine explain <a premium candidate contract id>
```
**Desk 5:**
```
/burry-forensics scan <WATCHLIST SYMBOL>
```
```
/desk5-short-case <WATCHLIST SYMBOL>
```
**Watch Burry for new methods (daily, reads only free posts, turns them into leads):**
```
/loop 1d /burry-forensics method-watch
```
**Independent review (run in a NEW session; the author never approves):**
```
/review <PR>. You did not write this. For the engine: run /bsm-engine verify and check the
reference cases, PDE residual and convergence. For Desk 5: check every signal's filing evidence,
point-in-time dates, the absence of any composite score, and no copied text.
```

## Auto or manual

- `/loop /desk-loop auto`: build, gate, independent review, then merge to `main` when CI is
  green on the PR's head, and start the next item. Risk, RoR, execution, provider and
  governance changes still stop for the GP.
- `/loop /desk-loop manual`: the same, but each item stops at a ready PR; say "ship it" to merge.
- Switch any time by saying "auto" or "manual".
