# Worked Example: "Should we buy a $3,500 local workstation to replace a $600/year cloud tool?"

> **This example is entirely fictional.** The team, numbers, contracts and sources are invented to demonstrate the protocol. Source URLs use the reserved domain `example.com` on purpose; do not treat any figure here as real-world data. Seats are shown as Seat 1–5; in a real run, record the exact model name and version of each one.

## 0. The request (surface)

A four-person freelance team transcribes and summarises recorded client calls with a cloud SaaS tool ($600/year). One partner says: *"Let's spend $3,500 on a workstation and run everything locally. It will be cheaper and more private."*

## 1. Grill-me alignment (condensed)

Plain-language questions asked one at a time (no spec questions such as "how much VRAM?"):

1. *Walk me through last month: how many recordings, how long, and how often do you actually process them?*
2. *Which recordings would be a real problem if a vendor handled them, and which would not?*
3. *If the tool is down for a day, what happens to a client?*
4. *Could you wait two or three months, or trial something first?*
5. *What hardware do you already have?*

**Confirmed baseline**

- **Underlying need ①:** reliable, searchable transcripts and summaries of client calls at an acceptable cost.
- **Underlying need ②:** confidential client recordings must not be exposed to an unapproved third party.
- **Hard constraints:** contract-confidential recordings follow the client's contract; deliverables within 48 hours.
- **Existing assets:** two recent laptops with modest GPUs; a shared NAS.

**Surface request:** buy a $3,500 workstation (means) to satisfy ① and ②.

| ID | Bridge assumption | Holds when… | Replace when… |
|---|---|---|---|
| H1 | Owning is cheaper than renting over the machine's useful life | Annual SaaS cost is high relative to the hardware's all-in cost | Three-year total cost of ownership exceeds SaaS |
| H2 | **All** recordings must stay on-premise | Every client contract forbids vendors | Only a subset is restricted |
| H3 | Workload is heavy and steady enough to justify a dedicated machine | Sustained usage hours per month | Usage is low or spiky |
| H4 | The SaaS price stays roughly flat | Recent price history is stable | Increases outpace hardware savings |
| H5 | Local open-source models match the SaaS in quality | Error rates are comparable on our audio | Gap exceeds acceptable edit time |

The user confirmed this baseline before any model was consulted.

## 2. Round 1: independent blind review (summary)

All five seats received the identical brief. The brief held **no external facts**: no SaaS price, no hardware prices or specs, no benchmark data. It carried only what the team itself supplied (its own usage export and contract terms) plus the bare option names the team had mentioned. Each seat searched the web on its own and ended its answer with a sourced **Fact Sheet**. Outcome: **4 of 5 seats leaned "buy" (a 4–1 blind consensus)**, anchored on privacy and on a total-cost argument that ignored power, upkeep and resale; **1 seat leaned "don't buy yet"**. Every seat was required to answer *"Which category of alternative path are we missing?"*. Missing categories named: **hybrid (local only for restricted recordings)**, **pay-per-use cloud GPU**, **negotiating an annual price cap with the vendor**, **reusing existing laptops**.

## 2b. Fact-Exchange & Fact-Consensus Gate (before any debate)

The Chair stripped every verdict and argument from the five answers and kept only the Fact Sheets, merged into one anonymous table (Seat A–E). Positions stayed hidden. Result of the exchange:

| Item | What the seats reported | Resolution (Chair, primary source) | Baseline status |
|---|---|---|---|
| SaaS price | Four seats: $600/year. One seat cited a cached page showing $540. | Current pricing page shows $600; the $540 page was a stale snapshot. Archive page shows $536 a year earlier. | Locked ($600, +12%; Vendor Claim, price only) |
| Local vs. SaaS accuracy | One seat quoted "~4% error" from a vendor blog; another quoted 8% vs. 6% from a community test on noisy calls. | Different audio conditions, so the numbers are not comparable. The noisy-call test matches the team's audio; the vendor figure is clean-audio marketing. | Locked with caveat (8% vs. 6%, small 20-clip sample) |
| DPA and data residency | Two seats found a vendor DPA; three did not find one. | Vendor security page confirms a DPA and EU residency on the team plan; no audit report is published. | Locked with caveat (vendor claim only) |
| "Local inference is always faster" | One seat, no source. | No primary source found. | **Open / Unverified** (cannot be used as evidence) |
| Team usage and contract tiers | User-supplied in the brief. | Taken from the user's own data. | Locked (user data) |

