<h1 align="center">Human-First Technical Markdown</h1>

<p align="center"><strong>Technical books taught us how to explore. Let's bring that craft to GitHub.</strong></p>

<p align="center">
  <a href="https://agentskills.io/"><img src="assets/badge-format.svg" alt="Format: Agent Skills"></a>
  <a href="#quick-start"><img src="assets/badge-runtime.svg" alt="Runtime: none"></a>
  <a href="LICENSE"><img src="assets/badge-license.svg" alt="Licence: MIT"></a>
  <a href="#project-status"><img src="assets/badge-edition.svg" alt="Edition 08: initial"></a>
</p>

<p align="center">
  <a href="#see-the-difference">See the difference</a> · <a href="#quick-start"><strong>Quick start</strong></a> · <a href="#reading-room">Reading room</a> · <a href="#find-your-way">Find your way</a> · <a href="https://github.com/h4rm0n1c/human-first-technical-markdown/issues">Feedback</a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/reading-room-dark.svg">
  <img src="assets/reading-room-light.svg" alt="Original illustrated reading room masthead: Read. Reason. Experiment.">
</picture>

The best computer books could take you from "I have no idea what this means" to "let me try something". Human-First Technical Markdown is a skill that teaches a coding agent to write your project's documentation that way: correct in every detail, and good company while you read it.

## See the difference

Suppose your project includes a small web server. Its documentation says:

> The server binds to port 8000 by default. An alternative port may be specified as an argument. An error will be raised if the port is unavailable.

Every sentence is true. Now imagine meeting it at the moment the server refuses to start. Here is the same information, written for that reader:

> #### `Address already in use`
>
> Something on your computer is already using port 8000. Very often it is a copy of this same server, still running in a terminal you forgot about.
>
> Start this one on another port:
>
> ```sh
> python3 -m http.server 8001
> ```
>
> Then open <http://localhost:8001>. To find out what has port 8000, run `lsof -i :8000` on macOS or Linux.

The heading is now the message on the reader's screen, so a search will find it. The command [works as written and leads to something you can see](skills/human-first-technical-markdown/references/influences.md#how-do-i-do-it). The forgotten terminal is [the thing a colleague would have told you](skills/human-first-technical-markdown/references/influences.md#what-did-nobody-tell-me).

Both versions were composed for this page. To see what your agent does, try the skill on a page of your own.

## Quick start

> **What we assume about you.** You have a project, and a coding agent that supports skills, such as Codex, Claude Code or OpenCode. You can paste a command into a terminal. You do not need to be a writer, and you needn't have read any of the books. New to all this? [So what is a skill?](docs/how-it-works.md#so-what-is-a-skill) starts from the beginning.

The skill is a folder of Markdown and pictures. It needs no runtime, service or API key.

**1. Copy it into your project.** Run this from the project's root, in a POSIX shell with Git. It expects that `../human-first-technical-markdown` does not exist yet.

```sh
git clone https://github.com/h4rm0n1c/human-first-technical-markdown.git ../human-first-technical-markdown
mkdir -p .agents/skills
cp -R ../human-first-technical-markdown/skills/human-first-technical-markdown .agents/skills/
```

**2. Check that it arrived.** This should print the skill's name.

```sh
grep '^name:' .agents/skills/human-first-technical-markdown/SKILL.md
```

**3. Give it a page that has been bothering you.** Start a new agent session and ask:

> Use the human-first-technical-markdown skill on our troubleshooting page. Read the code first and keep every fact. Tell me which reader's question you are answering, and what you could not verify.

Would you rather practise on something small? [Your first page](docs/your-first-page.md) supplies a tiny program and a README with four planted mistakes, so you can mark the agent's work.

<details>
<summary><strong>The agent can't find the skill</strong></summary>

