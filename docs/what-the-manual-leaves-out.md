<p align="center"><img src="../assets/icon-portal.svg" width="25" alt=""><br>
<sub>TRAPS, SHORTCUTS AND SIDE DOORS</sub></p>

<h1 align="center">What the manual leaves out</h1>

<p align="center"><a href="#the-agent-ignores-the-skill">Ignored</a> · <a href="#it-reads-beautifully-and-its-wrong">Beautiful but wrong</a> · <a href="#everything-comes-out-enormous">Enormous</a> · <a href="#the-second-rewrite-is-worse">Second rewrite</a> · <a href="#it-looked-fine-on-my-machine">Looked fine here</a></p>

The [reference](reference.md) says how the skill is meant to behave. This page is about the other times. Several of these happened to this repository, and the evidence is linked.

## The agent ignores the skill

**First check the folder.** Codex looks in `.agents/skills`, Claude Code in `.claude/skills`, and OpenCode in both of those as well as its own. If your team uses more than one agent, that difference will find you. The path must end in `human-first-technical-markdown/SKILL.md`; one folder too many and the skill is invisible.

**Then start a new session, and ask by name.** Type `/human-first-technical-markdown` in Claude Code or `$human-first-technical-markdown` in Codex. An agent may skip a skill it was only expected to think of.

> **Up to speed: what the agent reads, and when.** At first it sees only the skill's name and description. The body of `SKILL.md` loads when the skill is used, and the files in `references/` only if the agent decides to open them. So for a big job, say so: "Read the charter and the influences chapter before you plan."

## It reads beautifully and it's wrong

Good prose hides mistakes, because you stop checking when you start enjoying yourself. Ask for the disagreements separately from the page: *"List every place where the old page and the code differ."* An empty list for an old project deserves suspicion.

Numbers, defaults and anything about deleting are where to look first.

## Everything comes out enormous

The skill describes a whole publishing house. Your forty-line script needs a page. State the size in the request: "one README, no new files", or "fix this section only".

> **Shortcut.** Ask for the plan first: "Which reader's questions will you answer, and where? Don't write yet." It is much quicker to cross out a line of a plan than a finished chapter.

## The second rewrite is worse

This one bit us. Edition 06 of this project was a complete rewrite, made to clear out accumulated clutter. It read well. It had also dropped all eight influences from [the one file agents always load](https://github.com/h4rm0n1c/human-first-technical-markdown/blob/fresh-synthesis-v6/skills/human-first-technical-markdown/SKILL.md), and the next three versions were built on top of it before anyone noticed.

A rewrite forgets quietly. Before you ask for one, write down the handful of things that must survive, and check for them afterwards. For us that became [a script](../scripts/check_influences.py). For you a list in the pull request may do.

## It looked fine on my machine

Our row of book covers was tidy in a local preview. On GitHub, with the file list open, the last one fell onto a line by itself. A preview tells you about the preview.

Push to a branch and look there. Narrow the window, switch the theme, and open one page by a link into its middle, the way a search engine would deliver someone.

> **Side door.** Change `github.com` to `github.dev` in a repository's address and it opens in a browser editor. It's handy for a one-word fix. It is not a substitute for looking at the rendered page.

## The skill turned up in my commit

You copied it into your project, so Git sees it. That is usually what you want, since the rest of your team then gets the same skill. If it isn't, install it in your personal skills folder instead: `~/.claude/skills/` for Claude Code, `~/.agents/skills/` for Codex.

<p align="center"><img src="../assets/colophon.svg" width="400" alt=""></p>

<p align="center"><a href="why-documentation-loses-people.md">← Why documentation loses people</a> · <a href="../README.md#reading-room">Reading room</a> · <a href="reference.md">Reference →</a></p>
