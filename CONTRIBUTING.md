# Contributing

Thanks for helping improve AI Decision Council. This repository is a protocol, a set of agent skills, and copy-paste prompts, so most contributions are Markdown.

## Good contributions

- **Corrections** to the comparison table (with a link to the project's own documentation).
- **Ports** of the skills to other agents or IDEs (add a short install note to the README table).
- **Prompt improvements** that are tested on at least two different chatbots.
- **New fictional worked examples** in `examples/` (must be fully invented or fully anonymised).
- **Evaluations**: any reproducible comparison of this protocol vs. a single model or other councils. Negative results are welcome.
- Translations of the prompts (keep the English as the reference).

## Ground rules

1. **No personal or private data**, ever: no real names, account numbers, employer or client details, private file paths, or screenshots with identifiers. Examples must be fictional.
2. **No fabricated sources.** Examples that use invented sources must say so and use reserved domains (`example.com`).
3. **Keep the Chair non-voting** and keep the evidence tiers intact. Changes to a numbered protocol clause need a short rationale and an update to `PROTOCOL.md` and the matching skill.
4. **Be honest about limits.** Do not add performance claims without evidence.
5. **No automation that violates a provider's terms of service.**
6. **Do not weaken the security layer** (PROTOCOL.md clauses 15–23) and do not add install scripts or remote downloads. Report vulnerabilities as described in [SECURITY.md](SECURITY.md), not in a public pull request.

## How to submit

1. Open an issue describing the change (small typo fixes can skip this).
2. Fork, create a branch, edit, and open a pull request.
3. In the PR description, say what changed and why, and what you tested (which chatbots, which decision).

By contributing you agree that your contribution is licensed under the MIT License.