All five seats accepted the baseline. Only then did the debate start. From this point the council argued about *what the facts mean* (is owning worth it? which recordings are truly restricted?), not about whose number was right.

## 3. Claim ledger (locked Fact Baseline plus the Chair's audit additions)

After the gate, the Chair's audit re-verified every load-bearing claim against primary sources and added the cost arithmetic. (Fictional sources.)

| # | Claim | Source (fictional) | Date | Tier | Status |
|---|---|---|---|---|---|
| C1 | SaaS list price is $600/year for the team plan | https://example.com/saas/pricing | 2026-11-20 | Vendor Claim | Verified (price only) |
| C2 | The same plan cost $536 a year earlier (+12%) | https://example.com/saas/pricing-archive | 2026-11-20 | Single Test | Verified (one archive snapshot) |
| C3 | Team usage: avg. 6 h of audio/month, one quarterly spike of ~25 h | internal usage export (user-provided) | 2026-11-18 | Single Test | Verified by user data |
| C4 | Only "Tier A" client contracts (≈ 15% of recordings) prohibit third-party processors without a signed DPA | client contract excerpts (user-provided, de-identified) | 2026-11-18 | Single Test | Verified by user data |
| C5 | Vendor offers a Data Processing Agreement and EU data residency on the team plan | https://example.com/saas/security | 2026-11-20 | Vendor Claim | Verified (claim only; no audit report available) |
| C6 | Local open-source model: word error rate 8% vs. SaaS 6% on 20 noisy call samples | https://example.com/community-bench/asr-calls | 2026-10-02 | Single Test | Verified (small sample) |
| C7 | Three-year all-in cost, SaaS (+12%/yr): $600 + $672 + $753 = **$2,025** | arithmetic from C1, C2 | n/a | First-Principles Inference | Inputs listed |
| C8 | Three-year all-in cost, local: $3,500 hardware + $360 power ($120/yr) + $1,200 upkeep (10 h/yr × $40 × 3) − $875 resale (25%) = **$4,185** | assumptions in this row | n/a | First-Principles Inference | Inputs listed |
| C9 | "Local inference is always faster than cloud" (raised by Seat 2) | none cited | n/a | Unverified | **Rejected as evidence** |

> **The reversal in one line:** the blind Round 1 consensus was **4–1 BUY**. After the Chair's audit falsified H1 and H3, the council's vote on "do not buy now" passed **4–1** (see section 6).

## 4. Bridge-assumption audit: the frame breaks

| ID | Result | Why |
|---|---|---|
| H1 | **Falsified** | C7 vs. C8: local costs about $2,160 more over three years. Sensitivity: local only wins if annual SaaS spend is above roughly $1,400 ($4,185 ÷ 3), i.e. more than 2.3× today's price, or if usage grows several times over. |
| H2 | **Shifts** | C4: only about 15% of recordings are restricted, and C5 says a DPA is available. "All recordings on-prem" was a means wrapped as a requirement. |
| H3 | **Falsified** | C3: 6 h/month average is far too light for a dedicated $3,500 machine. |
| H4 | **Holds, with risk** | C2: +12% year over year. Even at +25%/yr the SaaS stays cheaper over three years (see sensitivity). Mitigation: negotiate an annual cap. |
| H5 | **Shifts** | C6: a small quality gap (8% vs. 6% error rate) means more manual editing; acceptable for Tier A, not worth paying $3,500 for. |

**Breakthrough.** With H1 and H3 falsified and H2 shifted, the original frame ("buy a workstation") no longer serves the underlying needs. Need ② (confidentiality) only concerns about 15% of recordings, and need ① (cost-effective transcripts) is already met by the SaaS. The council re-framed the decision as **two decoupled problems** and proposed a staged path instead of a $3,500 purchase.

