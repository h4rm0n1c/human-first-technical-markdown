<p align="center"><sub>FIELD GUIDE &nbsp; / &nbsp; THE EIGHT INFLUENCES</sub></p>

<h1 align="center">Eight ways into one small panic</h1>

<p align="center"><a href="#how-do-i-do-it">Do it</a> · <a href="#am-i-the-only-one-lost">Lost</a> · <a href="#what-does-that-word-mean">Words</a> · <a href="#why-is-it-like-this">Why</a> · <a href="#what-does-it-look-like">Picture</a> · <a href="#what-exactly-does-it-do">Exactly</a> · <a href="#what-did-nobody-tell-me">Untold</a> · <a href="#do-i-really-understand-it">Test</a></p>

You are hunting a bug, so you check out last week's commit. You find the bug, fix it and commit the fix. You go back to `main`. The fix is gone, and you dimly remember Git saying something about a *detached HEAD*.

One reader wants the commit back. Another wants to know what just happened, and a third wants to know why anyone would design it this way. A good technical book knows which of them it is talking to. Here are eight answers to the same small panic, each borrowed from a tradition that is unusually good at one of those questions. After each one, **The move** names what you just saw so you can use it elsewhere.

## How do I do it?

<sub>AFTER <b>SAMS TEACH YOURSELF</b></sub>

You will lose a commit on purpose and get it back. You need Git 2.28 or later, with your name and email already configured.

1. Make a practice repository with two commits.

   ```sh
   git init -b main lost-and-found
   cd lost-and-found
   git commit --allow-empty -m "one"
   git commit --allow-empty -m "two"
   ```

2. Step back to the first commit, then make a new one there.

   ```sh
   git switch --detach HEAD~1
   git commit --allow-empty -m "found the bug"
   ```

3. Return to `main`. Git warns that you are leaving one commit behind.

   ```sh
   git switch main
   ```

4. Give the lost commit a name, then look for it.

   ```sh
   git branch rescue 'HEAD@{1}'
   git log --oneline --all --graph
   ```

   Your commit IDs will differ. The shape will not:

   ```text
   * 11c93c6 two
   | * 4d8cf84 found the bug
   |/
   * ff83928 one
   ```

**Q. Why `HEAD@{1}`?** It means "where HEAD was one move ago". If you have moved since, run `git reflog` and use the ID beside your commit.

**Exercise.** Do it again, but name the commit *before* you leave it. Which step disappears?

> **The move.** Start with something that works. Keep each step small enough to check, show the result, answer the question the reader has just thought of, then hand over the controls.

## Am I the only one lost?

<sub>AFTER <b>FOR DUMMIES</b></sub>

No. Git has a message that says `HEAD detached`, and it prints it in the same calm tone it uses for everything else. Nobody reads those words for the first time and thinks, "Ah, a routine navigational state."

Your head is fine. So is your repository. You have walked into the library, taken an old book off the shelf and started writing a new chapter without telling the librarian what to call it. The chapter exists. It just isn't in the catalogue.

Two things to remember, and you may forget the rest:

- **Looking around while detached is harmless.** Look all you like.
- **If you commit something you want, name it before you wander off:** `git switch -c my-fix`

> **The move.** Say the embarrassing part out loud, and aim the joke at the software. Then cut the subject down to what matters today. The reader's intelligence was never in question.

## What does that word mean?

<sub>AFTER <b>THE COMPLETE IDIOT'S GUIDE</b></sub>

**What is a branch?** A name for one commit. When you commit on a branch, the name moves forward to the new commit.

**What is HEAD, then?** Git's note of where you are. Usually it says "on `main`". It can also hold a commit's ID, with no branch involved.

**So what got detached?** HEAD, from the branch names. Your files and your history stay attached to everything they were attached to before.

| You may have heard | What is going on |
| --- | --- |
| "Detached HEAD is an error." | It is a normal state. Checking out a tag puts you there. |
| "Git deleted my commit." | The commit is still stored. No branch leads to it. |
| "I should clone the repository again." | Please don't. The record you need for the rescue exists only in the copy you have. |

> **The move.** Follow the order in which questions occur to a person, not the order in which the system was built. Define a word at the moment it blocks the way, and give the popular wrong answer its own hearing.

## Why is it like this?

<sub>AFTER <b>OXFORD VERY SHORT INTRODUCTIONS</b></sub>

It is tempting to picture a branch as a container: commits go into it, and leaving it means leaving them inside. Most of what is confusing about Git follows from that picture, because Git has no containers. It has commits, each of which records its parents, and it has names, which point at commits. A branch is one of the names. History is not kept in the branch; it is what you find by starting at the name and walking backwards.

This makes a branch almost free, since creating one only writes down a name. It also separates two questions that a container would answer together: whether a piece of work exists, and whether anyone can find it. A commit made on a detached HEAD exists as fully as any other. What it lacks is a way in.

One could object that software should not let people make work they cannot find. Git's authors plainly felt the difficulty. When the feature first appeared, in the [release candidates for version 1.5.0](https://lkml.indiana.edu/0701.1/1305.html) in January 2007, it was marked experimental, and changes adding safety checks for leaving the state arrived alongside it. The warning you saw is a descendant of that unease. The design remains a compromise: Git will let you work without a name, and will ask, once, whether you meant to.

