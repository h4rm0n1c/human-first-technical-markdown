# Human-First Technical Markdown

*The good computer book, reimagined for the repository.*

Remember the computer books that made you want to try something before you'd even finished the chapter? A diagram explained a mystery. A short program did something interesting. The little box in the margin told you about a trap you would otherwise have spent an afternoon finding.

Software documentation can do all of that. It doesn't have to look like a wall of text assembled from a project's source files.

This is an [Agent Skill](https://agentskills.io/specification) for writing, illustrating and editing technical documentation. It brings the teaching craft of classic computer books into modern Markdown, without sacrificing the accuracy of an engineering manual.

[See it in action](#one-file-three-versions) · [Install](#install-the-skill) · [Read the skill](skills/human-first-technical-markdown/SKILL.md) · [Explore the source material](skills/human-first-technical-markdown/references/publishing-studio.md)

---

## One file, three versions

Consider a familiar problem: you've just staged a change in Git. You run `git diff` and the change seems to have vanished. Has Git lost it?

Not at all. The command is simply looking at a different pair of versions.

![Diagram of HEAD, index and working tree. git diff --cached compares HEAD with the index; git diff compares the index with the working tree.](assets/git-three-versions.svg)

*Figure 1. Git can compare the committed, staged and working copies of a file. Staging changes which comparison will reveal your edit.*

From the root of an existing Git repository with a tracked README, try these two read-only commands:

```sh
git diff -- README.md
git diff --cached -- README.md
```

The first shows unstaged changes to the file. The second shows staged changes relative to the last commit (assuming the repository has a commit). Either command can produce no output if the two versions it compares are identical. Neither alters your files.

> [!TIP]
> When a change appears to have disappeared, run `git status --short` first. It tells you whether the changes are staged, unstaged or both. You can then choose the appropriate comparison.

The useful lesson isn't memorising two flags. It's understanding that Git has three states of the file and that the command chooses which two to compare. Once you see that, the apparently strange behaviour becomes predictable.

<details>
<summary>Why this is a documentation example</summary>

The opening introduces a specific problem. The figure supplies the mental model. The commands let a reader investigate their own repository; the paragraph explains the outcome. The tip teaches a related practical shortcut without interrupting the primary explanation. Each element has a different job.

The diagram is original and conceptual, not a screenshot or a claimed test result. See Git's [diff manual](https://git-scm.com/docs/git-diff) for the exact command semantics.

</details>

## Install the skill

The distributable unit is the directory containing `SKILL.md` and its references. It is plain Markdown; no executable, API key or additional runtime is needed.

From the root of the project you want to document, clone this repository beside it. The following example assumes Git is installed and neither destination already exists.

```sh
git clone https://github.com/h4rm0n1c/human-first-technical-markdown.git ../human-first-technical-markdown
```

| Agent | Project skill directory |
| --- | --- |
| Codex | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| OpenCode | `.opencode/skills/` |

For Codex, copy the complete directory:

```sh
mkdir -p .agents/skills
cp -R ../human-first-technical-markdown/skills/human-first-technical-markdown .agents/skills/
```

For other agents, substitute the corresponding path. Keep the reference files together with the skill. See the [Codex skills guide](https://developers.openai.com/codex/skills), [Claude Code skills](https://code.claude.com/docs/en/skills) and [OpenCode skills](https://opencode.ai/docs/skills) for their discovery rules.

Start a new agent session, ask it to identify the skill, and try this on an existing README:

> Apply human-first-technical-markdown to this README. Read the implementation and tests before editing. Design the reading experience as well as the prose. Preserve claims, requirements, examples, warnings and references; show me what you changed and what you couldn't verify.

Review its changes before committing. The skill guides the work but cannot guarantee correctness or access to the relevant hardware.

## From the bookshelf to Markdown

The old books had different strengths. Sams made the next lesson attainable. O'Reilly explained the machinery. Dummies gave readers visual landmarks and permission not to know everything yet. The Missing Manual supplied what the official manual left out. Head First made mechanisms visible. Coding Horror carried that tradition into the web through practical observation and screenshots.

We are interested in their techniques rather than copying their branding. The goal is a document that a person wants to explore, learns something from, and can use again.

| Start here if you want to… | Read |
| --- | --- |
| Give an agent the complete workflow | [The skill](skills/human-first-technical-markdown/SKILL.md) |
| Study figures, sidebars, worked examples and page composition | [The publishing studio](skills/human-first-technical-markdown/references/publishing-studio.md) |
| Improve a precise technical paragraph or audit | [Editorial patterns](skills/human-first-technical-markdown/references/editorial-patterns.md) |
| Trace the sources and history | [Provenance](skills/human-first-technical-markdown/references/provenance.md) |

An early application was the Rust / Qt port of guiHTOP. Its [native README](https://github.com/an80sPWNstar/guiHTOP/blob/an80sPWNstar/rust-ification/native/README.md) was carried into the upstream Rust branch unchanged at the time of verification. The [port audit](https://github.com/h4rm0n1c/guiHTOP/blob/rust-qt/native/PORT-AUDIT.md) also illustrates the difference between implemented behaviour, passing builds and live hardware evidence. This establishes upstream inclusion, not a controlled reader study.

## Work on the book

This repository is also a specimen of the method. Its [contributor instructions](AGENTS.md) require agents to use the skill on its own documentation. The first published version emphasised textual clarity and evidence; this proposed revision restores editorial composition and teaching as explicit requirements.

The revised skill still needs rendered-page review, reader trials and comparative agent evaluations. Improvements should be demonstrated in actual documents, not inferred from how persuasive the instruction file sounds.
