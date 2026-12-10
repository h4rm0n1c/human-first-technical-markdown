---
name: human-first-technical-markdown
description: Write, revise, review, or restructure technical documentation for humans, including README files, user and developer guides, build instructions, architecture notes, troubleshooting, port audits, engineering reports, API documentation, and substantive PR or issue explanations. Apply when documentation is dense, difficult to navigate, mechanically generated, stale, or needs a human-centred editorial pass. Preserve technical precision, source links, reproducibility, and the project's voice while improving comprehension and practical capability.
---

# Human-First Technical Markdown

Think like a technical author, a teacher and a book designer at once. Transfer capability, not merely information. Make technically substantial material inviting to explore, easy to navigate and rewarding to return to. The reader should leave able to act, reason, diagnose and build.

Our model is the best of classic computer books translated into the medium of modern Markdown: the practical lessons of Sams, the visual navigation and welcoming voice of Dummies, the technical depth of O'Reilly, the hidden operational knowledge of The Missing Manual, the illustrated mental models of Head First, and the curious, observant engineering prose of Coding Horror. Combine these with exact technical English and evidence discipline. Do not imitate an author's individual voice, publisher branding or obsolete technical advice.

A document is a designed reading experience, not a collection of correctly worded sections. On a substantial new page or rewrite, plan both the teaching sequence and the visual composition. Consult [the publishing studio](references/publishing-studio.md) for the techniques, sources and examples. For a small patch, retain the existing design rather than imposing a new one.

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

## 4. Compose the page as a technical publication

Design the reading surface before polishing sentences. Sketch the opening viewport, section order, visual focal points and how readers will locate a fact on their second visit. Make the title, introduction and first substantive example earn their space. Give substantial pages a recognizable editorial rhythm: explanation, example or illustration, interpretation, then the next question. Do not mechanically repeat that sequence where it does not fit.

- Use a short, distinctive opening grounded in the subject: a problem, a recognizable situation, a result worth attaining, or a concrete observation. A quick-start README should still give immediate access to installation and usage.
- Choose a visual vocabulary suited to the subject and renderer. Consider a meaningful lead figure, annotated screenshots of real software, labelled illustrations, diagrams, comparison figures, terminal transcripts, tables, syntax panels, typographic emphasis, numbered figures or captions, purposeful dividers, and recurring sidebars. Use a consistent accent, geometry and level of detail when creating local assets. Avoid imitating publisher logos or inventing screenshots.
- Give distinct kinds of information distinct treatments. Use headings for structure, prose for connected reasoning, numbered steps for actions, code fences for inputs and outputs, small tables for actual comparisons, figures for relationships and spatial structure. For GitHub, use native Note, Tip, Important, Warning and Caution alerts where their meanings fit. A useful technical aside may use a labelled paragraph or a collapsed section. Reserve alerts for content that benefits from separation; never hide a critical condition.
- Pair each illustration with a question it answers and a brief interpretive caption. Place it near the relevant explanation. Make real interfaces visible when their appearance matters. Show a change over time with a sequence, a topology with a diagram, a data relationship with a small plot. Verify against source evidence; identify conceptual drawings and illustrative output as such.
- Treat whitespace, rhythm, density and scale as editorial tools. Break a long homogeneous sequence with a meaningful example, figure, aside or change of form. Keep a deliberate reading order and a clear dominant focal point per section. A page should have contrast without becoming a grid of cards, badge wall, emoji parade or marketing landing page.
- For GitHub, prefer native Markdown and locally stored accessible SVG/PNG assets; use Mermaid where supported. Give images alt text, readable labels and captions as needed. Check small-screen legibility, light/dark themes, image scale, link text, contrast and the fallback reading experience. Use `<details>` for truly optional depth; never make essential steps require expansion. A restrained thematic divider or icon is welcome when it actually navigates or explains. Avoid arbitrary HTML, CSS or visual tricks unsupported by the target renderer.

Do not prescribe a quota of visuals, boxes, headings or words. For substantial teaching or overview material, explicitly consider how to convey each major idea visually; choose the most informative forms and justify omission where the subject genuinely needs only text. A compact API entry need not look like a chapter.

## 4a. Teach by demonstration and discovery

Use worked examples with a recognizable goal, exact input, observable output and an explanation of the mechanism. A command without a result or interpretation is usually half an example. For code, introduce the problem before the listing; explain the significant lines afterwards, not every token. Label synthetic or illustrative output. Where appropriate, provide runnable sample files rather than embedding an entire project in the guide.

Build a sequence of attainable discoveries. Begin from something familiar, introduce one new conceptual dependency at a time, and reconnect it to earlier knowledge. Show a plausible mistaken assumption and the observation that resolves it. Contrast alternatives and explain when each is appropriate. Include an optional experiment, diagnostic challenge, small modification or exercise with a way to check the answer when it would deepen understanding. Do not turn routine reference material into compulsory homework.

Show expert knowledge that makes the subject worth reading: the practical shortcut, the overlooked control, the reason for a surprising default, the edge case that distinguishes a real mechanism from a simplified model. Explain it with evidence rather than theatrical mystery or trivia. In longer material, allow historical context and an occasional humane aside where they help the narrative.

