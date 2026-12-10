---
name: human-first-technical-markdown
description: Write, revise, review, or restructure technical documentation for humans, including README files, user and developer guides, build instructions, architecture notes, troubleshooting, port audits, engineering reports, API documentation, and substantive PR or issue explanations. Apply when documentation is dense, difficult to navigate, mechanically generated, stale, or needs a human-centred editorial pass. Preserve technical precision, source links, reproducibility, and the project's voice while improving comprehension and practical capability.
---

# Human-First Technical Markdown

Transfer capability, not merely information. Aim for high information density with low cognitive friction. The reader should leave able to use the system, reason about its behaviour, diagnose failures, and know where to learn more.

Draw on the instructional progression of classic Sams books, O'Reilly's technical depth, the approachability of For Dummies and The Complete Idiot's Guide, The Missing Manual's practical detail, Head First's mental models, simplified technical English, GOV.UK plain language, and Coding Horror's engineering curiosity. Distil their useful properties; do not imitate an author's voice or manufacture a period aesthetic.

## 1. Establish the facts before writing

- Identify the intended reader, their task, assumed knowledge, and the document's role in the repository. Preserve the established spelling, terminology, conventions and technical audience.
- Inspect existing documentation, implementation, manifests, CLI help, tests, CI, release artefacts, and relevant history. Read the actual source rather than inferring behaviour from filenames or previous prose. Trace important claims to evidence.
- Separate intended behaviour, implemented behaviour, verified behaviour, and planned work. Record the relevant version, commit, platform, configuration, and date when they change the meaning of a claim. A successful cross-build is not a live-platform test; a defined CI job is not a successful run; a proposed fix is not a shipped feature.
- When evidence conflicts, identify the discrepancy. Resolve it where possible; otherwise retain the uncertainty. Never invent commands, paths, results, benchmarks, citations, or supported platforms.
- Before a large rewrite, inventory technical content: prerequisites, defaults, commands, examples, constraints, warnings, identifiers, failure cases, links and open work. Preserve these unless demonstrably obsolete, and account for substantive changes.

## 2. Organise around the reader's next action

Start with a concise orientation: what this is, who needs it, and what it enables. Give the shortest safe route to a useful outcome early. Explain enough of the mental model to make the next action intelligible; defer deeper mechanics until they help.

Choose structure by purpose, not a compulsory template:

- **README:** what it does, current status or variants if material, quick start, requirements, links to deeper guides.
- **Procedure:** purpose, prerequisites, ordered actions, expected result, verification, recovery or next step.
- **Architecture:** problem and constraints, system boundaries, components and their relationships, a representative flow, design decisions and tradeoffs, relevant failure behaviour.
- **Reference:** precise inputs, outputs, units, defaults, valid ranges, compatibility, errors, concise examples.
- **Troubleshooting:** observable symptom, discriminating checks, interpretation, remedy and verification. Avoid shotgun troubleshooting.
- **Engineering audit:** baseline and scope, observations, mechanism where known, verification, unresolved gaps, next discriminating test. Link directly to evidence.

Layer material for scanning and sustained reading. Put commonly needed facts where readers expect them. Link between documents instead of copying entire sections. Keep important caveats beside the affected action, not hidden in an appendix. Do not impose a new document hierarchy where a small local edit suffices.

## 3. Write like a competent engineer teaching another person

- Use ordinary, exact language. Prefer active verbs and concrete subjects. Name the component that acts, the state it changes, and the observable consequence.
- Introduce unfamiliar concepts before relying on them. Define acronyms when the intended audience needs it; preserve exact identifiers. Explain why a step matters when it helps the reader reason or recover.
- Use coherent paragraphs, varied sentence lengths and natural transitions. A compact paragraph can carry a connected idea better than five bullets. Short sentences are a tool, not an absolute rule.
- Be conversational without forced humour, condescension or over-familiarity. Do not use corporate filler, artificial enthusiasm, faux dialogue, theatrical contrasts, generic AI transitions, or repetitive summaries. Avoid claims such as seamless, robust, powerful, or production-ready without evidence.
- Do not confuse simplicity with shallowness. Keep the mathematics, hardware details, edge cases, protocols, caveats and failure modes that the reader needs. Explain them in a useful order. Increase length if it prevents misunderstanding; reduce it if it merely repeats.
- Use consistent terms for the same concept. Distinguish similar concepts explicitly. Write defaults, units, limits and state transitions precisely. Use descriptive names, not vague pronouns when the referent matters.

