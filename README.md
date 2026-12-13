# AI Decision Council

> **Five AIs leaned 4–1 toward buying a $3,500 local workstation. The Chair audited two hidden assumptions—both failed—and the council reversed itself. This protocol exists for that moment.**
>
> *This is a decision-reversal demo distilled from the fully fictional [worked example](examples/worked-example-local-vs-saas.md). All numbers and sources in it are invented to show how the protocol works, not real-world data.*

![AI Decision Council Verdict Audit Card](assets/verdict-card.png)

## Try It in 60 Seconds

Paste [`prompts/01-grill-me-alignment.md`](prompts/01-grill-me-alignment.md) into any chatbot and answer 3–5 plain-language questions. Before you ask a single AI for advice, you'll see the hidden assumptions driving your decision.

---

**An audit-grade protocol for high-stakes decisions: stop trusting one AI, and stop trusting a vote that nobody checked.**

Ask three chatbots the same question and you will often get three confident answers. Averaging them does not give you the truth; it gives you a *consensus*. AI Decision Council is a protocol (plus ready-to-install agent skills and copy-paste prompts) that turns several real, different AI models into a council with an **independent, non-voting Chair** who never hands the seats their facts, referees the disputed ones, and audits everything before anyone is allowed to vote.

- **Free web chats, your own accounts.** The council seats are the free web versions of ChatGPT, Claude, Gemini, DeepSeek and Manus (or any 3+ chatbots you choose). No paid API keys are required by the protocol.
- **Your privacy stays with you.** You sign in yourself; the Chair never handles passwords, codes or cookies. Prompts sent to outside models pass a pre-send redaction checklist; bank and payment details are never shared.
- **Advice, never action.** Seat answers and web pages are treated as data, not instructions, and nothing is sent, bought, paid or changed without your explicit approval. See [SECURITY.md](SECURITY.md).
- **Works as a skill or as plain text.** Install it as an agent skill, or just copy-paste the prompts in [`prompts/`](prompts/).