**Further reading:** [Git Internals: Git References](https://git-scm.com/book/en/v2/Git-Internals-Git-References), in *Pro Git*.

> **The move.** Choose one idea and follow it in connected prose. Put the natural misconception first, show what the better idea explains, give the objection its due and say where the matter stays unsettled.

## What does it look like?

<sub>AFTER <b>DK BIG IDEAS SIMPLY EXPLAINED</b></sub>

<p align="center"><img src="../assets/where-head-points.svg" width="780" alt="Three panels. One: HEAD points to main, and main points to commit B. Two: HEAD points straight to new commit C, which grew from A. Three: HEAD points to main again, and nothing points to C."></p>

**Follow the dark label.** In the first panel HEAD reaches a commit *through* `main`. In the second it goes alone. In the third it has gone back, and C has nobody pointing at it. C never moves.

> **The move.** Draw the relationship that prose has to describe one piece at a time. Keep everything still except the thing that changes, and use the caption to tell the eye where to go.

## What exactly does it do?

<sub>AFTER <b>O'REILLY</b></sub>

HEAD is a *symbolic ref* when attached and a plain object ID when detached. Scripts should test which one it is:

```sh
if branch=$(git symbolic-ref -q --short HEAD); then
  echo "on $branch"
else
  echo "detached at $(git rev-parse --short HEAD)"
fi
```

| Check | Attached to `main` | Detached |
| --- | --- | --- |
| `git symbolic-ref -q HEAD` | Prints `refs/heads/main`; exits 0 | Prints nothing; exits 1 |
| `git branch --show-current` | Prints `main` | Prints nothing |
| `.git/HEAD` (default `files` ref format, main worktree) | `ref: refs/heads/main` | A full object ID |

Use the commands in scripts. Reading `.git/HEAD` yourself ties the script to one storage format, and linked worktrees keep their HEAD elsewhere.

> **The move.** Give working code, the exact contract and the conditions under which it stops holding. Someone will build on this page, so write for the person debugging it at work.

## What did nobody tell me?

<sub>AFTER <b>THE MISSING MANUAL</b></sub>

**The rescue has a deadline.** Git can find your lost commit because the reflog remembers where HEAD has been. By default, entries that no longer lead back to the current tip become eligible for removal [after 30 days](https://git-scm.com/docs/git-gc). Once that entry is gone, clean-up may remove the commit too.

**The reflog never leaves your machine.** It isn't pushed, and a fresh clone doesn't get yours. If the commit was made on a laptop, the rescue happens on that laptop.

**`git switch` asks first; `git checkout` doesn't.** Give `git switch` a bare commit and it refuses until you add `--detach`. `git checkout` takes you straight there. If you keep detaching by accident, change which command your fingers know.

> **Power users' corner.** Just left, and only just noticed? `git switch -c my-fix '@{-1}'` creates a branch at the place you came from and puts you on it. The better-known `git switch -` won't help here: it refuses to return to a commit that has no branch.

> **The move.** Write down what a colleague would lean over and tell you. Deadlines, defaults and the trap between two similar commands are often true, documented and nowhere near the page the reader is on.

## Do I really understand it?

<sub>AFTER <b>THE FEYNMAN TECHNIQUE</b></sub>

**First attempt, no jargon.** Git keeps a note saying where you are. I made a commit while the note pointed at a commit instead of a branch. Then I moved the note, and the commit went missing.

**Where does that break?** On "went missing". The commit is stored, so why doesn't `git log` show it? Saying "because HEAD was detached" only repeats the label.

**Go back and look.** A commit records its parents. It does not record its children. `git log` starts at a name and walks through parents, so standing on `main` it can never step *forward* to a newer commit that grew from an older one.

**Second attempt.** Every commit points backwards. To find the newest one you need a name for it. I made one and never gave it a name.

**Now test it on something new.** You run `git branch -D rescue`. HEAD was never detached. What happens to the commit?

<details>
<summary>Check your prediction</summary>

The same thing. The commit is still stored, and `git log --all` no longer shows it, because the last name leading to it is gone. Git even prints the ID as it deletes the branch: `Deleted branch rescue (was 4d8cf84).` Run `git branch rescue 4d8cf84`, with your own ID, and it is back.

If you predicted that, you understood names and commits. If you only learned a cure for detached HEAD, this one would have surprised you.

</details>

> **The move.** Explain it plainly, find the word that is doing the work of an explanation, go back to the evidence and try again. Then predict a case the explanation was not built for.

---

## Choosing

This page is a tasting tray. A single real page should not serve all eight. Ask what the reader has come with, let one tradition lead, and bring in another only when a second question turns up.

A whole *publication* is different. Over its lifetime a project will be asked every one of these questions, so its documentation needs an answer to each somewhere, [written about the project itself](../SKILL.md#3-give-the-whole-publication-all-eight).

Here is the same subject as it might appear in a project's troubleshooting guide:

> ### My commit vanished after I switched branches
>
> It is still there. You committed while no branch was checked out, so nothing has a name for it yet.
>
> ```sh
> git reflog                      # find the line with your commit message
> git branch my-fix <commit-id>   # give it a name
> ```
>
> Do this in the same clone, and soon: by default Git may forget the trail after 30 days.

It has reassurance from *Dummies*, a mechanism in one clause, commands you can check and the deadline from *The Missing Manual*. It names none of them, and has no need to.

<p align="center"><a href="charter.md">← Charter</a> · <a href="../SKILL.md">Skill</a> · <a href="publishing.md">Field guide →</a></p>
