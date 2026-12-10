# Human-First Technical Markdown

An agent skill for writing technical documentation that helps people use, understand and troubleshoot software. It gives coding agents an editorial workflow for README files, build instructions, reference material, architecture guides, engineering audits and issue or pull request explanations.

The aim is to reduce the effort required to understand a system without removing the technical detail that makes understanding possible. A reader should know what to do next, why it works and how to check the result.

## Install the skill

The skill is plain Markdown in the [Agent Skills format](https://agentskills.io/specification). It contains instructions and two optional reference documents. It needs no runtime, API key or executable script of its own.

From the root of the project whose documentation you want to improve, clone this repository into a neighbouring directory. These commands assume that Git is installed and the destination directories do not already contain a copy of the skill.

```sh
git clone https://github.com/h4rm0n1c/human-first-technical-markdown.git ../human-first-technical-markdown
```

Choose the skills directory for your agent. OpenCode also recognises the Codex and Claude Code project directories, so you do not need three copies if you use those agents together.

| Agent | Project skills directory |
| --- | --- |
| Codex | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| OpenCode | `.opencode/skills/` |

For example, to install it for Codex:

```sh
mkdir -p .agents/skills
cp -R ../human-first-technical-markdown/skills/human-first-technical-markdown .agents/skills/
```

For the other agents, substitute the corresponding directory from the table. Keep the entire skill directory together: `SKILL.md` refers to files in `references/`.

Start an agent session in your project and ask it to use `human-first-technical-markdown`. To check that installation worked, ask the agent to identify the skill and its reference documents before editing anything. See the [Codex installation guidance](https://developers.openai.com/api/reference/cli), [Claude Code skills documentation](https://code.claude.com/docs/en/skills) and [OpenCode skills documentation](https://opencode.ai/docs/skills) for agent-specific discovery and configuration.

## Use it

For a first pass on an existing project, try this instruction:

> Apply the human-first-technical-markdown skill to the README. Inspect the implementation, existing documentation and tests before rewriting. Preserve technical claims, requirements, examples, warnings and source links. Report any factual corrections and anything you could not verify.

The skill also works for a single section or a review without edits. You can ask an agent to check a build guide against its build files, restructure an architecture explanation, or turn a chronological development log into an engineering audit.

Review the resulting changes before committing. The agent can inspect evidence and run authorised checks, but an instruction file cannot guarantee that its claims are correct or that it has access to the relevant hardware.

## How the editorial pass works

The agent first identifies the reader, the task and the evidence available in the project. It then arranges the material around what the reader needs to know and do. Once the structure is sound, it revises the prose and checks that technical details, instructions and references still agree with the source.

Consider this sentence from a hypothetical port report:

> The driver now supports all three platforms.

A useful revision, given a particular set of test results, might read:

> The Linux x86-64 build and live sampler test passed. The Windows binary cross-built; live counter collection remains untested. The macOS job was cancelled before running any steps.

The second version gives a maintainer enough information to plan the remaining work. It makes a more precise claim, not simply a more readable one.

The [skill instructions](skills/human-first-technical-markdown/SKILL.md) contain the complete workflow and acceptance checks. The [editorial patterns](skills/human-first-technical-markdown/references/editorial-patterns.md) provide further examples for evaluating revisions.

## Where it came from

The approach grew out of a discussion about why some technical books teach so well. It draws on the instructional progression of Sams Teach Yourself, the depth of O'Reilly books, the practical accessibility of For Dummies and The Missing Manual, and later traditions such as Head First. Plain-language guidance and the engineering writing of Coding Horror contribute complementary techniques. The [provenance notes](skills/human-first-technical-markdown/references/provenance.md) explain what each contributes.

An early application was the Rust / Qt port of guiHTOP. The rewritten [native README](https://github.com/an80sPWNstar/guiHTOP/blob/an80sPWNstar/rust-ification/native/README.md) carried into the upstream Rust branch unchanged at the time of verification. The [port audit](https://github.com/h4rm0n1c/guiHTOP/blob/rust-qt/native/PORT-AUDIT.md) illustrates the distinction between implemented behaviour, passing builds and live platform evidence.

That is evidence of upstream inclusion, not a controlled study of reader comprehension or agent performance. The packaged skill has yet to undergo comparative evaluations across agents.

## Work on this repository

Apply the skill to its own documentation. The repository's [agent instructions](AGENTS.md) point contributors to the same editorial workflow that users install. Changes to the skill should be justified by concrete writing problems, with examples or evaluation cases where useful.

The skill directory is the distributable unit; keep it independent of the repository's README and contributor instructions.
