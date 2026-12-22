<h1 align="center">Human-First Technical Markdown</h1>

<p align="center"><strong>Technical books taught us how to explore. Let's bring that craft to GitHub.</strong></p>

<p align="center">
  <a href="https://agentskills.io/"><img src="assets/badge-format.svg" alt="Format: Agent Skills"></a>
  <a href="#quick-start"><img src="assets/badge-runtime.svg" alt="Runtime: none"></a>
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

One page is a good first test, because you can read the whole result and disagree with it.

<details>
<summary><strong>The agent can't find the skill</strong></summary>

Agents look in different folders. Claude Code reads project skills from `.claude/skills/`, so use that path in place of `.agents/skills/` in the commands above. For other agents, check the current instructions: [Codex](https://developers.openai.com/codex/skills), [Claude Code](https://code.claude.com/docs/en/skills), [OpenCode](https://opencode.ai/docs/skills/). Copy the whole folder, since `SKILL.md` relies on the files beside it, and start a new session afterwards.

</details>

<details>
<summary><strong>Removing it</strong></summary>

Delete the `human-first-technical-markdown` folder from your skills directory. The skill installs nothing else.

</details>

## Reading room

<p align="center"><em>Pick a cover. Each one opens a chapter that teaches something real.</em></p>

<p align="center">
  <a href="skills/human-first-technical-markdown/references/influences.md"><img src="assets/cover-influences.svg" width="24%" alt="Start here: Eight ways into one small panic"></a>
  <a href="docs/the-drawing-and-the-window.md"><img src="assets/cover-window.svg" width="24%" alt="Workshop 01: The drawing and the window"></a>
  <a href="docs/reading-a-counter.md"><img src="assets/cover-counter.svg" width="24%" alt="Workshop 02: Reading a counter"></a>
  <a href="skills/human-first-technical-markdown/references/publishing.md"><img src="assets/cover-publishing.svg" width="24%" alt="Field guide: The art of the repository"></a>
</p>

- **[Eight ways into one small panic](skills/human-first-technical-markdown/references/influences.md)** rescues a lost Git commit, and explains it eight times over.
- **[The drawing and the window](docs/the-drawing-and-the-window.md)** finds out why a round logo turned into an egg.
- **[Reading a counter](docs/reading-a-counter.md)** asks whether 1,600 bytes is a lot, and why nobody can answer yet.
- **[The art of the repository](skills/human-first-technical-markdown/references/publishing.md)** shows what GitHub can do with a page, with the source beside each example.

### The shelf behind it

Think of the last technical page that lost you. Which of these were you asking? Eight traditions shaped this skill, and each is unusually good at one question. Follow a question to see it answered.

| You were asking | Taken from the shelf |
| --- | --- |
| [How do I do it?](skills/human-first-technical-markdown/references/influences.md#how-do-i-do-it) | **Sams Teach Yourself** |
| [Am I the only one lost?](skills/human-first-technical-markdown/references/influences.md#am-i-the-only-one-lost) | **For Dummies** |
| [What does that word mean?](skills/human-first-technical-markdown/references/influences.md#what-does-that-word-mean) | **The Complete Idiot's Guide** |
| [Why is it like this?](skills/human-first-technical-markdown/references/influences.md#why-is-it-like-this) | **Oxford Very Short Introductions** |
| [What does it look like?](skills/human-first-technical-markdown/references/influences.md#what-does-it-look-like) | **DK Big Ideas Simply Explained** |
| [What exactly does it do?](skills/human-first-technical-markdown/references/influences.md#what-exactly-does-it-do) | **O'Reilly** |
| [What did nobody tell me?](skills/human-first-technical-markdown/references/influences.md#what-did-nobody-tell-me) | **The Missing Manual** |
| [Do I really understand it?](skills/human-first-technical-markdown/references/influences.md#do-i-really-understand-it) | **Feynman technique** |

## Find your way

| You want to | Go to |
| --- | --- |
| Read what your agent will be told | [The skill](skills/human-first-technical-markdown/SKILL.md) |
| Improve a README yourself, no agent involved | [The art of the repository](skills/human-first-technical-markdown/references/publishing.md) |
| Judge a page before you publish it | [The review protocol](skills/human-first-technical-markdown/references/review.md), with a worked example |
| Know why these eight influences | [The design charter](skills/human-first-technical-markdown/references/charter.md) |
| See which books were studied, and which pages | [The source shelf](skills/human-first-technical-markdown/references/sources.md) |
| Look behind the artwork | [Art direction](docs/art-direction.md) |
| Tell us where a page lost you | [Contributing](CONTRIBUTING.md) |

## Project status

Version 0.1.0 is the first public release, and it is young. We have not yet measured whether agents write better with the skill than without it. A documentation rewrite for [guiHTOP](https://github.com/an80sPWNstar/guiHTOP/blob/an80sPWNstar/rust-ification/native/README.md) reached that project unchanged. That is encouraging, and it is one example.

> [!IMPORTANT]
> No licence has been chosen yet, so all rights are reserved by default. If you need permission to reuse the skill, [open an issue](https://github.com/h4rm0n1c/human-first-technical-markdown/issues).

The [release notes](RELEASE.md) list what is included and what is still untested. The [edition archive](docs/editions.md) keeps the seven earlier versions.

<p align="center"><img src="assets/colophon.svg" alt="" width="600"></p>
<p align="center"><sub>THE TECHNICAL READING ROOM / EDITION 08<br>
<a href="https://github.com/h4rm0n1c/human-first-technical-markdown/graphs/contributors">Contributors</a> · <a href="https://github.com/h4rm0n1c/human-first-technical-markdown/issues">Issues</a> · <a href="https://github.com/h4rm0n1c/human-first-technical-markdown/commits/main/">Edition history</a><br>
Read with curiosity. Leave able to do something.</sub></p>
