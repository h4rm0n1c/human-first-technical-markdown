<p align="center"><img src="../assets/icon-evidence.svg" width="25" alt=""><br>
<sub>DESK REFERENCE &nbsp; / &nbsp; VERSION 0.1.0</sub></p>

<h1 align="center">Reference</h1>

<p align="center"><a href="#install-locations">Install locations</a> · <a href="#invocation">Invocation</a> · <a href="#files">Files</a> · <a href="#kinds-of-page">Kinds of page</a> · <a href="#review-gates">Review gates</a> · <a href="#guarantees-and-limits">Limits</a></p>

## Install locations

Copy the whole directory `skills/human-first-technical-markdown`. The directory keeps its name.

| Agent | Project | Personal | Source |
| --- | --- | --- | --- |
| Codex | `.agents/skills/` | `~/.agents/skills/` | [Build skills](https://learn.chatgpt.com/docs/build-skills) |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` | [Skills](https://code.claude.com/docs/en/skills) |
| OpenCode | `.opencode/skills/`, and also `.agents/skills/` and `.claude/skills/` | See source | [Skills](https://opencode.ai/docs/skills/) |

Paths were checked against each agent's documentation on 22 December 2026.

**Update:** replace the directory with a newer copy. **Remove:** delete the directory. Nothing is stored elsewhere.

## Invocation

| Agent | Explicit form |
| --- | --- |
| Codex CLI | `$human-first-technical-markdown` |
| Claude Code | `/human-first-technical-markdown` |
| Any | "Use the human-first-technical-markdown skill to …" |

A request can set these. Anything you leave out, the agent decides and should report.

| Say | Example | If omitted |
| --- | --- | --- |
| Scope | "only the Install section" | Scaled to the task |
| Reader | "someone upgrading from 2.x" | Inferred from the project |
| Mode | "review, don't edit" | Edits the named files |
| Sources | "use the issues labelled *docs*" | Code, tests and existing pages |
| Fixed facts | "keep the licence text verbatim" | All facts are kept |

## Files

| File | Purpose | Read by the agent |
| --- | --- | --- |
| [`SKILL.md`](../skills/human-first-technical-markdown/SKILL.md) | The working method | When the skill is used |
| [`references/influences.md`](../skills/human-first-technical-markdown/references/influences.md) | Each influence performed on one subject | On substantial work |
| [`references/patterns.md`](../skills/human-first-technical-markdown/references/patterns.md) | Before and after, by kind of page | When drafting that kind |
| [`references/publishing.md`](../skills/human-first-technical-markdown/references/publishing.md) | GitHub, graphics and identity | When composing pages |
| [`references/review.md`](../skills/human-first-technical-markdown/references/review.md) | The six gates | Before delivery |
| [`references/charter.md`](../skills/human-first-technical-markdown/references/charter.md) | What the skill is for | On substantial work |
| [`references/sources.md`](../skills/human-first-technical-markdown/references/sources.md) | Editions and pages studied | When tracing a claim |
| `assets/` | Figures used by the files above | Not needed |
| [`LICENSE`](../skills/human-first-technical-markdown/LICENSE) | MIT terms and the project address. Keep it with any copy | Not needed |

`SKILL.md` directs the agent to these files. Whether a given agent opens them is that agent's decision; to be certain, name the file in your request.

## Kinds of page

| Kind | Must contain | Fails when |
| --- | --- | --- |
| README | What it is, who for, one real result, shortest start, routes onward | It is a manual, or an advertisement |
| Lesson | Goal, steps with visible results, a variation to try | A step can't be checked |
| Procedure | Conditions, dangers first, actions, how to recover | The warning follows the action |
| Reference | Every option with default, limits, units and errors | A reader must run the code to learn a default |
| Explanation | One idea, its consequences, an objection, sources | It is a list of facts |
| Troubleshooting | The exact message, likely cause, a check, the fix | The heading isn't what the screen says |
| Audit or pull request | Scope, evidence, result, what is unknown | Tested and untested read the same |

## Review gates

Each is judged separately as *pass*, *fail*, *not applicable* or *unverified*. A strong result in one does not offset a failure in another.

| Gate | Question |
| --- | --- |
| Technical fidelity | Is it true, and complete enough to act on? |
| Intellectual quality | Could a reader now predict a case the page doesn't mention? |
| Pedagogical quality | Could a reader now do it, and tell whether it worked? |
| Aesthetic quality | Is it good to look at, at real size, in both themes? |
| Editorial character | Does someone seem to be at home? |
| Navigability | Can a first visitor and a returning one both find their place? |

The full protocol is in [the review guide](../skills/human-first-technical-markdown/references/review.md).

## Guarantees and limits

- The skill is instructions. An agent can misread or ignore them, so review its work.
- It contains no executable code and makes no network requests. The agent using it may do either, under its own permissions.
- It takes ideas from ASD-STE100 for instructions and warnings. It does not claim conformance with that standard.
- Its effect on quality has not been measured. See [Project status](../README.md#project-status).

<p align="center"><img src="../assets/colophon.svg" width="400" alt=""></p>

<p align="center"><a href="what-the-manual-leaves-out.md">← What the manual leaves out</a> · <a href="../README.md#reading-room">Reading room</a></p>
