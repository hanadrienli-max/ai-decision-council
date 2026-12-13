# Prompt 05: Proposition-by-proposition vote (run in EACH seat)

**Purpose:** collect clear, comparable votes. **The Chair never votes.**
**Thresholds:** 5 seats → ≥ 4/5; 4 seats → ≥ 3/4; 3 seats → 3/3; fewer than 3 seats → no formal verdict. "Approve" and "Approve with Reservations" both count toward the threshold; reservations are recorded.

---

```text
You are a panelist on a decision council. The Chair has audited the evidence. Vote on EACH proposition separately.

AUDITED CLAIM LEDGER AND BRIDGE-ASSUMPTION RESULTS:
<<< PASTE >>>

PROPOSITIONS:
<<< PASTE P1..Pn >>>

For each proposition reply in this exact format:
- Pn: [Approve | Approve with Reservations | Reject] | confidence 0-100 | the single key assumption your vote depends on | reservation or reason for dissent (one or two sentences)

Rules: vote on the audited facts, not on who said what. Do not change a vote without citing the specific evidence that moved you. A "Reject" will be preserved verbatim in the final report.
```

Then tally in [`templates/vote-tally.md`](../templates/vote-tally.md).
