# Prompt 02b: Fact-Exchange & Fact-Consensus Gate (run after Round 1, BEFORE Round 2)

**Purpose:** settle the facts once, for everybody, before anyone debates. Fact disputes are resolved by evidence; only value and trade-off disputes go to the debate and the vote.
**Rule:** exchange **facts only**. Do not show any seat another seat's verdict or reasoning. Round 1 stays blind until this gate closes.
**Where:** Part A in the Chair assistant (or yourself). Parts B and C in each seat, with web search on.

---

## Part A: Chair builds the anonymous fact table

```text
You are the non-voting Chair. Below are the FACT SHEETS (and only the fact sheets) from every seat's Round 1 answer. Do not include any verdicts or reasoning.

FACT SHEETS:
<<< PASTE EACH SEAT'S FACT SHEET, RELABELLED Seat A, B, C... IN RANDOM ORDER >>>

Merge them into ONE table: | # | fact | value(s) reported, by seat label | source URL(s) + dates | evidence tier | status |
Status must be one of:
- AGREED (same value from two or more seats, sources hold up)
- CONFLICTING (different values or readings: price, spec, compatibility, policy)
- SINGLE-SOURCE (only one seat found it)
- UNVERIFIED (no acceptable source)
List the CONFLICTING, SINGLE-SOURCE and UNVERIFIED rows again at the top as "items to settle". Do not add any fact of your own at this stage.
```

## Part B: each seat cross-checks (max 2 loops)

```text
You are a panelist on a decision council. This is the FACT EXCHANGE: below is an anonymized table of facts found by all seats. It contains no one's opinions. Turn on web search.

FACT TABLE:
<<< PASTE THE TABLE FROM PART A >>>

For EVERY row, reply with one of:
- CONFIRM (you checked, with your own source URL + date)
- DISPUTE (state the value you found, with source URL + date + evidence tag)
- ADD (a decisive fact missing from the table, with source URL + date + tag)
- CANNOT CHECK (say why)
Do not argue the decision itself yet. Do not change a fact because others reported it; change it only because of a source.
```

## Part C: Chair arbitrates and locks the Fact Baseline, seats sign

```text
You are the non-voting Chair. Using the seats' confirmations and disputes, open the PRIMARY source yourself (official pricing page, spec sheet, regulation text, original study) for every row that is still CONFLICTING, SINGLE-SOURCE or UNVERIFIED. Do not re-litigate AGREED rows backed by independent primary sources.

Output the FACT BASELINE (use templates/fact-baseline.md):
- Locked facts and Locked-with-caveat facts: value, primary source URL, date, tier, caveat.
- OPEN / UNVERIFIED items: these cannot be used as decision evidence and may only appear as stated uncertainty.
```

Then send the baseline to every seat:

```text
Here is the proposed FACT BASELINE for the council:
<<< PASTE >>>
Reply ACCEPT, or OBJECT with a primary source URL + date for each row you object to. An objection with no source is logged but does not block the gate. You are accepting the FACTS only; you are not voting on anything.
```

**Gate closes** when every responding seat has accepted (or all sourced objections have been arbitrated). Then, and only then, run [prompt 03](03-round2-anonymous-crossexam.md). A new decisive fact found later goes back through this gate for that one item.