Agents look in different folders. Claude Code reads project skills from `.claude/skills/`, so use that path in place of `.agents/skills/` in the commands above. Then start a new session. [More causes and cures](docs/what-the-manual-leaves-out.md#the-agent-ignores-the-skill), and [every install location](docs/reference.md#install-locations).

</details>

<details>
<summary><strong>Removing it</strong></summary>

Delete the `human-first-technical-markdown` folder from your skills directory. The skill installs nothing else.

</details>

## Reading room

<p align="center"><em>Read these to use the skill, or to argue with it.</em></p>

<p align="center">
  <a href="docs/your-first-page.md"><img src="assets/cover-first-page.svg" width="24%" alt="Lesson 01: Your first page"></a>
  <a href="docs/how-it-works.md"><img src="assets/cover-how.svg" width="24%" alt="The big picture: How it works"></a>
  <a href="docs/ten-ways-to-lose-a-reader.md"><img src="assets/cover-ten.svg" width="24%" alt="The part of tens: Ten ways to lose a reader"></a>
  <a href="docs/why-documentation-loses-people.md"><img src="assets/cover-why.svg" width="24%" alt="An essay: Why documentation loses people"></a>
</p>

<p align="center"><em>And these to watch it teach something else.</em></p>

<p align="center">
  <a href="skills/human-first-technical-markdown/references/influences.md"><img src="assets/cover-influences.svg" width="24%" alt="Sampler: Eight ways into one small panic"></a>
  <a href="docs/the-drawing-and-the-window.md"><img src="assets/cover-window.svg" width="24%" alt="Workshop 01: The drawing and the window"></a>
  <a href="docs/reading-a-counter.md"><img src="assets/cover-counter.svg" width="24%" alt="Workshop 02: Reading a counter"></a>
  <a href="skills/human-first-technical-markdown/references/publishing.md"><img src="assets/cover-publishing.svg" width="24%" alt="Field guide: The art of the repository"></a>
</p>

<sub><b>Marks in the margin</b> &nbsp; <img src="assets/icon-discovery.svg" width="18" alt="Compass"> try it &nbsp; <img src="assets/icon-art.svg" width="18" alt="Pen"> see it &nbsp; <img src="assets/icon-evidence.svg" width="18" alt="Document"> look it up &nbsp; <img src="assets/icon-portal.svg" width="18" alt="Window"> a way round &nbsp; <img src="assets/icon-review.svg" width="18" alt="Magnifier"> judge it</sub>

### The shelf at work

Eight traditions of technical books shaped this skill, and each was unusually good at one question. The skill asks a project to answer all eight about itself. Here is ours.

| You're asking | We learned to answer from | Our answer | The technique |
| --- | --- | --- | --- |
| How do I do it? | **Sams Teach Yourself** | [Your first page](docs/your-first-page.md) | [Shown](skills/human-first-technical-markdown/references/influences.md#how-do-i-do-it) |
| Am I the only one lost? | **For Dummies** | [Ten ways to lose a reader](docs/ten-ways-to-lose-a-reader.md) | [Shown](skills/human-first-technical-markdown/references/influences.md#am-i-the-only-one-lost) |
| What does that word mean? | **The Complete Idiot's Guide** | [So what is a skill?](docs/how-it-works.md#so-what-is-a-skill) | [Shown](skills/human-first-technical-markdown/references/influences.md#what-does-that-word-mean) |
| Why is it like this? | **Oxford Very Short Introductions** | [Why documentation loses people](docs/why-documentation-loses-people.md) | [Shown](skills/human-first-technical-markdown/references/influences.md#why-is-it-like-this) |
| What does it look like? | **DK Big Ideas Simply Explained** | [The whole trip](docs/how-it-works.md#the-whole-trip) | [Shown](skills/human-first-technical-markdown/references/influences.md#what-does-it-look-like) |
| What exactly does it do? | **O'Reilly** | [Reference](docs/reference.md) | [Shown](skills/human-first-technical-markdown/references/influences.md#what-exactly-does-it-do) |
| What did nobody tell me? | **The Missing Manual** | [What the manual leaves out](docs/what-the-manual-leaves-out.md) | [Shown](skills/human-first-technical-markdown/references/influences.md#what-did-nobody-tell-me) |
| Do I really understand it? | **Feynman technique** | [Now explain it back](docs/how-it-works.md#now-explain-it-back) | [Shown](skills/human-first-technical-markdown/references/influences.md#do-i-really-understand-it) |

## Find your way

| You want to | Go to |
| --- | --- |
| Find an install path, option or limit | [Reference](docs/reference.md) |
| Fix a result you don't like | [What the manual leaves out](docs/what-the-manual-leaves-out.md) |
| Copy a good opening, warning or pull request | [Patterns by kind of page](skills/human-first-technical-markdown/references/patterns.md) |
| Improve a README yourself, no agent involved | [The art of the repository](skills/human-first-technical-markdown/references/publishing.md) |
| Judge a page before you publish it | [The review protocol](skills/human-first-technical-markdown/references/review.md) |
| Read what your agent will be told | [The skill](skills/human-first-technical-markdown/SKILL.md) |
| See which books were studied, and why these | [The source shelf](skills/human-first-technical-markdown/references/sources.md) and [the charter](skills/human-first-technical-markdown/references/charter.md) |
| Look behind the artwork | [Art direction](docs/art-direction.md) |
| Tell us where a page lost you | [Contributing](CONTRIBUTING.md) |

## Project status

Version 0.1.0 is the first public release, and it is young. We have not yet measured whether agents write better with the skill than without it. A documentation rewrite for [guiHTOP](https://github.com/an80sPWNstar/guiHTOP/blob/an80sPWNstar/rust-ification/native/README.md) reached that project unchanged. That is encouraging, and it is one example.

The [release notes](RELEASE.md) list what is included and what is still untested. The [edition archive](docs/editions.md) keeps the seven earlier versions.

## Licence

[MIT](LICENSE). Use the skill, change it, share it or sell something built on it. If you pass on a copy or a substantial part, keep the `LICENSE` file with it, so people can find their way back here. The skill folder carries its own copy, so the install commands above already do this.

Pages your agent writes for you are yours, and need no credit. A link back is always welcome.

<p align="center"><img src="assets/colophon.svg" alt="" width="600"></p>
<p align="center"><sub>THE TECHNICAL READING ROOM / EDITION 08<br>
<a href="https://github.com/h4rm0n1c/human-first-technical-markdown/graphs/contributors">Contributors</a> · <a href="https://github.com/h4rm0n1c/human-first-technical-markdown/issues">Issues</a> · <a href="https://github.com/h4rm0n1c/human-first-technical-markdown/commits/main/">Edition history</a><br>
Read with curiosity. Leave able to do something.</sub></p>