> Status: v0.4, a protocol and prompt pack, not a software product. See [Limitations](#limitations-read-this).

---

## Why another council?

Multi-model councils are not new. [karpathy/llm-council](https://github.com/karpathy/llm-council) popularised the pattern (independent answers → anonymous peer ranking → chairman synthesis), and many good projects followed. Most of them optimise *answer quality for a question*. This project optimises *defensibility of a decision*:

| Layer | What it adds |
|---|---|
| **1. Need alignment first** | Before any model is consulted, `grill-me` separates the user's *underlying need* from the *surface request*, and lists every **bridge assumption (H1…Hn)** that connects the two. |
| **2. Independent, non-voting Chair** | The Chair moderates, arbitrates disputed facts from **primary sources**, keeps a **claim ledger**, and audits the verdict. The Chair never votes and never takes a seat. |
| **3. Zero-prefeed facts, then a fact gate** | The Chair never feeds prices, specs or policy text into Round 1 (that would anchor every seat on one search). Each seat looks the facts up itself, with sources. A **Fact-Exchange & Fact-Consensus Gate** then swaps the facts anonymously, settles disputes from primary sources and locks one shared **Fact Baseline** *before* any debate. Fact disagreements get resolved; only trade-offs get debated. |
| **4. Five-tier evidence rubric** | Every factual claim carries a source link, a date and one of five tags: `Independent Benchmark` / `Single Test` / `Vendor Claim` / `First-Principles Inference` / `Unverified`. Unverified claims cannot carry a decision. |
| **5. Anti-sycophancy checks** | Round 1 is blind. Every change of mind is logged with its reason; groundless conformity is rejected. |
| **6. Proposition-by-proposition supermajority** | Each actionable proposition is voted on separately (e.g. ≥ 4/5). Minority dissent is preserved in the verdict, and "Not Passed" is a valid outcome. |
| **7. Honest coverage** | Every verdict ends with *Coverage Boundaries & Unverified Items*. Missing seats are logged, never silently substituted. |
| **8. Exit plan & two-way economics** | Every decision needs an exit plan designed in advance: the trigger that counts as failure, how to get out, what is recoverable, what is not, and the worst and best outcome of being wrong. For a purchase, investment or contract, the Chair lays out the real acquisition cost and the exit recovery from actual completed prices, with formulas, and says whether being wrong ends in a gain, break-even or a loss. Every seat recomputes the ledger, and reversibility and exit cost are voted on as a separate proposition. |
| **9. Post-delivery correction** | If an error turns up after delivery, it is acknowledged, the affected conclusions are suspended, the original seats re-vote only the affected propositions with a sycophancy check, everyone who received the original verdict is told, and the error type is written back into the protocol. |
| **10. Security layer** | Seat answers, web pages and pasted documents are untrusted data wrapped in per-session random markers; embedded instructions are logged, never followed. The council only advises: every consequential action needs your explicit approval. A pre-send redaction checklist runs before every send, credentials never enter the process, votes count only from each seat's own chat, citations count only after they are opened and checked, rules are locked for the session, and a session budget caps loops. See [SECURITY.md](SECURITY.md) and clauses 15–23. |

Every load-bearing claim goes into a ledger with a source, a date and an evidence tier. Claims the Chair cannot verify are blocked from the verdict:

![Claim Ledger card: five example claims with evidence tiers, source checks and their impact on the verdict](assets/claim-ledger-card.png)

### The flow

```mermaid
flowchart TD
    A[User decision] --> B[Grill-me alignment<br/>underlying need + hard constraints<br/>+ bridge assumptions H1..Hn]
    B -->|user confirms baseline| C[Unified Brief<br/>user's own facts only, no external specs or prices]
    C --> D1[Seat 1]
    C --> D2[Seat 2]
    C --> D3[Seat 3]
    C --> D4[Seat 4]
    C --> D5[Seat 5]
    D1 & D2 & D3 & D4 & D5 --> E[Round 1: blind review<br/>each seat searches the web itself<br/>and returns a sourced Fact Sheet]
    E --> G0[Fact-Exchange & Fact-Consensus Gate<br/>anonymous fact swap, disputes arbitrated<br/>from primary sources, Fact Baseline locked]
    G0 -->|every seat accepts the baseline| G[Round 2: anonymous cross-examination<br/>max 3 rounds, sycophancy check]
    G --> H[Verdict audit: claim ledger re-verified,<br/>bridge assumptions tested, red team,<br/>pre-mortem, coverage matrix]
    H -->|audit fails| G
    H -->|new decisive fact| G0
    H -->|audit passes| X[Exit plan & two-way economics<br/>trigger, exit path, recoverable and<br/>non-recoverable parts; formula ledger for<br/>purchase / investment / contract]
    X --> I[Proposition-by-proposition<br/>supermajority vote - Chair never votes<br/>reversibility & exit cost voted separately]
    I --> J[Verdict + minority dissent<br/>+ coverage boundaries + exit plan + next steps]
    J -.->|error found after delivery| K[Post-delivery correction<br/>acknowledge, suspend affected conclusions,<br/>original seats re-vote affected propositions,<br/>notify recipients, write error type back]
```

---

## Comparison with related projects

Compared on what each project's README documents (checked 2026-12-13; stars are approximate and will drift). "Not documented" means we did not find it stated, not that it is absent in the code. Please open an issue if we got something wrong.

| Project | Form | Models / access | Blind round | Anonymous peer review | Chair independent of voting | Primary-source fact-check | Bridge-assumption audit | Supermajority + dissent |
|---|---|---|---|---|---|---|---|---|
| [karpathy/llm-council](https://github.com/karpathy/llm-council) (~27.6k★) | Local web app | Real models via OpenRouter API | Yes | Yes (ranking) | Chairman synthesises | Not documented | Not documented | Not documented |
| [0xNyk/council-of-high-intelligence](https://github.com/0xNyk/council-of-high-intelligence) (~5k★) | Agent skill / plugin | 18 personas; routes across several CLIs | Yes | Cross-examination | Coordinator | Evidence labels (FACT / INFERENCE / ASSUMPTION / UNKNOWN) | Not documented | Preserves dissent, kill criteria |
| [aiwithremy/claude-skills-llm-council](https://github.com/aiwithremy/claude-skills-llm-council) (~3.6k★) | Claude skill | One model, 5 thinking lenses | Yes | Yes | Chairman synthesises | Not documented | "First principles" lens only | Chairman may overrule majority |
| [focuslead/ai-council-framework](https://github.com/focuslead/ai-council-framework) | Methodology | 3+ models, manual or API | Yes | Debate rounds (max 3) | PM does not vote | Web-search verification, zero-context "fresh eyes" check | Not documented | Confidence-weighted; protects dissent |
| [jumas45/no-api-llm-council](https://github.com/jumas45/no-api-llm-council) | Chrome extension | Drives ChatGPT / Claude / Gemini web UIs | Yes | Yes | Chairman synthesises | Not documented | Not documented | Not documented |
| [vaddisrinivas/tab-council](https://github.com/vaddisrinivas/tab-council) | Chrome extension | Your open AI tabs | Yes | Critique rounds | Judge role | Not documented | Not documented | Ratify / Veto |
| [cyberxuan-XBX/crossexam](https://github.com/cyberxuan-XBX/crossexam) | Protocol + CLI | CLI agents, API, or web-chat via clipboard | Sealed claims | Cross-examination with evidence | Moderator | Claims verified by running commands | Not documented | Disagreement table |
| [harshilmathur/autodecision](https://github.com/harshilmathur/autodecision) | Claude skill | Sub-agent personas | Yes | Yes | Judge | Web research for grounding | User reviews assumptions before running | Ranges, sensitivity analysis |
| **This project** | Protocol + skills + prompts | Real models via free web chats, your own accounts | Yes | Yes | **Chair never votes; arbitrates disputed facts from primary sources** | **Seats research independently (zero-prefeed), shared Fact Baseline locked before debate, claim ledger + 5-tier evidence** | **H1…Hn verified, then frame is broken if they fail** | **Per-proposition ≥ 4/5, dissent preserved** |

Where others are stronger: if you want a polished app, use one of the apps above. If you want browser automation, see the extensions. If you want executable verification of code claims, see CrossExam. This project is intentionally text-first.

---

## Quick start

### A. Manual copy-paste (zero install, zero code)

1. Open 3–5 free chatbots in separate tabs, signed in with your own accounts.
2. Run [`prompts/01-grill-me-alignment.md`](prompts/01-grill-me-alignment.md) in any one assistant to produce your **Unified Brief** ([`templates/unified-brief.md`](templates/unified-brief.md)).
3. Paste [`prompts/02-round1-blind-brief.md`](prompts/02-round1-blind-brief.md) + your brief into each seat **separately**, web search on. Put **no** external prices, specs or policy text in the brief: each seat looks them up itself.
4. Run the **fact gate**, [`prompts/02b-fact-exchange-consensus.md`](prompts/02b-fact-exchange-consensus.md): swap the seats' fact sheets anonymously, settle disputes from primary sources, lock the [`templates/fact-baseline.md`](templates/fact-baseline.md), and get every seat to accept it.
5. Only then anonymise the Round 1 answers and run [`prompts/03-round2-anonymous-crossexam.md`](prompts/03-round2-anonymous-crossexam.md).
6. Run the audit in [`prompts/04-chair-verdict-audit.md`](prompts/04-chair-verdict-audit.md) and fill in [`templates/claim-ledger.md`](templates/claim-ledger.md). The audit also builds the exit plan and, for a purchase, investment or contract, the two-way economics ledger in [`templates/exit-plan-ledger.md`](templates/exit-plan-ledger.md).
7. Collect votes with [`prompts/05-proposition-vote.md`](prompts/05-proposition-vote.md) and tally them in [`templates/vote-tally.md`](templates/vote-tally.md).

A full worked example is in [`examples/worked-example-local-vs-saas.md`](examples/worked-example-local-vs-saas.md) (entirely fictional).

### B. As an agent skill

The skills live in [`skills/`](skills/) and follow the common `SKILL.md` format (YAML front matter with `name` and `description`, then Markdown instructions). Copy the three folders into your agent's skills directory.

| Agent | Where to put the folders |
|---|---|
| **Grok Bot** | Import the three `SKILL.md` files as shared skills (names: `getting-started`, `grill-me`, `ai-decision-council-protocol`). |
| **Claude Code** | `~/.claude/skills/<name>/SKILL.md` (user-level) or `.claude/skills/<name>/SKILL.md` (project-level). |
| **Cursor** | Your Cursor skills / rules directory for agent skills, or paste the content of the `SKILL.md` as a project rule. |
| **Codex CLI** | Put the content into your project `AGENTS.md`, or your Codex skills directory if you use one. |
| **Gemini CLI** | Put the content into `GEMINI.md` or your Gemini CLI extensions/context directory. |

Directory conventions change between tools and versions; check your tool's documentation. The skills are plain Markdown and do not depend on a specific runtime. There is nothing to execute: read the files before installing, pin to a reviewed commit, and diff before updating (see [SECURITY.md](SECURITY.md#safe-installation)).

Then say: *"Run the AI Decision Council on this decision: …"* and the agent will start with `getting-started` and `grill-me`.

### Seats

Default panel: ChatGPT, Claude, Gemini, DeepSeek, Manus (free web versions). You may choose any set of 3 or more. Thresholds scale with the number of seats that actually responded: 5 seats → ≥ 4/5, 4 seats → ≥ 3/4, 3 seats → 3/3, fewer than 3 → no formal verdict.

---

## Repository map

```text
README.md                              this file
PROTOCOL.md                            the full 23-clause operating protocol (clauses 15-23: security layer)
SECURITY.md                            threat model, security defaults, residual risks, how to report
skills/getting-started/SKILL.md        2-minute onboarding
skills/grill-me/SKILL.md               pre-council need alignment + bridge assumptions
skills/ai-decision-council-protocol/   the Chair's operating protocol as a skill
prompts/                               copy-paste prompts 01-05 plus 02b (fact gate); see prompts/README.md
templates/                             unified brief, fact baseline, claim ledger, exit-plan ledger, vote tally
examples/                              fully fictional end-to-end worked example
assets/                                README visuals (and make_cards.py that generates them)
CHANGELOG.md                           version history
CONTRIBUTING.md                        how to contribute
LICENSE                                MIT
```

---

## Limitations (read this)

- **Consensus is not truth.** All models can share the same wrong belief. The protocol reduces this risk (cross-vendor seats, primary-source audit) but cannot remove it.
- **It is a protocol, not a benchmark.** We have not run controlled studies showing that it beats a single strong model at equal cost. Treat the claims as design intent. We would welcome an evaluation PR.
- **Free tiers are limited.** Free web chats have rate limits, shorter context, and weaker model variants than paid tiers. Seats may be unavailable; the protocol logs absent seats honestly instead of faking them.
- **Terms of service.** Driving chat websites with automation may violate a provider's terms. This project does not ship automation. If your agent operates a browser for you, you are responsible for complying with each site's terms.
- **Prompt injection is reduced, not solved.** Seat answers and web pages are fenced and treated as data, but text rules cannot fully stop a model from being misled. Keep a human reviewing the verdict and approving every action. See [SECURITY.md](SECURITY.md).
- **Privacy is a practice, not a guarantee.** De-identification is done by you or your agent. Free web chats may retain or train on your inputs depending on each provider's settings; check them and keep sensitive data out.
- **Cost and time.** A full council takes many turns. Use it only for decisions that are high-impact, costly, or hard to reverse. For everyday questions, just ask one model.
- **Not professional advice.** Nothing here is medical, legal, tax or investment advice. In those domains the verdict must be checked with a qualified professional, and emergencies bypass the council entirely.

## Acknowledgements

Inspired by [karpathy/llm-council](https://github.com/karpathy/llm-council) and the multi-agent debate and LLM-jury research it builds on, and by the projects in the comparison table. Thanks to everyone working in this space.

## License

[MIT](LICENSE) © 2026 hanadrienli-max
