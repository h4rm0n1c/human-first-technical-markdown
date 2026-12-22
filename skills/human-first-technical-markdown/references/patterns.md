<p align="center"><sub>PATTERN BOOK &nbsp; / &nbsp; BEFORE AND AFTER</sub></p>

<h1 align="center">Patterns by kind of page</h1>

<p align="center"><a href="#an-opening">Opening</a> · <a href="#a-choice">Choice</a> · <a href="#a-behaviour">Behaviour</a> · <a href="#a-procedure-that-can-hurt">Procedure</a> · <a href="#a-parameter">Parameter</a> · <a href="#a-result">Result</a> · <a href="#a-pull-request">Pull request</a> · <a href="#a-limitation">Limitation</a></p>

The projects here are invented. The mistakes aren't. Find the kind of passage you are writing, look at what changed, then make the same change with your own facts.

## An opening

> **Before.** Prune is a robust and flexible solution for backup lifecycle management.
>
> **After.** Your backup folder fills up. Prune finds the oldest `.zip` files in it and, when you say so, deletes them.

The reader's situation comes first, then what the program does, then the reassurance. "When you say so" is carrying a fact from the code.

## A choice

> **Before.** The application provides a comprehensive monitoring solution with multiple supported deployment modalities.
>
> **After.** Run the monitor as a desktop app or as a headless service. Both collect the same metrics. The service also gives you a read-only dashboard in the browser.

Say what is the same, then what differs. That is all a person needs to choose.

## A behaviour

> **Before.** Improved reliability and enhanced recovery mechanisms.
>
> **After.** When a remote query times out, the monitor keeps the last good sample. An empty reply that arrives successfully clears it. A brief network failure is therefore not mistaken for a finished job.

Trigger, action, consequence. If you don't know why the authors chose it, describe the effect and leave the motive out.

## A procedure that can hurt

> **Before.** Run `migrate --force`. Note that existing sessions will be removed.
>
> **After.** This signs everyone out, and it can't be undone. If people are working, wait.
>
> 1. Back up the database: `pg_dump app > app.sql`
> 2. Run `migrate --force`.
> 3. Check for `Schema is up to date`. If you see anything else, restore the backup before trying again.

The danger is above the action. Each step has one action, and the last one says how to recover.

## A parameter

> **Before.** `--keep`: sets the retention count.
>
> **After.** `--keep N`: number of files to keep, newest first. Integer, at least 1. Default `7`. A lower value exits with status 2 and deletes nothing.

Meaning, unit, limits, default, failure. An expert reference can stop there.

## A result

> **Before.** The driver now supports all three platforms.
>
> **After.** The Linux x86-64 build and the live sampler test passed. The Windows binary cross-built; live collection is untested. The macOS job was cancelled before running any steps.

Built, tested and observed are three claims. A maintainer can plan from the second version.

## A pull request

> **Before.** Refactors cache handling and fixes several issues.
>
> **After.** Opening a deleted project showed its old title, because the cache was keyed by name and names get reused. It is now keyed by ID. The new test fails on `main` and passes here. I haven't measured the effect on start-up time.

What was wrong, why, what changed, the evidence, the gap. There are no headings, because it doesn't need them.

## A limitation

> **Before.** Performance may vary with large datasets.
>
> **After.** The whole file is read into memory, so a 4 GB log needs at least 4 GB of free memory. For larger files, split them first.

Give the mechanism and the reader can work out their own case.

---

<p align="center"><a href="influences.md">← The influences</a> · <a href="../SKILL.md">Skill</a> · <a href="publishing.md">Field guide →</a></p>
