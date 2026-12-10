# Provenance and influences

Human-First Technical Markdown originated in discussions about bringing the useful qualities of classic technical publishing into modern repository documentation. The initial synthesis predates this package. This version reconstructs and operationalises those principles; it is not a verbatim recovery of an earlier skill file.

## Editorial lineage

The following are influences, not claims that each publisher uses a single uniform methodology. The goal is to extract transferable principles rather than reproduce protected prose or a house style.

| Tradition | Transferable quality |
| --- | --- |
| Sams Teach Yourself | Deliberate progression from concepts to working competence |
| O'Reilly technical books | Depth, specificity and respect for technically curious readers |
| For Dummies and The Complete Idiot's Guide | Accessibility, reassurance and practical context |
| The Missing Manual | Useful details and operational knowledge official references can omit |
| Head First | Mental models, examples and helpful visual explanation (a later tradition, not a 1990s series) |
| ASD-STE100 | Consistency and clarity of technical instructions, without imposing its controlled vocabulary wholesale |
| GOV.UK content design | Plain language, user needs and navigability |
| Jeff Atwood's Coding Horror | Curiosity, technically grounded narrative and an engineer's human voice |

Further reading: [ASD Simplified Technical English](https://www.asd-ste100.org/), [GOV.UK content design guidance](https://www.gov.uk/guidance/content-design), [Coding Horror](https://blog.codinghorror.com/). These are background influences, not evidence that the skill conforms to an external standard.

## Case study: guiHTOP Rust / Qt port

The original editorial experiment was applied to the root README, native README and port audit of the Rust / Qt branch. They demonstrate three different document roles: orientation, operational guide and engineering evidence ledger.

- [Fork root README](https://github.com/h4rm0n1c/guiHTOP/blob/rust-qt/README.md): clear separation of Electron and native instructions, task-specific commands, operational safety notes.
- [Fork native README](https://github.com/h4rm0n1c/guiHTOP/blob/rust-qt/native/README.md): three execution modes, platform prerequisites, expected outcomes, an architecture diagram, platform-specific service instructions and a parity checklist.
- [Fork port audit](https://github.com/h4rm0n1c/guiHTOP/blob/rust-qt/native/PORT-AUDIT.md): subsystem-based findings, links to implementation, explicit distinction between builds and live validation, and open gaps.
- [Upstream native README](https://github.com/an80sPWNstar/guiHTOP/blob/an80sPWNstar/rust-ification/native/README.md): verified on 10 December 2026 to have the same Git blob SHA as the fork's native README, `262d6455876bfc0dd80ef58c043f1ecc1d60c15d`. This verifies upstream branch inclusion of that file; it does not establish a merge into the default branch or quantify reader outcomes.

The examples are linked rather than copied. Branch links may evolve; the blob hash records the exact file identity at verification. The evidence supports adoption of the rewritten native README, not a controlled evaluation of the style or its performance across agents.

## Source-based follow-up

The initial package underrepresented the visual and instructional craft of its influences. The [publishing studio](publishing-studio.md) now records specific techniques observed in samples, including Sams' differentiated listings and output, Dummies' visual cues, and Coding Horror's screenshot-led walkthrough. It distinguishes directly inspected material from publisher descriptions and translates the techniques into modern Markdown. This remains an editorial synthesis, not a controlled reader study.

## Primary-source study (research revision)

The [field notes](source-study.md) record the passages and available page images inspected on 10 December 2026, including their evidence limits. The revision translates them into dual reading routes, complete worked examples and companion files, optional prerequisite and expert layers, explanatory figures and exact reference material. The example in the distribution repository is a deterministic synthetic counter exercise. It is not evidence of human comprehension or a cross-agent benchmark.

## Packaging

The skill uses the [Agent Skills specification](https://agentskills.io/specification): a named directory containing `SKILL.md` with YAML frontmatter and optional supporting references. No agent-specific tools, executable scripts, or network permissions are required by the skill itself. Agents may use their own repository inspection and validation tools when authorised.
