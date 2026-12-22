<h1 align="center">Human-First Technical Markdown</h1>

<p align="center"><strong>Technical books taught us how to explore. Let's bring that craft to GitHub.</strong></p>

<p align="center">
  <a href="https://agentskills.io/"><img src="assets/badge-format.svg" alt="Format: Agent Skills"></a>
  <a href="#quick-start"><img src="assets/badge-runtime.svg" alt="Runtime: none"></a>
  <a href="#project-status"><img src="assets/badge-edition.svg" alt="Edition 08: initial"></a>
  <a href="https://github.com/h4rm0n1c/human-first-technical-markdown/stargazers"><img src="https://img.shields.io/github/stars/h4rm0n1c/human-first-technical-markdown?style=flat&amp;color=176c69" alt="GitHub stars"></a>
</p>

<p align="center">
  <a href="#quick-start"><strong>Quick start</strong></a> · <a href="#reading-room">Explore</a> · <a href="#features">Features</a> · <a href="skills/human-first-technical-markdown/SKILL.md">Skill</a> · <a href="https://github.com/h4rm0n1c/human-first-technical-markdown/issues">Feedback</a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/reading-room-dark.svg">
  <img src="assets/reading-room-light.svg" alt="Original illustrated reading room masthead: Read. Reason. Experiment.">
</picture>

Give a coding agent a program and ask it to explain a result. Can the reader predict what will happen when they change one input?

Human-First Technical Markdown is a portable agent skill for writing and illustrating technical publications. It brings the worked examples, visual landmarks and exact reference material of a good technical book into the repository beside the code.

## Quick start

Install the complete skill directory in the project you want to document. No runtime, service or API key is needed by the skill itself.

From the target project's root, with Git and a POSIX shell, assuming the sibling clone and destination skill directory do not already exist:

```sh
git clone --branch main https://github.com/h4rm0n1c/human-first-technical-markdown.git ../human-first-technical-markdown
mkdir -p .agents/skills
cp -R ../human-first-technical-markdown/skills/human-first-technical-markdown .agents/skills/
```

<details>
<summary><strong>Using another coding agent?</strong></summary>

