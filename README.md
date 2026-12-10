# Human-First Technical Markdown

![Original illustration: an open book with a plotted coordinate grid on one page and a stylised lighthouse on the other, suggesting the connection between exact knowledge and visual imagination.](assets/editorial-mark.svg)

*Technical knowledge worth opening a book for.*

Think of the computer books you once opened out of curiosity. A distinctive illustration caught your eye; an explanation drew you into a new idea; a worked example got you to the keyboard. Years later, the same book was still useful as a reference.

This is an agent skill for bringing that experience to today's technical publications. The objective is not just documentation that is correct or easy to skim. It is **engineering knowledge that is beautiful, comprehensible, intellectually substantial and practical**.

[Install the skill](#install) · [Read a specimen chapter](docs/the-drawing-and-the-window.md) · [Explore the source shelf](skills/human-first-technical-markdown/references/corpus-study.md)

---

## A technical page has more than one job

A new reader needs a route to understanding. An experienced reader needs a route to the precise detail. Both deserve an inviting publication rather than an undifferentiated wall of text.

Imagine an SVG image in a window that is twice as wide as it is tall. What happens to a square drawing? Does it stretch, stay centred, or disappear beyond the window?

![Three viewports with the same square artwork: meet fits the whole drawing, slice fills the viewport by clipping, none stretches it.](assets/viewport-comparison.svg)

*Figure 1. One drawing, three ways to fit the window. The choice is a property of the coordinate transform, not of the drawing itself.*

[The drawing and the window](docs/the-drawing-and-the-window.md) takes that little question and develops it into a worked example, exact explanation, reference and experiment. The figure is original and the technical account links directly to the SVG specification. This is a small specimen, not proof that every agent will produce equivalent work.

## The bookshelf behind the method

Eight traditions contribute different strengths. None is interchangeable with another.

| Influence | What it contributes |
| --- | --- |
| Sams Teach Yourself | The rhythm of attainable discoveries and a persistent visual identity |
| For Dummies | A welcoming, witty and navigable technical reference |
| The Complete Idiot's Guide | Context, questions, terminology and misconceptions |
| Oxford Very Short Introductions | Intellectual depth and understated editorial elegance |
| DK Big Ideas Simply Explained | Explanatory art, conceptual maps and bold visual composition |
| O'Reilly | Engineering precision and real examples |
| The Missing Manual | Practical knowledge, expertise-specific routes and polished visual guidance |
| Feynman technique | Explanations reconstructed from genuine understanding |

Our [design charter](skills/human-first-technical-markdown/references/charter.md) describes what and why, including aesthetics as an independent goal. The [source shelf](skills/human-first-technical-markdown/references/corpus-study.md) records actual editions, pages, findings and limits. The project uses controlled technical language underneath natural explanatory language, with reference links and source evidence as integral parts of the work.

## Install

This branch is a research revision. Install the complete skill directory, including its references, in the project your agent will work on. The skill itself is Markdown; it requires no runtime.

From the project root, if Git is installed and the sibling destination does not already exist:

```sh
git clone --branch canonical-v4 https://github.com/h4rm0n1c/human-first-technical-markdown.git ../human-first-technical-markdown
mkdir -p .agents/skills
cp -R ../human-first-technical-markdown/skills/human-first-technical-markdown .agents/skills/
```

For Claude Code or OpenCode substitute the applicable directory. Refer to your installed agent's documentation for current skill discovery.

Start a session and ask it to identify the skill and read the charter before applying it.

> Apply human-first-technical-markdown to this project's documentation. Inspect the implementation and tests. Design the reading experience, preserve exact technical details and primary-source links, and independently assess all six quality dimensions. Verify what you can and explain what remains unverified.

For a small edit, ask for a local revision instead of a redesign.

## The workshop

- [The drawing and the window](docs/the-drawing-and-the-window.md) — a new illustrated conceptual chapter.
- [Reading a counter](docs/reading-a-counter.md) — the earlier runnable telemetry lesson.
- [Publishing studio](skills/human-first-technical-markdown/references/publishing-studio.md) — composition and teaching patterns.
- [Acceptance protocol](skills/human-first-technical-markdown/references/acceptance.md) — six independent gates and regression method.
- [The skill itself](skills/human-first-technical-markdown/SKILL.md) — the portable agent instructions.

## Work on this publication

An earlier documentation experiment was the Rust/Qt port of guiHTOP. The revised [native README](https://github.com/an80sPWNstar/guiHTOP/blob/an80sPWNstar/rust-ification/native/README.md) was verified on the upstream branch at the time of the experiment. Its [port audit](https://github.com/h4rm0n1c/guiHTOP/blob/rust-qt/native/PORT-AUDIT.md) differentiates build and live-platform evidence. Upstream inclusion is encouraging, but not a reader trial.

This repository is a specimen of its own method. [Contributor instructions](AGENTS.md) protect the agreed requirements from gradual erosion. The research revision still needs comparative agent trials and independent review of the rendered aesthetic. Earlier versions remain in git history.

*The reader's ability to understand, act and return matters. So does the desire to open the book in the first place.*
