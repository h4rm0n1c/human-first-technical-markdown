# Human-First Technical Markdown

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/lobby-dark.svg">
  <img src="assets/lobby-light.svg" alt="Original editorial artwork: a sequence of overlapping illustrated pages progresses from a diagram to a working example and an annotated result.">
</picture>

**An agent skill for technical publications worth reading.** It helps coding agents write and design documentation with the intellectual depth, practical teaching and visual craft of excellent computer books, while preserving engineering evidence.

[Install the skill](#install) · [See it in practice](#see-the-difference) · [Explore the reading room](#the-reading-room)

## See the difference

Consider this deliberately plain description of a telemetry collector:

> The rate is calculated from two samples. Invalid samples return an unavailable value.

It is short and technically plausible, but it leaves the reader to discover the important distinction alone. Here is a small editorial treatment of the same idea:

> A counter tells you how much has happened, not how fast it is happening. Take two readings, subtract the earlier one from the later one, then divide by elapsed time. If the counter decreases or time does not advance, this example reports no rate rather than inventing one.

![Two samples, 1,000 bytes at zero seconds and 1,600 at two seconds, give a difference of 600 bytes over two seconds and a rate of 300 bytes per second.](assets/counter-rate.svg)

A reader can now try the calculation, understand the failure condition and predict another case. The [complete illustrated lesson](docs/reading-a-counter.md) includes a runnable Python example and a workshop. This is an authored specimen, not a measured comparison of two agents.

## Install

The skill consists of Markdown instructions and supporting references, in the [Agent Skills](https://agentskills.io/) format. The complete directory is the installation unit; no runtime is required.

From the root of your target project, using a POSIX shell and Git, with the sibling clone and destination skill directory not already present:

```sh
git clone --branch readme-lobby-v5 https://github.com/h4rm0n1c/human-first-technical-markdown.git ../human-first-technical-markdown
mkdir -p .agents/skills
cp -R ../human-first-technical-markdown/skills/human-first-technical-markdown .agents/skills/
```

For another compatible client, choose its applicable project skill directory. See the [Codex](https://developers.openai.com/codex/skills), [Claude Code](https://code.claude.com/docs/en/skills) and [OpenCode](https://opencode.ai/docs/skills/) instructions for discovery and installation details.

Ask your agent to identify the installed skill and try it on a real document:

> Apply human-first-technical-markdown to this project's README. Inspect the implementation and tests first. Preserve the technical details and references. Design the README as the entrance to the project, with a distinctive visual identity and useful routes into the documentation. Review all six quality dimensions and disclose what you cannot verify.

For a smaller edit, request a local revision instead of a redesign. This research branch has not yet passed comparative agent trials.

## The reading room

Choose a subject that interests you. The skill's charter defines the method; the other rooms show how it works, what inspired it and how to evaluate it.

| Explore | What you will find |
| --- | --- |
| [Illustrated workshop: The drawing and the window](docs/the-drawing-and-the-window.md) | A visual explanation of SVG scaling, exact reference and an editable companion example |
| [Illustrated workshop: Reading a counter](docs/reading-a-counter.md) | A small working telemetry lesson and an exercise |
| [The design charter](skills/human-first-technical-markdown/references/charter.md) | The eight influences, two language registers and six independent quality dimensions |
| [The source shelf](skills/human-first-technical-markdown/references/corpus-study.md) | Actual book editions, page references, observations and research limitations |
| [The publishing studio](skills/human-first-technical-markdown/references/publishing-studio.md) | Art direction, prose, illustration and instructional design |
| [The README lobby](skills/human-first-technical-markdown/references/readme-lobby.md) | GitHub presentation patterns, repository survey and renderer affordances |
| [Art direction](docs/art-direction.md) | The visual identity and illustration conventions used in this repository |
| [The acceptance protocol](skills/human-first-technical-markdown/references/acceptance.md) | How to judge the results and protect the method against regression |

## The idea behind the skill

The books we remember did more than convey information. They made unfamiliar subjects inviting. A thoughtful illustration drew the eye; an unexpected detail rewarded curiosity; a worked example made a new concept tangible. Their authors gave readers both a route to understanding and a book to consult later.

Eight influences make up the method: **Sams Teach Yourself**, **For Dummies**, **The Complete Idiot's Guide**, **Oxford Very Short Introductions**, **DK Big Ideas Simply Explained**, **O'Reilly**, **The Missing Manual**, and the **Feynman technique**. They contribute distinct strengths. The charter explains each one, including aesthetic qualities and why they matter.

The two language registers sit alongside this synthesis: controlled technical language where precise instructions and conditions matter, natural explanatory language where understanding, context and curiosity matter. Beauty is a deliverable in its own right. Technical fidelity, intellectual quality, pedagogy, aesthetics, editorial character and navigation are all independently assessed.

## Where the project stands

The original experiment was the Rust/Qt port of guiHTOP. The revised [native README](https://github.com/an80sPWNstar/guiHTOP/blob/an80sPWNstar/rust-ification/native/README.md) appeared unchanged upstream at the time of verification. Its [port audit](https://github.com/h4rm0n1c/guiHTOP/blob/rust-qt/native/PORT-AUDIT.md) distinguishes build evidence from live-platform evidence. This is encouraging historical adoption, not a reader trial.

This repository is a specimen of its own method. The [skill instructions](skills/human-first-technical-markdown/SKILL.md) and [contributor instructions](AGENTS.md) preserve its purpose. This revision is a candidate for review, not a validated benchmark. Actual hosted visual review and comparative agent trials are outstanding; a distribution license has not yet been selected.

---

*Technical knowledge should be worth opening a book for.*