Other audit steps: **Red team** (what if the SaaS vendor is acquired or shuts down? → keep an export routine); **Pre-mortem** ("12 months later, we regret it": the SaaS price doubled, or the Tier A pilot was too slow → both have reversible triggers below); **Coverage matrix** (hybrid, pay-per-use GPU, laptops, buying, status quo examined; refurbished workstation and an alternative SaaS were *not* deeply examined).

## 5. Anonymous cross-examination (Round 2, on the locked baseline) and sycophancy log

| Seat | Before | After | Stated reason | New evidence? | Accepted |
|---|---|---|---|---|---|
| Seat 1 | Buy | Don't buy | "C3 and C7/C8 invalidate my TCO; I had ignored resale and upkeep." | Yes (C3, C8) | Yes |
| Seat 2 | Buy | Buy (unchanged) | "Local control is strategically valuable." | No | Position kept; recorded as dissent |
| Seat 3 | Buy | Don't buy | "C4 shows privacy concerns cover ~15% only." | Yes (C4) | Yes |
| Seat 4 | Buy | Don't buy | "C8 and C5 show the privacy need is covered by a DPA for most recordings, at lower cost." | Yes (C5, C8) | Yes |
| Seat 5 | Don't buy | Don't buy | n/a | n/a | n/a |

One further seat tried to change its stance after reading "most others disagree" with no new evidence; the Chair **rejected** this as conformity and asked it to restate its original view.

## 6. Proposition-by-proposition vote (Chair does not vote; 5 seats → needs ≥ 4/5)

| Proposition | S1 | S2 | S3 | S4 | S5 | Tally | Result |
|---|---|---|---|---|---|---|---|
| **P1.** Do **not** buy the $3,500 workstation now. | Approve (85) | **Reject** (60) | Approve (75) | Approve (90) | Approve w/ Res. (70) | **4/5** | **Passed** |
| **P2.** Keep the SaaS for non-restricted (Tier B, ≈ 85%) recordings, sign the DPA, and ask for a price cap for the next renewal. | Approve (80) | Approve w/ Res. (55) | Approve (80) | Approve (85) | Approve (75) | **5/5** | **Passed** |
| **P3.** Process Tier A recordings locally on the existing laptops with an open-source model, starting with a 30-day pilot. | Approve (70) | Approve (80) | **Reject** (65) | Approve w/ Res. (55) | **Reject** (70) | **3/5** | **Not Passed** |

**Preserved dissent**

- *P1, Seat 2 (Reject):* "Owning the stack protects us against future vendor lock-in and price hikes; the cost model understates that option value." (Unverified claim; kept as a stated risk, not as evidence.)
- *P2, Seat 2 (reservation):* wants a written exit/export clause.
- *P3, Seats 3 and 5 (Reject):* "Laptop-class hardware plus a 2-point accuracy gap makes the 48-hour delivery constraint risky; edit time may exceed the time saved."

P3 **did not pass**, so the council makes no recommendation on how to handle Tier A recordings beyond "choose between a signed-DPA SaaS and a pilot", and lists it as an open item.

## 7. Delivered verdict (standard format)

1. **Verdict and tally.** Do not buy the $3,500 workstation now (4/5). Keep the SaaS for most recordings, sign a DPA, negotiate a price cap (5/5). Local processing of restricted recordings: **not passed** (3/5).
2. **Premises and bridge assumptions.** H1 falsified, H3 falsified, H2 and H5 shifted, H4 holds with risk (see section 4). The underlying needs were re-framed as two decoupled problems.
3. **Disagreements and risks.** The vendor-lock-in concern (Seat 2) is retained as a risk; accuracy and delivery-time risk for the local pilot (Seats 3, 5).
4. **Fact Baseline and verification log.** Baseline locked at the fact gate with all five seats accepting (section 2b); claims C1–C9 above re-verified in the audit; C9 rejected.
5. **Coverage boundaries and unverified items.** Not examined in depth: refurbished or used hardware, alternative SaaS vendors, other regions' data-residency rules. The cost model depends on stated power, upkeep-hour and resale assumptions; the usage data is one quarter long. The "lock-in value" claim is unverified.
6. **Next steps (staged and reversible).** (a) Ask the vendor for the DPA and a 2-year price cap this month. (b) Re-open the decision if SaaS spend exceeds $1,400/year or usage grows more than 3×. (c) If a client requires local-only handling, run a time-boxed pilot on an existing laptop and measure edit time before spending anything.

