<h1 align="center">Human-First Technical Markdown</h1>

<p align="center"><strong>The craft of the technical book, made native to GitHub.</strong></p>

<p align="center">
  <a href="https://agentskills.io/"><img src="assets/badge-format.svg" alt="Format: Agent Skills"></a>
  <a href="#quick-start"><img src="assets/badge-runtime.svg" alt="Runtime: none"></a>
  <a href="#project-status"><img src="assets/badge-edition.svg" alt="Edition 07: research"></a>
  <a href="https://github.com/h4rm0n1c/human-first-technical-markdown/stargazers"><img src="https://img.shields.io/github/stars/h4rm0n1c/human-first-technical-markdown?style=flat-square&amp;color=176c69" alt="GitHub stars"></a>
</p>

<p align="center">
  <a href="#quick-start"><strong>Quick start</strong></a> ·
  <a href="#features">Features</a> ·
  <a href="#reading-room">Reading room</a> ·
  <a href="skills/human-first-technical-markdown/SKILL.md">Skill</a> ·
  <a href="https://github.com/h4rm0n1c/human-first-technical-markdown/issues">Feedback</a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/reading-room-dark.svg">
  <img src="assets/reading-room-light.svg" alt="Illustrated technical reading room: Read. Reason. Experiment.">
</picture>

An agent skill for turning engineering knowledge into publications people **want** to read. It combines the intellectual substance, teaching craft and aesthetics of excellent technical books with the capabilities and visual character of modern repository documentation.

## Quick start

Install the complete skill directory in your target project. It consists of Markdown and references; there is no runtime, service or API key.

From the target project's root, with Git and a POSIX shell, assuming the destination directories do not already exist:

```sh
git clone --branch fresh-synthesis-v7 https://github.com/h4rm0n1c/human-first-technical-markdown.git ../human-first-technical-markdown
mkdir -p .agents/skills
cp -R ../human-first-technical-markdown/skills/human-first-technical-markdown .agents/skills/
```

<details>
<summary><strong>Using a different coding agent?</strong></summary>