The skill follows the [Agent Skills format](https://agentskills.io/). Consult the client-specific installation and discovery instructions for [Codex](https://developers.openai.com/codex/skills), [Claude Code](https://code.claude.com/docs/en/skills), or [OpenCode](https://opencode.ai/docs/skills/). Select the appropriate project skill location rather than assuming every client uses the same path.

</details>

Confirm the agent has discovered the skill, then ask it to work on a real document:

> Apply human-first-technical-markdown. Inspect the implementation and evidence first. Design a distinctive repository lobby and a coherent wider publication. Preserve exact facts and references. Compose, render and refine the graphics, then review all six quality dimensions.

## Reading room

<p align="center"><em>Open a chapter. Each cover leads to a real document.</em></p>

<p align="center">
  <a href="docs/the-drawing-and-the-window.md"><img src="assets/cover-window.svg" width="210" alt="Workshop 01: The drawing and the window"></a>
  <a href="docs/reading-a-counter.md"><img src="assets/cover-counter.svg" width="210" alt="Workshop 02: Reading a counter"></a>
  <a href="skills/human-first-technical-markdown/references/publishing.md"><img src="assets/cover-publishing.svg" width="210" alt="Field guide: The art of the repository"></a>
</p>

<p align="center"><sub><a href="docs/the-drawing-and-the-window.md">01 · SVG coordinates</a> &nbsp;|&nbsp; <a href="docs/reading-a-counter.md">02 · Telemetry rates</a> &nbsp;|&nbsp; <a href="skills/human-first-technical-markdown/references/publishing.md">Field guide · Publishing</a></sub></p>

**Start with [Eight ways into one small panic](skills/human-first-technical-markdown/references/influences.md).** One lost Git commit, explained eight ways, by the traditions this skill learned from.

**Try the [GitHub demonstrations](skills/human-first-technical-markdown/references/publishing.md#the-github-medium).** Switch between day and night artwork, reveal two possible histories and open the markup behind each example.

## Features

| | What the skill brings to a publication |
| :---: | :--- |
| <img src="assets/icon-evidence.svg" width="25" alt=""> | **Engineering fidelity.** Exact mechanisms, conditions, reproducible commands and primary-source links. |
| <img src="assets/icon-discovery.svg" width="25" alt=""> | **Discovery.** Explanations, experiments and practical knowledge that help readers reason independently. |
| <img src="assets/icon-art.svg" width="25" alt=""> | **Art direction.** A distinctive visual identity, editorial composition and graphics refined through actual-size proofs. |
| <img src="assets/icon-portal.svg" width="25" alt=""> | **GitHub fluency.** Native visual details, demonstrations, meaningful badges and clear routes into the project. |
| <img src="assets/icon-review.svg" width="25" alt=""> | **Independent quality gates.** Technical truth, intellect, pedagogy, aesthetics, voice and navigation assessed separately. |

### A little discovery

Your network monitor reports 1,600 bytes. Is the interface busy? The number alone cannot tell you. A counter is a total; it takes a second observation and an interval to measure an average rate.

![Two observations, 1,000 and 1,600 bytes, separated by two seconds: an average rate of 300 bytes per second.](assets/counter-rate.svg)

*The line between the observations gives the average rate, not the actual path taken between them.*

The [complete telemetry lesson](docs/reading-a-counter.md) explores that distinction, reset and wrap conditions, a runnable [companion program](examples/counter_rate.py) and a variation to try. Try changing the interval while keeping both readings fixed. Which part of the graph changes?

## Under the cover

Think of the last technical page that lost you. Which of these were you asking? Follow it to see how the books on that shelf would answer.

| You were asking | Taken from the shelf |
| --- | --- |
| [How do I do it?](skills/human-first-technical-markdown/references/influences.md#how-do-i-do-it) | **Sams Teach Yourself** |
| [Am I the only one lost?](skills/human-first-technical-markdown/references/influences.md#am-i-the-only-one-lost) | **For Dummies** |
| [What does that word mean?](skills/human-first-technical-markdown/references/influences.md#what-does-that-word-mean) | **The Complete Idiot's Guide** |
| [Why is it like this?](skills/human-first-technical-markdown/references/influences.md#why-is-it-like-this) | **Oxford Very Short Introductions** |
| [What does it look like?](skills/human-first-technical-markdown/references/influences.md#what-does-it-look-like) | **DK Big Ideas Simply Explained** |
| [What exactly does it do?](skills/human-first-technical-markdown/references/influences.md#what-exactly-does-it-do) | **O'Reilly** |
| [What did nobody tell me?](skills/human-first-technical-markdown/references/influences.md#what-did-nobody-tell-me) | **The Missing Manual** |
| [Do I really understand it?](skills/human-first-technical-markdown/references/influences.md#do-i-really-understand-it) | **Feynman technique** |

Controlled technical language handles precision; natural explanatory prose carries context, insight and curiosity. Beauty matters independently of either. The [design charter](skills/human-first-technical-markdown/references/charter.md) explains the contribution of each influence.

| Document | Inside |
| --- | --- |
| [The eight influences](skills/human-first-technical-markdown/references/influences.md) | One subject, eight treatments, and the move behind each |
| [Charter](skills/human-first-technical-markdown/references/charter.md) | The agreed method and independent quality gates |
| [Source shelf](skills/human-first-technical-markdown/references/sources.md) | Actual editions, page observations and limitations |
| [Publishing field guide](skills/human-first-technical-markdown/references/publishing.md) | Repository composition, editorial devices, visual proofing and GitHub examples |
| [Review protocol](skills/human-first-technical-markdown/references/review.md) | How to evaluate publications and regenerate the skill |
| [Art direction](docs/art-direction.md) | The artwork and its proofing record |

<details>
<summary><strong>Repository anatomy</strong></summary>

```text
skills/human-first-technical-markdown/
  SKILL.md             Agent instructions
  references/         Influences, charter, sources, publishing and review
  assets/             Figures and badges used by the portable guides
docs/                  Specimens and art direction
examples/              Companion files
assets/                Editable SVGs
scripts/               Influence check for maintainers
AGENTS.md              Research workflow
CONTRIBUTING.md        Feedback and review
```

</details>

## Project status

> [!NOTE]
> Edition 08 is the initial public baseline on `main` (version 0.1.0). The small graphics have been rendered and inspected locally. Full hosted rendering across themes and widths, independent aesthetic review and comparative agent trials remain outstanding. A distribution license has not yet been chosen.

The earlier Rust/Qt [guiHTOP README](https://github.com/an80sPWNstar/guiHTOP/blob/an80sPWNstar/rust-ification/native/README.md) reached upstream unchanged at the time of verification. Its [port audit](https://github.com/h4rm0n1c/guiHTOP/blob/rust-qt/native/PORT-AUDIT.md) distinguished cross-build from live-platform evidence. That is encouraging adoption, not a general effectiveness study.

See the [initial release notes](RELEASE.md), [edition archive](docs/editions.md), and [contribution guide](CONTRIBUTING.md). The seven research branches remain accessible at their original tips for historical comparison; `main` is the maintained baseline.

<p align="center"><img src="assets/colophon.svg" alt="" width="600"></p>
<p align="center"><sub>THE TECHNICAL READING ROOM / EDITION 08<br>
<a href="https://github.com/h4rm0n1c/human-first-technical-markdown/graphs/contributors">Contributors</a> · <a href="https://github.com/h4rm0n1c/human-first-technical-markdown/issues">Issues</a> · <a href="https://github.com/h4rm0n1c/human-first-technical-markdown/commits/main/">Edition history</a><br>
Read with curiosity. Leave able to do something.</sub></p>