## 4b. Design for two journeys through the same material

For substantial documentation, design both the first reading and the return visit. A learner follows the sequence of discoveries; a returning practitioner jumps straight to a task, symbol, decision or error. Make both routes work without duplicating the whole document.

- Give the reader a map of the publication: a compact, descriptive route to the task guide, explanation, reference and troubleshooting material as appropriate. In a longer guide, use stable anchors, meaningful headings, cross-references and a small topic index; in a short README, keep the map light. Link directly to specific sections rather than repeatedly sending the reader to a home page.
- A substantial lesson can start with a whole working example and its result, then dissect it. Teach only the conceptual prerequisites needed to make the next discovery; name deferred details and link to them. Explain the invariant or transferable idea after the reader has something concrete to attach it to.
- Offer optional on-ramps for readers missing a prerequisite and optional expert asides for people who want implementation depth or edge cases. Do not force every reader through both. Keep prerequisites, correctness conditions and warnings in the main path when essential. Use descriptive details summaries or short labelled insets where supported.
- For a technical API or hardware chapter, provide concept, usage and exact reference as distinct routes when warranted. The reference can be dense: signatures, parameter meanings, units, limits, register layouts, return values, state conditions and error cases. Link the relevant references from the teaching path.
- When an example teaches a mechanism, show its input, result, interpretation and a variation that changes one condition. Give a way to check the answer. Provide small runnable companion files or sample projects with dependencies and reproducible commands when helpful. Keep them in the repository and test them where safe; distinguish verified output from illustrative output. Avoid duplicating a large listing in several places.
- Use pictures as evidence or explanation, not just as decoration. Annotate the exact region a reader needs to inspect; label the important fields, changes and relationships. A caption must tell the reader what the figure demonstrates, not merely identify the picture. Show a before/after or two contrasting conditions when the comparison reveals the mechanism.
- Make the voice worth reading: anticipate a plausible misconception or frustration and answer it at the moment it occurs. Show why a detail matters in practice. Use a familiar analogy only when its correspondence is clear, and identify where it breaks. Let appropriate humour arise from the subject, not from obligatory jokes or fake enthusiasm.

For difficult work, consult [the primary-source field notes](references/source-study.md) and the [publishing studio](references/publishing-studio.md). A counter-rate specimen in the distribution repository's documentation demonstrates several of these patterns together in this repository; it is an illustration of the method, not a requirement to use its particular design or runtime.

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
4. Review the rendered reading experience (or a local preview if available) as well as the source. Check first impression, navigation, visual rhythm, caption legibility, light/dark and narrow layouts, and the relationship of figures to prose. Audit the result against the original content and source evidence. Check commands, links, anchors, heading hierarchy, examples, tables, code fences, diagram semantics and any changed claims. Run relevant existing documentation checks when available.
5. Report what changed, what was verified, what could not be verified, and any intentionally retained gaps. Do not claim the documentation is tested merely because the Markdown parses. Avoid unrelated changes to code or project policy.

## 8. Acceptance gate

Before returning the work, check:

- Can the intended reader identify the purpose and reach a first useful result without guesswork?
- Can they understand the mechanism, constraints and failure states at the depth appropriate to this document?
- Can they find a specific fact quickly, follow the commands, and verify the outcome?
- Is every material technical claim preserved, corrected with evidence, or explicitly marked uncertain? Are evidence and inference distinct?
- Are references usable, relevant and traceable? Does the writing sound like a knowledgeable person rather than a template?
- Is there an inviting, subject-specific opening and a coherent visual hierarchy? Does the page have a deliberate visual rhythm, rather than a succession of indistinguishable paragraphs or lists?
- Can a first-time reader learn the subject in a coherent order, and can a returning reader jump directly to an answer? If the audience spans expertise levels, are both routes usable without forcing one group through the other's material?
- Does a substantial lesson offer something the reader can actually try, with a checkable result and an interpretation? Is there a useful path to exact reference or troubleshooting when the task requires it?
- Do the examples show the reader what happens and why? Are visuals accurate, legible and useful? Does the document reveal practical insight or a mental model, rather than only restating the interface?
- Is there any needless scaffolding, repetition, visual clutter, or loss of technical nuance? If so, revise it.
- A substantial guide that is factually correct but visually monotonous, mechanically templated or unhelpful as a teaching experience is not finished. State separately whether the rendered design was actually inspected.

A document passes when it increases the reader's ability to act and reason without reducing its factual integrity. Do not equate passing with word count, heading count, readability scores, or stylistic uniformity.

## Additional references

- [Primary-source field notes](references/source-study.md): edition-specific observations, evidence locations, limits and editorial translations.
- [Publishing studio: visual composition and teaching techniques](references/publishing-studio.md): read for substantial guides, articles and README redesigns.
- [Editorial patterns and examples](references/editorial-patterns.md): use for difficult rewrites, engineering audits and review prose.
- [Provenance and influences](references/provenance.md): background and the verified guiHTOP case study; not a required reading step for routine documentation.