Use the client-specific project skill location instead of `.agents/skills/`. Consult the current discovery and installation instructions for [Codex](https://developers.openai.com/codex/skills), [Claude Code](https://code.claude.com/docs/en/skills) or [OpenCode](https://opencode.ai/docs/skills/). The skill uses the [Agent Skills format](https://agentskills.io/); client behavior and support may vary. Restart or refresh the client if required by its documentation.

</details>

Ask the agent to confirm it has discovered the skill, then try it:

> Apply human-first-technical-markdown to this repository. Inspect the implementation and evidence before writing. Design the README as a memorable project lobby and the documentation as a coherent publication. Preserve exact technical facts and references; review all six quality dimensions.

## Features

| | Capability |
| :---: | :--- |
| <img src="assets/icon-evidence.svg" width="25" alt=""> | **Engineering fidelity** — Preserve mechanisms, constraints, commands, test evidence and citations. |
| <img src="assets/icon-discovery.svg" width="25" alt=""> | **Teaching that transfers** — Build understanding through explanations, annotated figures and experiments. |
| <img src="assets/icon-art.svg" width="25" alt=""> | **Art direction** — Design both the large composition and the little details that make a publication distinctive. |
| <img src="assets/icon-portal.svg" width="25" alt=""> | **Repository fluency** — Compose GitHub-native lobbies, demonstrations, badges, navigation and routes to deeper documentation. |
| <img src="assets/icon-review.svg" width="25" alt=""> | **Independent review** — Assess accuracy, understanding, teaching, aesthetics, voice and navigation separately. |

## Reading room

<p align="center"><em>Three doors into the method. Each illustrated cover opens a real document.</em></p>

<p align="center">
  <a href="docs/the-drawing-and-the-window.md"><img src="assets/cover-window.svg" width="210" alt="Workshop 01: The drawing and the window"></a>
  <a href="docs/reading-a-counter.md"><img src="assets/cover-counter.svg" width="210" alt="Workshop 02: Reading a counter"></a>
  <a href="skills/human-first-technical-markdown/references/publishing.md"><img src="assets/cover-publishing.svg" width="210" alt="Field guide: The art of the repository"></a>
</p>

<p align="center"><sub><a href="docs/the-drawing-and-the-window.md">01 · SVG coordinates</a> &nbsp;|&nbsp; <a href="docs/reading-a-counter.md">02 · Telemetry rates</a> &nbsp;|&nbsp; <a href="skills/human-first-technical-markdown/references/publishing.md">Field guide · Publishing</a></sub></p>

The chapters contain original illustrations, precise reference material and editable examples. They are authored specimens of the method, not outputs of a controlled comparison between agents.

### A little demonstration

A cumulative counter reports 1,600 bytes. How quickly is the interface transferring data?

Not enough information. The total tells you how much has happened; a second reading and a measured interval let you calculate an average rate.

![Two counter observations at 0 and 2 seconds show a change of 600 bytes, or an average rate of 300 bytes per second.](assets/counter-rate.svg)

*The slope of the line joining the observations is the average rate. It does not reveal the traffic pattern between them.*

The [full lesson](docs/reading-a-counter.md) develops this distinction into a working example, explains resets and invalid intervals, and ends with an experiment. The [companion program](examples/counter_rate.py) is the modern equivalent of a book's example disk.

## Under the cover

The method draws on eight distinct influences: **Sams Teach Yourself**, **For Dummies**, **The Complete Idiot's Guide**, **Oxford Very Short Introductions**, **DK Big Ideas Simply Explained**, **O'Reilly**, **The Missing Manual**, and the **Feynman technique**.

Controlled technical language underpins natural explanatory language. Precise operational instructions coexist with curiosity, context, humour and sustained reasoning. Beauty is a goal in its own right. The [charter](skills/human-first-technical-markdown/references/charter.md) explains what each influence contributes and why.

| Document | Purpose |
| --- | --- |
| [Design charter](skills/human-first-technical-markdown/references/charter.md) | The intellectual and aesthetic foundations |
| [Source shelf](skills/human-first-technical-markdown/references/sources.md) | Actual editions, page observations and research limits |
| [Publishing field guide](skills/human-first-technical-markdown/references/publishing.md) | Composition, pedagogy and GitHub design patterns |
| [Review protocol](skills/human-first-technical-markdown/references/review.md) | Six independent gates and the recursive evaluation method |
| [Art direction](docs/art-direction.md) | The visual language used here |

<details>
<summary><strong>Repository anatomy</strong></summary>

```text
skills/human-first-technical-markdown/
  SKILL.md             Core instructions
  references/         Charter, evidence, publishing and review
docs/                  Illustrated specimens and art direction
examples/              Editable companion examples
assets/                Original artwork and repository furniture
AGENTS.md              Research and regeneration instructions
CONTRIBUTING.md        Review and feedback routes
```

</details>

## Project status

> [!NOTE]
> Edition 07 is a research branch, not a validated release. Hosted light/dark and narrow-screen review, human aesthetic acceptance and comparative agent trials remain open. A distribution license has not yet been selected.

An earlier Rust/Qt [guiHTOP README](https://github.com/an80sPWNstar/guiHTOP/blob/an80sPWNstar/rust-ification/native/README.md) reached upstream unchanged at the time of verification; the associated [port audit](https://github.com/h4rm0n1c/guiHTOP/blob/rust-qt/native/PORT-AUDIT.md) separated build and live-platform evidence. That is historical adoption, not proof of general performance.

This repository is its own specimen. If it disappoints, the deficiency feeds back into the skill; each research branch is a fresh synthesis of the accumulated knowledge. See [contributing](CONTRIBUTING.md) and [compare this edition with the previous one](https://github.com/h4rm0n1c/human-first-technical-markdown/compare/fresh-synthesis-v6...fresh-synthesis-v7).

<p align="center"><img src="assets/colophon.svg" alt="" width="600"></p>

<p align="center"><sub>THE TECHNICAL READING ROOM &nbsp; / &nbsp; EDITION 07<br>
<a href="https://github.com/h4rm0n1c/human-first-technical-markdown/graphs/contributors">Contributors</a> · <a href="https://github.com/h4rm0n1c/human-first-technical-markdown/issues">Issues</a> · <a href="https://github.com/h4rm0n1c/human-first-technical-markdown/commits/fresh-synthesis-v7/">Edition history</a><br>
Read with curiosity. Leave able to do something.</sub></p>
