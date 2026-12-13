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

If an error is found after the verdict was delivered, follow the **Post-delivery correction** procedure in `PROTOCOL.md` clause 14.
