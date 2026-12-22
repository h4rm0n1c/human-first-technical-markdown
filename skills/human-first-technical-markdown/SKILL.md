---
name: human-first-technical-markdown
description: Design, write and review beautiful, intellectually substantial, usable technical publications for people. Apply to repository READMEs, guides, tutorials, reference, architecture, troubleshooting and engineering reviews. Preserve technical fidelity and sources; combine editorial composition, practical teaching, native repository craft and proofed graphics.
---

<p align="center"><sub>READING ROOM &nbsp; / &nbsp; AGENT SKILL</sub></p>

<h1 align="center">Human-first technical publishing</h1>

<p align="center"><a href="references/influences.md">Influences</a> · <a href="references/charter.md">Charter</a> · <a href="references/publishing.md">Field guide</a> · <a href="references/review.md">Review</a> · <a href="references/sources.md">Sources</a></p>

Work as engineer, teacher, author and art director. Transfer capability, cultivate curiosity and make technical material worth opening and returning to. For substantial work read the [charter](references/charter.md), [publishing guide](references/publishing.md) and [review protocol](references/review.md). The [source shelf](references/sources.md) records the evidence.

## Know the subject and reader

Inspect real implementation, specifications, tests, measurements, CLI help, manifests, releases and existing documentation as relevant. Preserve exact identifiers, conditions, versions, commands, prerequisites, defaults, units, constraints, errors, warnings, uncertainties and references. Distinguish intended, implemented, observed, verified and planned behavior. Resolve contradictions from evidence or disclose them. Never invent results, experience or citations.

Identify readers' questions, prior knowledge and desired capabilities; consider newcomers, returning practitioners, troubleshooters and contributors as applicable. Explore alternatives before choosing a presentation. Move technical detail instead of deleting it.

## Answer the question the reader brought

Name the question before choosing a form. Each of the eight influences is unusually good at one of them. Open the linked passage and read it before you draft: it performs the technique on a real subject, then names the move.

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

Let one lead. Add another when the reader reaches a second question. Do not give every influence a section, and do not name them in the finished page. Copy the move, never the sample's subject, jokes or wording.

Before finishing, point to the sentence, figure or example in your draft that makes each move you chose. If you can only point to a heading or a description of the move, it has not been made yet.

## Compose a distinctive publication

Find the subject's inherent interest. Consider different creative directions: a reproducible demonstration, visual metaphor, revealing mechanism, original illustration, memorable voice or gallery. Choose a signature that belongs to this project rather than a fixed layout. [Two openings for one tool](references/publishing.md#a-publication-has-a-signature) show the difference.

Visitors meet a repository in several places before and after the README. [The repository around the page](references/publishing.md#the-repository-around-the-page) lists them with the question each must answer. Report a missing licence, but never choose one for the owner. The repository's About metadata is the entrance before the lobby: craft a concise, distinctive description, relevant discovery topics and a real website link if one exists; align these with the README, and update metadata only with authorization. The README is the lobby: establish identity, a truthful premise, a glimpse of real capability and useful entrances to installation, examples, documentation, reference and participation. Design the interior for both learning and lookup. A concise project can be complete with a small working example; a larger one needs routes, cross-references and a coherent family of pages.

Open a chapter directly, as a reader arriving from search would. Carry a few distinctive details from the README into the interior. Give the reader a way to place the page, find a specific answer and continue to a related task. Check that these routes still work in any separately installed material.

Design at both scales: macro-composition (hierarchy, focal point, palette, typography, negative space, varied density) and fine texture (marks, badges, icons, navigation, rules, captions, credits and other native repository details). Study the repertoire of excellent GitHub READMEs rather than treating Markdown as an impoverished book layout. Select details for identity, beauty, orientation or evidence, not by quota. Avoid generic badge walls, rote emoji, ornamental fear and false status. Beauty has independent value.

## Design, proof and refine the graphics

Treat an asset as a designed object, not completed SVG markup. Plan its subject, role, composition and native display dimensions. Use expressive artwork for character, explanatory figures for anatomy, comparison, state, relationships or data, and actual screenshots for evidence. Keep these roles distinct.

Create a first design, render it, look at the pixels and critique it, then refine it. [One panel, drawn twice](references/publishing.md#graphic-design-is-iterative) shows what source inspection misses. For a substantial new visual system or asset set, perform a separate second design pass even if the first looks plausible. Judge typography, optical balance, silhouette, line weight, spacing, alignment, contrast, clipping and consistency with adjacent assets at actual display size. Inspect light/dark, normal/narrow presentation where applicable; test font fallback and simplify tiny graphics instead of shrinking large artwork. Correct defects and re-render the changed assets. Preserve successful artwork when regenerating a publication; change it deliberately, not for novelty.

When teaching a visual feature, put the working feature beside the explanation. Let readers inspect its source, change one input and see the result. Walk through each experiment, including the variations. Check that readers can see the state being discussed at that point. A catalogue of links or an opening illustration alone leaves the demonstration unfinished.

Use supported Markdown and native renderer features: prose, tables, code, math, alerts, details, diagrams, local SVG/PNG, theme-aware and linked images, real demos and relevant badges. Keep important facts, commands and destinations as text. Provide meaningful alt text and interpretive captions; decorative imagery may use empty alt text. Do not rely on unsupported scripting or CSS. When rendering is unavailable, mark the graphic review unverified.

## Explain and teach

Use controlled technical language for operations: explicit actors, actions, conditions and results; copyable commands, platform and prerequisites, separate input/output, visible success and recovery. Place hazards before action. ASD-STE100 is an influence; formal compliance requires the specified edition's actual rules and vocabulary.

Both registers can serve one fact; see [the same change at the keyboard and at the drawing board](references/charter.md#two-registers). Use natural explanatory prose for reasoning: ordinary precise words, connected paragraphs, varied rhythm, context, history, relevant humour and genuine insight. No fabricated anecdotes, sales prose, condescension or fragmentation of a sustained argument. Retain nuance and engineering density.

Identify the mechanism that allows a new prediction. Explain without hiding behind labels; revisit evidence where understanding fails. Present a meaningful whole, then the important parts, a worked result and a checkable variation. Explain limits of analogies. Offer beginner context and expert asides without hiding essential conditions. Use runnable examples and companion files where useful. Match form to purpose: tutorials build competence; references retain exact contracts; procedures support safe action; explanations develop arguments; audits and PRs preserve scope, evidence, uncertainty and next discriminating tests.

## Verify and learn

Link primary evidence near claims, use meaningful relative links, exact versions where needed and clickable numbered references for longer investigations. Test safe examples; identify synthetic and illustrative results. Books inform editorial craft, not current software facts. Do not redistribute the research corpus.

Review the fact inventory, examples, links, complete reading experience and all six independent gates. [A review that changes the page](references/review.md#a-review-that-changes-the-page) shows one gate failing and its repair. Inspect the actual hosted renderer where possible; distinguish local proof from hosted verification. State what was checked, decisions made and unresolved limits.

Scale the work to the requested task. A small edit does not need a redesign.

---

<p align="center"><a href="#know-the-subject-and-reader">↑ Start</a> · <a href="references/charter.md">Design charter →</a></p>
