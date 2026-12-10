# Human-First Technical Markdown

![Open technical book with illustrated examples, code and notes. Read. Try. Understand. Return.](assets/bookshelf.svg)

The best computer books made you want to sit down at a keyboard. They taught you something you could try, explained why it worked, and became the books you reached for again when you forgot a detail.

This project brings that craft to GitHub. It is an [Agent Skill](https://agentskills.io/specification) for writing and illustrating documentation that works as a tutorial, a guide and a reference — without sacrificing engineering accuracy.

**[Install the skill](#install) · [Read a specimen chapter](docs/reading-a-counter.md) · [Study the source books](skills/human-first-technical-markdown/references/source-study.md) · [Open the skill](skills/human-first-technical-markdown/SKILL.md)**

---

## The reading room

A good technical publication offers several ways in. Choose the one that suits what you're doing.

| If you're here to… | Start with |
| --- | --- |
| Improve a real repository | [Install and invoke the skill](#install) |
| See how the writing feels | [Workshop 01: Reading a counter](docs/reading-a-counter.md) |
| Understand the editorial method | [The publishing studio](skills/human-first-technical-markdown/references/publishing-studio.md) |
| Examine the research | [Field notes from the technical bookshelf](skills/human-first-technical-markdown/references/source-study.md) |
| Review the agent's instructions | [SKILL.md](skills/human-first-technical-markdown/SKILL.md) |

## A page should teach something

Suppose you're building a network monitor. Two counter readings tell you that 600 bytes were transferred in two seconds. The calculation is simple. What happens when the next counter reading is smaller than the previous one?

![A counter reading changes from 1000 to 1600 bytes in two seconds, giving 300 bytes per second.](assets/counter-rate.svg)

*Figure 1. A change between two cumulative measurements gives a rate. The absolute reading alone doesn't.*

That little question leads into [a complete, runnable lesson](docs/reading-a-counter.md). You can predict an output, inspect the calculation, try a variation, and look up the function's contract. There is an optional deeper explanation for readers interested in counter resets and wraparound.

It is a small example, not a grand claim about the skill's performance. It demonstrates what a technical page can do when prose, illustration, examples and reference work together.

## Install

The skill is Markdown. It does not require an API key, executable or additional runtime. The optional workshop above uses Python 3; the skill itself does not.

From the root of the project you want to document, clone this repository beside it. The commands install this research branch for evaluation. They assume Git is installed and the destination directories do not already contain a copy of the skill.

```sh
git clone --branch source-study-v3 https://github.com/h4rm0n1c/human-first-technical-markdown.git ../human-first-technical-markdown
```

Choose the directory recognised by your coding agent.

| Agent | Project skills directory |
| --- | --- |
| Codex | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| OpenCode | `.opencode/skills/` |

For Codex, install the complete directory with its reference material:

```sh
mkdir -p .agents/skills
cp -R ../human-first-technical-markdown/skills/human-first-technical-markdown .agents/skills/
```

For another agent, substitute its directory. See the [Codex skills guide](https://developers.openai.com/codex/skills), [Claude Code skills guide](https://code.claude.com/docs/en/skills) or [OpenCode skills guide](https://opencode.ai/docs/skills) for discovery details.

Start a new agent session and ask it to identify the skill. Then give it a concrete task:

> Apply human-first-technical-markdown to our README. Inspect the implementation and tests before editing. Design both the first reading and the return visit. Preserve technical details, warnings and references. Verify what you can and tell me what remains unverified.

Review the proposed changes before committing. A writing skill cannot guarantee factual correctness, agent compliance or access to the relevant hardware.

## From the bookshelf

The method draws on actual examples from classic technical publishing, not nostalgia for a particular cover or typography. The [source-study notes](skills/human-first-technical-markdown/references/source-study.md) record the editions, passages and pages examined, along with access limitations.

Sams separates listings, results and analysis. Apple’s *Inside Macintosh* unites concept, usage and exact reference. Peachpit gives readers small visual tasks. Pogue gives beginners and experienced users different routes through a subject. O'Reilly's instructional books build competence through examples. Gookin and Coding Horror show how curiosity and practical insight make technical material worth reading.

The aim is to preserve their useful mechanisms in the medium we actually use today. No fixed palette, mascot or heading scheme is imposed on other repositories.

## In practice

An early editorial experiment was the Rust / Qt port of guiHTOP. The rewritten [native README](https://github.com/an80sPWNstar/guiHTOP/blob/an80sPWNstar/rust-ification/native/README.md) appeared unchanged in the upstream Rust branch at verification. Its [port audit](https://github.com/h4rm0n1c/guiHTOP/blob/rust-qt/native/PORT-AUDIT.md) links behaviour and tests while distinguishing build evidence from live-platform verification.

The packaged skill is a reconstruction of that earlier methodology. Upstream inclusion is encouraging, but not a reader study. The current research revision remains experimental; comparative agent trials, rendered GitHub review and reader evaluation are outstanding.

## Work on this publication

The repository is a specimen of its own method. [Contributor instructions](AGENTS.md) require the editorial skill to be applied to its own documentation. When the skill changes, demonstrate the change in a real example and record the evidence. A polished instruction file alone is not proof that an agent can produce a good publication.

*Sources, history and limitations: [Provenance](skills/human-first-technical-markdown/references/provenance.md).*
