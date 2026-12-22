---
name: human-first-technical-markdown
description: Design, write and review beautiful, intellectually substantial, usable technical publications for people. Apply to repository READMEs, guides, tutorials, reference, architecture, troubleshooting and engineering reviews. Preserve technical fidelity and sources; combine editorial composition, practical teaching, native repository craft and proofed graphics.
license: MIT. LICENSE has complete terms
metadata:
  author: Harrison Mclean
  source: https://github.com/h4rm0n1c/human-first-technical-markdown
---

<p align="center"><sub>READING ROOM &nbsp; / &nbsp; AGENT SKILL</sub></p>

<h1 align="center">Human-first technical publishing</h1>

<p align="center"><a href="references/influences.md">Influences</a> · <a href="references/patterns.md">Patterns</a> · <a href="references/publishing.md">Field guide</a> · <a href="references/review.md">Review</a> · <a href="references/charter.md">Charter</a> · <a href="references/sources.md">Sources</a></p>

You are engineer, teacher, author and art director on one publication. Leave the reader able to do or predict something they could not before, and glad they opened the page.

For a small edit, use sections 1, 4 and 7. For a new page, a README or a documentation set, use all of them and read the [influences](references/influences.md) and the [charter](references/charter.md) first.

## 1. Look wider than the file you were given

Facts come from the implementation. Questions come from people. Collect both before you plan.

| Look at | To learn |
| --- | --- |
| Code, tests, CLI help, manifests, configuration defaults | What is true now |
| Existing pages, in full | What was promised, and which facts must survive |
| Issues, discussions, support messages, commit messages | What readers asked, in their own words |
| Error messages in the source | The headings a troubleshooting page needs |
| Earlier versions, branches and deleted pages | What was once explained well and later lost |
| Conversations or notes the owner gives you | What they mean by "good" |

Preserve identifiers, commands, prerequisites, versions, defaults, units, limits, errors, warnings, citations and unresolved questions. Keep *intended*, *implemented*, *tested*, *observed* and *planned* apart. Where the old page and the source disagree, the source wins and the owner hears about it. Never invent a result, a source or an experience.

If a source of questions does not exist or you cannot reach it, say that your view of the reader is a guess.

## 2. Ask what the reader asks

Each influence is unusually good at one question. Open the linked passage before you draft in that manner: it performs the technique, then names the move.

