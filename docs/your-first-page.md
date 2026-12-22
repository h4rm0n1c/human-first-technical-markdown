<p align="center"><img src="../assets/icon-discovery.svg" width="25" alt=""><br>
<sub>LESSON 01 &nbsp; / &nbsp; FOUR PLANTED MISTAKES</sub></p>

<h1 align="center">Your first page</h1>

<p align="center"><a href="#set-up">Set up</a> · <a href="#read-it-cold">Read it cold</a> · <a href="#hand-it-over">Hand it over</a> · <a href="#mark-the-result">Mark the result</a> · <a href="#questions">Questions</a> · <a href="#workshop">Workshop</a></p>

Trying a writing skill on your own project first has a snag: if the result reads well, how do you know it is right? This lesson uses a project so small that you can know everything about it. By the end you will have:

- found four mistakes in a README that sounds perfectly confident
- had your agent rewrite it
- marked the agent's work against the program, instead of against your mood

**You need** Git, Python 3 and a coding agent that supports skills. The commands are for macOS, Linux or another POSIX shell.

## Set up

1. Clone this repository, then copy the sample project out of it so you can change it freely.

   ```sh
   git clone https://github.com/h4rm0n1c/human-first-technical-markdown.git
   cp -R human-first-technical-markdown/examples/first-page first-page
   ```

2. Give the copy the skill. Claude Code users should replace `.agents` with `.claude` in both commands.

   ```sh
   mkdir -p first-page/.agents/skills
   cp -R human-first-technical-markdown/skills/human-first-technical-markdown first-page/.agents/skills/
   ```

3. Make nine pretend backups to practise on.

   ```sh
   cd first-page
   mkdir backups
   for day in 1 2 3 4 5 6 7 8 9; do touch -t 2612010${day}00 backups/day$day.zip; done
   ls backups
   ```

   You should see `day1.zip` to `day9.zip`.

## Read it cold

Open [the sample's README](../examples/first-page/README.md). It is short. It says that Prune keeps the five most recent backups, judged by filename, removes the rest, and supports any backup format.

Would you run it? Write down what you expect, then run it.

```sh
python3 prune.py backups
```

```text
would delete day2.zip
would delete day1.zip
```

It listed two files, so it is keeping seven. It said "would delete", and the files are still there. That's two mistakes in the README already, and one of them is about deleting your backups. The other two are still in there.

> [!TIP]
> You found those by predicting before running. It is the cheapest documentation test there is, and it works on your own pages too.

## Hand it over

Start your agent inside `first-page` and ask:

> Use the human-first-technical-markdown skill to rewrite README.md. Read prune.py first. Tell me every place where the old README and the program disagree, and anything you could not check.

Read its answer before you read its README. An agent that found nothing to disagree with has polished the mistakes.

## Mark the result

Four facts decide whether the new page is right. Find each one in it.

| Ask the page | The program's answer |
| --- | --- |
| How many backups are kept by default? | 7 |
| Does running it delete anything? | Only with `--delete`. Otherwise it lists what would go |
| What makes a backup "recent"? | The time the file was last modified |
| Which files can it touch? | Files ending in `.zip`, directly inside the folder |

Then ask what a reader would feel. Does the page tell you, *before* the first command, that a plain run is safe? Is there a command you could paste? If the facts are right and the page is still a chore, say so to your agent and name the sentence that lost you.

<details>
<summary><strong>One page that passes</strong></summary>

> # prune
>
> Your backup folder fills up. Prune finds the oldest `.zip` files in it and, when you say so, deletes them.
>
> **See what would go.** This changes nothing:
>
> ```sh
> python3 prune.py backups
> ```
>
> **Then delete them.** There is no undo:
>
> ```sh
> python3 prune.py backups --delete
> ```
>
> Prune keeps the 7 most recently modified files. Use `--keep 14` to keep 14. It looks only at `.zip` files directly inside the folder. If the folder doesn't exist, or `--keep` is below 1, it stops with exit status 2 and deletes nothing.
>
> **Copied your backups recently?** Copying can reset the modified time, which is what Prune goes by. Run the listing first and check the names.

Yours may look quite different. It passes if the four facts are there and a stranger could use it safely.

</details>

## Questions

**Q. My agent didn't mention the skill. Did it use it?**<br>
Ask it which file it read. If it can't say, see [the agent ignores the skill](what-the-manual-leaves-out.md#the-agent-ignores-the-skill).

**Q. It wrote three pages for a forty-line program. Is that the skill?**<br>
It is a misreading of it. Ask for the smallest page that still answers the four questions.

**Q. Can I skip the marking?**<br>
Only if you would have been happy to publish "keeps the 5 most recent".

## Workshop

**Quiz.** The original README says "An error is returned where the folder is invalid." That's true. What is still wrong with it?

<details>
<summary>Answer</summary>

It doesn't tell you what you will see, or that nothing was deleted. The reader with an error on screen has no way to match it to this sentence, and no idea whether their backups survived.

</details>

**Exercise.** In your copy, change the default in `prune.py` from 7 to 10 and leave the README alone. Ask your agent, in a new session, to *review* the page without editing it. Does it notice?

**You can now** test a page by predicting, give an agent a request that exposes disagreements, and mark the answer against the source. Do the same with one page of your own project.

<p align="center"><img src="../assets/colophon.svg" width="400" alt=""></p>

<p align="center"><a href="../README.md#reading-room">Reading room</a> · <a href="how-it-works.md">Next: How it works →</a></p>