## 4. Make Markdown a reading interface

Use one H1, descriptive task- or concept-oriented headings, and a sensible hierarchy. Headings should help someone find a specific answer. Avoid heading inflation and a table of contents for a short page.

Use lists for genuinely parallel items, numbered lists for actions whose order matters, tables for compact comparisons and lookup, and fenced code blocks for runnable commands or source. Keep explanatory prose out of code blocks unless it is a useful comment. Use inline code for literal commands, paths, identifiers and values. Preserve syntax, indentation and significant whitespace.

Use diagrams to explain relationships, boundaries, data paths, lifecycles or state transitions that prose alone makes difficult. Mermaid is appropriate when supported by the target renderer. Label meaningful directions and distinguish control flow from data flow when necessary. Verify the diagram against the implementation. Supply a textual explanation so the diagram is not the only source of essential information.

Use supported warning/admonition syntax sparingly. Explain the hazard, when it applies, its consequence, and the safer action immediately before the risky step. Do not use callouts as decoration. Avoid emoji, decorative dividers and bolded sentence fragments that compete with genuine signals.

## 5. Make instructions reproducible

- State the operating system, shell, working directory, prerequisites, permissions and version constraints when relevant. Separate materially different platforms or modes; do not imply one command fits all.
- Show complete, copyable commands. Explain placeholders and substitutions outside the block. Avoid shell prompts, unexplained ellipses and hidden prerequisite steps. Use safe examples; never include real credentials.
- Explain what success looks like: an output, status, window, expected state, or verification command. For risky operations, describe side effects, rollback or recovery if supported. Distinguish optional steps from required ones.
- Test commands and examples in the appropriate environment when possible and safe. Otherwise label untested claims as such. Do not alter a live system merely to verify documentation without authorization.

## 6. References are part of the explanation

Use primary sources: repository code and tests, specifications, vendor documentation, maintainer decisions, release notes, and reproducible measurements. Put references close enough to claims that readers can verify them. Prefer stable links to exact revisions or versions for historical or reproducibility-sensitive claims. Check paths, anchors and destinations; never manufacture a URL or citation.

For repository documentation, use descriptive relative Markdown links to related pages, code and tests; use meaningful external link labels for primary sources. For longer technical essays, investigations and reports, prefer numbered square-bracket citations such as [1] and [2] in the prose, reusing the same number for the same source, followed by a References section with full clickable URLs and known bibliographic details. Keep raw URLs out of the narrative unless the URL is itself the subject or a necessary operational example. Use an established project citation scheme when one exists.

Citations support claims, not decorations. Do not attach an irrelevant source to a technically plausible assertion. Distinguish a source's statement from your inference.

## 7. Perform the editorial pass

1. Map the audience, document roles, existing content and evidence. Read only the additional reference material that helps the task.
2. Fix the factual and structural problems first. Arrange material in the order readers need it. Move detail rather than delete it when placement is the issue.
3. Rewrite locally for clarity and continuity. Retain useful existing prose and project voice. Remove duplication, not substance. Use headings, tables and diagrams only where they improve retrieval or understanding.
4. Audit the result against the original content and source evidence. Check commands, links, anchors, heading hierarchy, examples, tables, code fences, diagram semantics and any changed claims. Run relevant existing documentation checks when available.
5. Report what changed, what was verified, what could not be verified, and any intentionally retained gaps. Do not claim the documentation is tested merely because the Markdown parses. Avoid unrelated changes to code or project policy.

## 8. Acceptance gate

Before returning the work, check:

- Can the intended reader identify the purpose and reach a first useful result without guesswork?
- Can they understand the mechanism, constraints and failure states at the depth appropriate to this document?
- Can they find a specific fact quickly, follow the commands, and verify the outcome?
- Is every material technical claim preserved, corrected with evidence, or explicitly marked uncertain? Are evidence and inference distinct?
- Are references usable, relevant and traceable? Does the writing sound like a knowledgeable person rather than a template?
- Is there any needless scaffolding, repetition, or loss of technical nuance? If so, revise it.

A document passes when it increases the reader's ability to act and reason without reducing its factual integrity. Do not equate passing with word count, heading count, readability scores, or stylistic uniformity.

## Additional references

- [Editorial patterns and examples](references/editorial-patterns.md): use for difficult rewrites, engineering audits and review prose.
- [Provenance and influences](references/provenance.md): background and the verified guiHTOP case study; not a required reading step for routine documentation.