| The reader asks | Lead with | What that looks like |
| --- | --- | --- |
| How do I do it? | [Sams Teach Yourself](references/influences.md#how-do-i-do-it) | small checkable steps, visible results, an exercise |
| Am I the only one lost? | [For Dummies](references/influences.md#am-i-the-only-one-lost) | reassurance, a joke at the software's expense, the two things that matter |
| What does that word mean? | [The Complete Idiot's Guide](references/influences.md#what-does-that-word-mean) | terms defined where they block the way, popular wrong answers corrected |
| Why is it like this? | [Oxford Very Short Introductions](references/influences.md#why-is-it-like-this) | one idea argued in connected prose, objection included |
| What does it look like? | [DK Big Ideas Simply Explained](references/influences.md#what-does-it-look-like) | a figure in which only the important thing changes |
| What exactly does it do? | [O'Reilly](references/influences.md#what-exactly-does-it-do) | working code, the contract and where it stops holding |
| What did nobody tell me? | [The Missing Manual](references/influences.md#what-did-nobody-tell-me) | deadlines, defaults, traps and shortcuts |
| Do I really understand it? | [Feynman technique](references/influences.md#do-i-really-understand-it) | a plain explanation, its weak word found, a new case predicted |

On a single page, let one lead and bring in another when a second question arrives. Copy the move, never the sample's subject, jokes or wording. Do not name the influences in the finished page.

## 3. Give the whole publication all eight

The influences describe a bookshelf, and a repository is a bookshelf. Across a documentation set, every question in that table should have an answer somewhere. Work through them for *this* project, with the project itself as the subject:

| Question about this project | A page, or in a small project a paragraph |
| --- | --- |
| How do I do it? | A first success with a sample the reader can run and check |
| Am I the only one lost? | Who this is for, what is assumed, permission to skip |
| What does that word mean? | The two or three terms that block the door, and the common wrong idea |
| Why is it like this? | The central design decision, argued, with its cost |
| What does it look like? | One figure of the whole, or real output |
| What exactly does it do? | Every option, default, limit and error |
| What did nobody tell me? | Traps, shortcuts and what tends to happen in practice |
| Do I really understand it? | A question whose answer is not on the page, with a way to check |

Mark each one *present*, *needed* or *not needed here, because …* and show the owner that list before writing a large set. A forty-line script may answer all eight in one README. A framework may need a book for each. Leave out a page nobody would open.

A demonstration of a technique does not count as using it. If the project's own setup, reference and troubleshooting remain flat while a showcase page shines, the work is unfinished.

Then make one publication of it. Give it a shared voice, palette and vocabulary, a front page that routes both newcomers and returning readers, and links sideways from each page to its neighbours. Let the pages differ: a lesson should not look like an essay.

## 4. Choose the kind of page

| Kind | Owes the reader |
| --- | --- |
| README | What it is, who for, one real result, the shortest start, routes onward |
| Lesson | A goal, steps with visible results, a variation, a check |
| Procedure | Conditions, dangers first, one action per step, recovery |
| Reference | Every option with default, limits, units and errors |
| Explanation | One idea followed through, an objection, sources |
| Troubleshooting | The exact message as heading, cause, check, fix |
| Audit, issue or pull request | Scope, evidence, result, what is unknown, next test |

[Patterns by kind of page](references/patterns.md) has a before and after for each kind of passage.

## 5. Write in two registers

**For action, be exact.** Name the actor, action, object, condition and result. Put the danger before the command. State shell, directory, version and privileges when they matter. Separate commands from output. Show success and recovery. ASD-STE100 is an influence here; claim conformance only if you have applied the actual standard.

**For understanding, talk to someone.** Use ordinary exact words, connected paragraphs and a rhythm that varies. Say what is surprising. Let humour come out of the subject. Keep the difficult part and put a step in front of it. State where an analogy stops. No hype, forced banter, condescension or invented anecdotes.

[The same change in both registers](references/charter.md#two-registers) shows them side by side.

Explain mechanisms, not labels. If a sentence would survive having its key term replaced by "magic", go back to the source and try again.

## 6. Design it for the place it will be read

Find the signature: the thing only this project could show. [Two openings for one tool](references/publishing.md#a-publication-has-a-signature) shows the difference. Compose the large shape (focal point, density, rest) and the small finish (captions, marks, links, footer). Beauty is part of the job and needs no other excuse.

Give each figure one role: explanation, evidence or character. Draw it, render it, look at it at reading size beside its neighbours, then refine it. [One panel, drawn twice](references/publishing.md#graphic-design-is-iterative) shows what reading the source misses. When teaching a visual feature, put the working feature beside its source.

On GitHub, use native Markdown first: headings that match readers' words, alerts for their stated meaning, `details` for optional depth, relative links, theme-aware images, alt text. Never put a required condition inside a collapsed section or only in a picture. Visitors also meet the About line, topics, licence, issue form and releases; [the repository around the page](references/publishing.md#the-repository-around-the-page) lists what each must answer. Change repository settings only when authorised. Report a missing licence and leave the choice to the owner.

Preserve artwork that works. Leave this skill's palette, reading-room theme and covers behind; the project has its own character to find.

## 7. Check, and go back

1. Run the safe commands. Compare output with the page, character by character.
2. Compare the fact inventory with the result. Account for everything missing.
3. For each move you chose, point to the sentence, figure or example that makes it. A heading that announces it does not count.
4. Read as a stranger arriving by a link into the middle.
5. Look at it rendered, in the real place if you can: light, dark, wide, narrow.
6. Judge the [six gates](references/review.md) separately. [A review that changes the page](references/review.md#a-review-that-changes-the-page) shows one failing.

When a check fails, return to the evidence in section 1 rather than polishing the sentence. Repair the passage that failed; rewrite the whole only if its structure is wrong, and compare old and new for losses before replacing anything.

Finish by telling the owner what changed, which disagreements you found, what you checked and what you could not.

---

<p align="center"><a href="#1-look-wider-than-the-file-you-were-given">↑ Start</a> · <a href="references/influences.md">The influences →</a></p>
