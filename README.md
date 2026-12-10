# Human-First Technical Markdown

**The craft of the technical book, made native to the repository.**

An agent skill for writing and designing technical publications that are beautiful, intellectually substantial, practical and grounded in engineering evidence.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/reading-room-dark.svg">
  <img src="assets/reading-room-light.svg" alt="An editorial illustration of a coordinate plate, a curve and a printed volume, with the words Read, reason, experiment.">
</picture>

[Install](#install) · [Open a chapter](#the-reading-room) · [Explore the method](#what-makes-it-different) · [Read the skill](skills/human-first-technical-markdown/SKILL.md)

## The reading room

The best demonstration of a publishing skill is a publication. Pick up one of these original specimens; each cover opens its chapter.

<p align="center">
  <a href="docs/the-drawing-and-the-window.md"><img src="assets/cover-window.svg" width="222" alt="Workshop 01: The drawing and the window."></a>
  <a href="docs/reading-a-counter.md"><img src="assets/cover-counter.svg" width="222" alt="Workshop 02: Reading a counter."></a>
  <a href="skills/human-first-technical-markdown/references/publishing.md"><img src="assets/cover-publishing.svg" width="222" alt="Field guide: The art of the repository."></a>
</p>

[01 · SVG coordinates](docs/the-drawing-and-the-window.md) · [02 · Telemetry rates](docs/reading-a-counter.md) · [Field guide · Repository publishing](skills/human-first-technical-markdown/references/publishing.md)

The two workshops include editable examples and a way to test your understanding. The field guide examines the design of technical books and GitHub repositories. These are authored specimens of the method, not a controlled agent benchmark.

## A small discovery

A network interface has transferred 1,600 bytes. Is that fast or slow?

On its own, the number tells us nothing about speed. A second reading, taken at a known interval, turns a running total into an average rate over that interval.

![A plotted counter increases from 1,000 to 1,600 bytes over two seconds. The slope is 300 bytes per second.](assets/counter-rate.svg)

*The slope between the observations, not their height, is the average rate. A counter that resets requires different treatment from one that stands still.*

That distinction is the beginning of [a complete, runnable chapter](docs/reading-a-counter.md), not just a definition. It demonstrates what the skill asks for: a question worth answering, a visible mechanism, exact conditions, an experiment and a route back to the reference.

## Install

The skill is a self-contained Markdown directory in the [Agent Skills format](https://agentskills.io/). It has no runtime dependencies. Install the whole directory so the agent can consult its references.

From the root of the project you want to document, using Git and a POSIX shell (the sibling clone and destination skill directory must not already exist):

```sh
git clone --branch fresh-synthesis-v6 https://github.com/h4rm0n1c/human-first-technical-markdown.git ../human-first-technical-markdown
mkdir -p .agents/skills
cp -R ../human-first-technical-markdown/skills/human-first-technical-markdown .agents/skills/
```

For other compatible agents, use the project skill location described in their documentation: [Codex](https://developers.openai.com/codex/skills), [Claude Code](https://code.claude.com/docs/en/skills), or [OpenCode](https://opencode.ai/docs/skills/). Ask the agent to confirm discovery of the skill.

> Apply human-first-technical-markdown to our repository. Inspect the real implementation and documentation, preserve all technical facts and reference links, then design the README as the project's distinctive lobby and the rest of the material as a coherent publication. Verify the result and tell me which quality gates remain open.

For a small correction, request a local edit instead of a redesign.

## What makes it different

A technical publication should reward a reader's curiosity as well as answer their questions. The method combines the progression of **Sams Teach Yourself**, the warmth of **For Dummies**, the contextual accessibility of **The Complete Idiot's Guide**, the intellectual elegance of **Oxford Very Short Introductions**, the visual storytelling of **DK Big Ideas Simply Explained**, the engineering depth of **O'Reilly**, the practical insight of **The Missing Manual**, and the explanatory discipline of the **Feynman technique**.

Controlled technical language underpins natural explanatory language. Aesthetics is an independent deliverable, not a by-product of readability. A beautifully illustrated but inaccurate guide fails just as surely as a correct guide that nobody wants to open.

| Inside the method | What it contains |
| --- | --- |
| [The charter](skills/human-first-technical-markdown/references/charter.md) | The eight influences, both registers, the six independent quality dimensions and the regeneration contract |
| [The source shelf](skills/human-first-technical-markdown/references/sources.md) | Edition-level observations, research boundaries and primary references |
| [The art of the repository](skills/human-first-technical-markdown/references/publishing.md) | Visual identity, modern repository techniques, teaching patterns and the README as a lobby |
| [Review the publication](skills/human-first-technical-markdown/references/review.md) | Factual, instructional, aesthetic and navigation tests |
| [The art direction](docs/art-direction.md) | How the specimens and covers in this repository were designed |

## A publication that learns from itself

The earlier Rust/Qt guiHTOP documentation experiment reached upstream: the [native README](https://github.com/an80sPWNstar/guiHTOP/blob/an80sPWNstar/rust-ification/native/README.md) matched the rewritten file at the time of verification. Its [port audit](https://github.com/h4rm0n1c/guiHTOP/blob/rust-qt/native/PORT-AUDIT.md) distinguished build evidence from live-platform testing. That is historical adoption, not proof of general effectiveness.

This repository is the next experiment. Its own defects are evidence about the skill, not excuses to polish the README by hand forever. Each research revision is generated afresh from the accumulated findings, not grown by layering new rules onto yesterday's prompt. [Read the contributor instructions](AGENTS.md) for the process.

This branch is a research candidate. Hosted light/dark and narrow-screen inspection, human aesthetic acceptance and comparative agent trials are still open; no distribution license has been chosen.

---

*Read with curiosity. Leave able to do something.*
