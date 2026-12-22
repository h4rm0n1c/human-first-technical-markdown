<p align="center"><img src="assets/icon-evidence.svg" width="25" alt=""><br>
<sub>READING ROOM &nbsp; / &nbsp; MAINTAINERS</sub></p>

<h1 align="center">Developing the publication</h1>

<p align="center"><a href="#research-editions">Research editions</a> · <a href="#visual-evidence">Visual evidence</a> · <a href="#sources">Sources</a></p>

Read the portable [skill](skills/human-first-technical-markdown/SKILL.md), [charter](skills/human-first-technical-markdown/references/charter.md), [source ledger](skills/human-first-technical-markdown/references/sources.md) and [review protocol](skills/human-first-technical-markdown/references/review.md).

## Research editions

User feedback on this repository is diagnostic evidence about the skill. Identify the underlying capability or application failure. Repair the passage that failed. Rewrite the whole tree only when its structure is at fault.

Four rules keep the repository a reflection of the skill:

1. **Show it, then name it.** Every technique the skill asks for needs a passage here that performs it, with a link from the instruction to the passage.
2. **Teach something other than this project.** Examples explain Git, SVG or a byte counter. A page about how well this repository demonstrates itself has nothing left to demonstrate.
3. **Talk to the visitor.** Put review status in [Project status](README.md#project-status) and proofing notes in [art direction](docs/art-direction.md). Keep both out of the lessons.
4. **Account for the influences.** Run the check below before and after a rewrite.

```sh
python3 scripts/check_influences.py
```

The check catches a lost influence. It cannot tell you whether a passage is any good. For that, give the page to someone who has not seen the project and ask what they can now do.

`main` is the maintained public baseline. The seven branches in the [edition archive](docs/editions.md) are retired, logically read-only historical snapshots: do not commit to, merge from, rename, delete or rewrite their refs without explicit owner authorization. Start new research from the current `main` in a new branch. Promote an accepted edition to `main` only with owner approval; keep publication and version metadata in sync.

## Visual evidence

Design graphics as part of the publication, proof them at intended display size and revise from the rendered results. Keep evidence of checks and disclose limitations. A local preview is not GitHub-hosted verification; an authored specimen is not an independent agent trial.

## Sources

Respect the eight canonical influences, two registers, six independent gates and traceable references. Keep the uploaded books private; do not reproduce their protected art or assign an unchosen license.

<p align="center"><img src="assets/colophon.svg" width="400" alt=""></p>

<p align="center"><a href="README.md#reading-room">Reading room</a> · <a href="CONTRIBUTING.md">Feedback and contributions →</a></p>
