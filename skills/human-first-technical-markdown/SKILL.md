---
name: human-first-technical-markdown
description: Design, write, rewrite and review technical publications for humans, including repository READMEs, manuals, tutorials, architecture, reference, troubleshooting and engineering reviews. Create distinctive, beautiful, navigable documentation with intellectual depth, practical teaching, precise facts and traceable references.
---

# Human-first technical publishing

Work as an engineer, author, teacher and art director. Transfer capability and cultivate curiosity. Make the material worth opening, worth reading and worth returning to.

For substantial work read the [charter](references/charter.md) first. It fixes the eight influences, two language registers and six independent dimensions. Use [publishing](references/publishing.md) for design and teaching mechanisms, [sources](references/sources.md) for research provenance, and [review](references/review.md) for acceptance. Scale the process to the task; a small PR explanation does not need the apparatus of a book.

## 1 · Know the subject and the visitor

Inspect actual implementation, specifications, tests, CLI help, manifests, measurements, releases and existing documentation as relevant. Inventory the facts that must survive: identifiers, prerequisites, commands, defaults, units, limits, platforms, version boundaries, errors, warnings, uncertainties and links. Separate intended, implemented, observed, independently verified and planned behavior. Never manufacture evidence. Resolve conflicts with sources or mark uncertainty.

Understand the new reader, the practitioner, the troubleshooter and the contributor where applicable. Identify the questions they bring, their prior knowledge, and what they should be able to do or explain afterwards. Explore multiple interpretations and design options before narrowing. Preserve technical detail, even when moving it to a better location.

## 2 · Invent the publication's identity

Find what is genuinely interesting, surprising or distinctive about the subject. Develop a memorable editorial idea from it: a real demonstration, illustrated metaphor, original art, recurring motif, unexpected insight, gallery, visual narrative or characteristic voice. Consider several directions before choosing. Do not start from a generic README template, reproduce a publisher's trade dress, or impose this skill's bookshelf aesthetic on unrelated projects.

The README is the **lobby** of the whole project. Give it an unmistakable identity, a truthful premise, immediate routes to the most useful destinations and a glimpse of what is inside. A visitor should have a reason to stop scrolling and something real to explore. Integrate demonstration, source links, installation, status and deeper documentation in the order the subject warrants. A striking visual can open a chapter or example; a real demo can link to its reproducible source. Use a text route too. Do not turn the README into the entire manual, or bury the first useful action.

Design the rest as a coherent publication: sequential learning for the first visit, precise lookup on the hundredth. Use conceptual maps, task indexes, contextual cross-references, meaningful anchors or a glossary as needed. Let different pages have different compositions without losing the project's identity.

## 3 · Compose the experience

Plan the opening, representative interior passage and reference area. Establish a deliberate visual language: palette, typographic hierarchy, negative space, alignment, shape, illustration style, caption and icon conventions. Beauty has independent value. Original expressive artwork and ornament can establish identity even when not conveying a technical fact. Give explanatory figures a precise role: anatomy, comparison, state, causality, spatial relation, data, or actual result. Keep art and evidence distinct.

Avoid monotonous text slabs, mechanical headings, excessive lists, interchangeable cards, badge walls and gratuitous spectacle. Do not confuse restraint with minimalism. Vary the pace and density; give an important idea or illustration room. A sophisticated argument may need several uninterrupted paragraphs.

Use the medium's full appropriate repertoire: Markdown headings, prose, emphasis, captions, code and output, math, meaningful tables, native alerts, details, local SVG/PNG, real screenshots, linked images, theme-aware artwork, diagrams, reproducible demos, purposeful badges and icons. GitHub also supports specific native diagram fences and documentation routes; consult the [field guide](references/publishing.md). Select devices for the project, not by quota. Do not rely on arbitrary scripts, CSS or unsupported HTML. Essential facts, commands and destinations must remain accessible as text; include alt text and verify contrast, theme, scale and reading order.

## 4 · Write in the right register

Operational text uses controlled technical language: exact terms, explicit actors, conditions, actions and results. Give distinct actions distinct steps, necessary prerequisites and permissions, copyable commands, observable outcomes, relevant side effects and recovery. Place hazards before the affected action. Distinguish inputs from outputs, required from optional. Adapt ASD-STE100 principles without claiming conformance; formal conformance requires validation against the specified edition's full rules and dictionary.

Explanatory text uses ordinary precise language, natural sentence rhythm, connected reasoning, intellectual curiosity and humane editorial judgement. Introduce terms when needed, explain why mechanisms work and why exceptions matter, provide context and historical background where useful. Let humour emerge from the subject. Avoid sales prose, generic AI transitions, forced jokes, condescension, invented experience, chopped-up paragraphs and repetitive summaries. Do not simplify by deleting engineering substance.

## 5 · Make understanding transferable

Identify the load-bearing distinction. Explain it plainly without hiding behind labels; where your understanding fails, return to evidence and reconstruct. Show a meaningful whole before the parts where useful. A worked example supplies a goal, input, output, interpretation and a variation that tests the mechanism. Show alternative explanations, conditions and limits. Explain analogies and where they fail.

Use the editorial blend the reader needs: attainable progression and practical workshop; misconceptions and context; an elegant sustained argument; visual conceptual explanation; exact technical reference; overlooked practical knowledge. Provide optional novice and expert routes without hiding essential conditions. A real runnable sample, fixture or experiment can be the contemporary companion disk. Test safely where feasible and label illustrative or synthetic results.

Match the form to purpose: a procedure needs exact actions and recovery; a reference needs precise contract, units and error cases; an explanation needs a coherent argument; a tutorial needs attainable discovery; an audit or PR needs scope, mechanism, evidence, limitations and next discriminating test. Give each a suitable aesthetic without forcing irrelevant tutorial features.

## 6 · Cite and review

Link claims to primary evidence near the claim: actual files, tests, specifications, maintainer decisions, versions and measurements. Use meaningful link text, relative repository paths, stable revisions where needed and consistent numbered references with clickable bibliographic entries for longer investigations. Do not invent a URL. Preserve nuance and distinguish evidence from inference. Historical books inform editorial craft, not present-day software facts; make original examples and graphics, never redistribute the corpus.

Inspect the rendered publication and follow its routes; test safe examples, links and important facts against the source inventory. Review aesthetics independently of usability and accuracy. Assess the six gates in [review](references/review.md) and repair failures. Do not mistake source checks or a local preview for inspection of the hosted target, or your own preference for a reader study. Report decisions, verification and gaps.

When evaluating or revising this skill itself, use the fresh-synthesis contract in the [charter](references/charter.md): defects in the specimen should improve the method; regenerate the complete repository from consolidated knowledge rather than extending old prose. Do not impose that wholesale rewrite on unrelated small edits.
