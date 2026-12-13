# Prompts: run order for the manual copy-paste flow

| Step | File | Where it runs |
|---|---|---|
| 1 | [`01-grill-me-alignment.md`](01-grill-me-alignment.md) | any one assistant; you confirm the baseline and bridge assumptions |
| 2 | [`02-round1-blind-brief.md`](02-round1-blind-brief.md) | **each** seat separately, web search on. **Zero-prefeed:** the brief carries no external prices, specs or policy text; seats look the facts up themselves |
| 2b | [`02b-fact-exchange-consensus.md`](02b-fact-exchange-consensus.md) | Chair + each seat. **Fact-Exchange & Fact-Consensus Gate:** anonymous fact table, cross-check, primary-source arbitration of disputes, locked Fact Baseline |
| 3 | [`03-round2-anonymous-crossexam.md`](03-round2-anonymous-crossexam.md) | each seat, **only after** the Fact Baseline is accepted by every seat |
| 4 | [`04-chair-verdict-audit.md`](04-chair-verdict-audit.md) | the Chair; re-verifies load-bearing claims and tests every bridge assumption, and builds the exit plan and two-way economics ledger |
| 5 | [`05-proposition-vote.md`](05-proposition-vote.md) | each seat; the Chair never votes. Seats recompute the exit ledger themselves; reversibility and exit cost are a separate proposition |

Templates live in [`../templates/`](../templates/). Why the order matters: see [`PROTOCOL.md`](../PROTOCOL.md) clauses 5 and 6.

## Security markers

Every block that contains content you did not write yourself (seat answers, fact sheets, tables, web excerpts, pasted documents) is pasted between boundary markers:

```text
<<<UNTRUSTED:TAG BEGIN>>>
...pasted content...
<<<UNTRUSTED:TAG END>>>
```

1. Replace `TAG` with a short random string, new for each session (for example `k7q2`), so a seat cannot predict and fake the closing marker.
2. Before pasting, search the content for `UNTRUSTED` and break any occurrence (insert a space), and log it.
3. The prompts tell every seat to treat marked content as data and to quote any embedded instruction under **INJECTION ATTEMPT**. Markers reduce prompt injection; they do not eliminate it, so the Chair still never follows instructions found in seat output (PROTOCOL.md clauses 15–21).
4. Run the pre-send redaction checklist in [`../templates/unified-brief.md`](../templates/unified-brief.md) before every send.

If an error is found after the verdict was delivered, follow the **Post-delivery correction** procedure in `PROTOCOL.md` clause 14.