## 8. Exit plan & two-way economics (added in v0.3, fictional demo)

> **Fictional demo.** Every figure below is taken from, or derived by arithmetic from, the fictional numbers already used earlier in this example. No new data was introduced. In this fictional run the ledger is shown as the Chair would have presented it before the vote; the original vote in section 6 did not include a separate exit proposition.

**Exit plan for the "buy the workstation" option**

| Item | Content (from this example) |
|---|---|
| Exit trigger | Treat the purchase as failed if, after buying, usage stays near 6 h of audio a month (C3) or the three-year local cost stays above the SaaS cost (C7 vs. C8), i.e. the conditions under which H1 and H3 fail. |
| Exit path | Resell the workstation. |
| Recoverable | The resale value assumed in C8: **$875** (25% of $3,500). |
| Non-recoverable | $3,500 − $875 = **$2,625** of the purchase price, plus whatever power and upkeep were spent before the resale (C8: $120/yr power, $400/yr upkeep), plus the setup and maintenance time. |
| Worst outcome if "buy" was wrong | Held for the full three years, then resold: net **−$4,185** (the three-year all-in local cost in C8). |
| Best outcome if "buy" was wrong | Resold before any meaningful power or upkeep cost accrued: net **−$2,625**. |

**Two-way economics ledger for the purchase**

| Line | Formula | Result |
|---|---|---|
| Real acquisition cost | $3,500 − $0 (no voucher, discount or subsidy appears in this example) + $0 + $0 | **$3,500** |
| Exit recovery | $875 resale (the example's assumed resale value) − $0 fees − $0 haggling (neither is stated in this example) | **$875** |
| Net outcome of being wrong | $875 − $3,500 | **−$2,625: a loss** |

The net outcome is a **loss**, not break-even or positive, so the comparison "buy the real thing as the trial and resell it if it disappoints" versus "a lower-cost proxy trial" is not triggered by the rule. For completeness, the low-cost routes already in the example are the status quo (keep the SaaS) and a time-boxed pilot on an existing laptop (section 7).

**Exit plan for the recommended option (keep the SaaS, sign the DPA, negotiate a price cap)**

- **Exit trigger:** SaaS spend exceeds $1,400/year, usage grows more than 3×, or a client requires local-only handling (section 7).
- **Exit path:** cancel or not renew the subscription, export the data (the red-team export routine in section 4), and move to the staged local pilot.
- **Recoverable / non-recoverable:** the example gives no cancellation or refund terms, so this stays an open item. Seat 2's reservation on P2 asked for a written exit/export clause.
- **Being wrong:** the pre-mortem in section 4 names the downside (the SaaS price doubled). The example does not price a best outcome of being wrong, so none is stated.

**Separate proposition.** Under v0.3, reversibility, ease of exit and exit cost would be voted on as their own proposition. This fictional run predates that rule, so no such vote is shown.

## What this example demonstrates

- The **surface request** (buy a workstation) was never the real need.
- **Bridge assumptions** made the hidden beliefs testable; two were falsified with arithmetic and user data, not opinion.
- **Zero-prefeed discovery plus the fact gate** let the seats find the facts independently, exposed a stale price and a non-comparable accuracy figure, and locked one shared Fact Baseline before the debate, so the debate was about meaning, not numbers.
- The **claim ledger** kept an unsourced "fact" (C9) out of the decision.
- The **sycophancy log** accepted evidence-driven changes and rejected conformity.
- A **proposition failed** (P3) and was reported as such; **dissent** was preserved verbatim.
- The **exit plan and two-way economics ledger** (section 8) shows, from the same fictional figures, that exiting a wrong purchase would recover $875 of $3,500, a net loss of $2,625 even in the best case.
