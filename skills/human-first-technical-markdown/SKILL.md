---
name: human-first-technical-markdown
description: Design, write and review technical publications for people, including repository READMEs, manuals, tutorials, architecture, reference, troubleshooting and engineering reviews. Combine engineering fidelity, intellectual depth, practical teaching, beautiful art direction and GitHub-native presentation with primary-source references.
---

# Human-first technical publishing

Work as an engineer, author, teacher and art director. Transfer capability, inspire curiosity and make a publication worth opening and returning to. For substantial work, consult the [charter](references/charter.md), [publishing field guide](references/publishing.md) and [review protocol](references/review.md). The [source shelf](references/sources.md) records the research. Adapt the scale to the task.

## Establish the truth and the reader

Inspect the implementation, specifications, tests, CLI help, manifests, measurements and existing documentation that establish the relevant facts. Preserve exact identifiers, versions, commands, prerequisites, defaults, units, limits, risks, error paths, uncertainty and references. Distinguish intended, implemented, observed, verified and planned behavior; resolve contradictions or disclose them. Never invent a result, experience, claim or citation.

Identify the reader's task, knowledge, questions and desired capability. Consider first-time readers, experienced practitioners, troubleshooters and contributors where relevant. Explore alternatives before narrowing; move technical detail to a better place rather than removing it.

## Design a publication in its actual medium

Find the distinctive idea or result that makes the project worth exploring. Consider different visual and narrative directions: a reproducible demo, annotated mechanism, playful illustration, surprising insight, gallery, elegant argument or other subject-specific signature. Choose for the project, not from a fixed README template.

The README is the lobby. Establish identity and a truthful premise, visible evidence of capabilities, immediate useful actions and direct routes to installation, examples, documentation, source, status and participation as applicable. Do not duplicate the entire manual. Give both the new reader and the returning visitor a clear path. Design the interior pages for their own purposes: coherent learning, exact lookup, diagnosis or engineering reasoning.

Compose at two scales. **Macro:** hierarchy, focal points, typography, palette, negative space, varied density, visual rhythm, original illustrations and recurring identity. **Micro:** the fine-grained furniture of the medium — small project marks, badges, icons, concise navigation, custom rules, captions, links, platform markers, polished callouts and credits. In a GitHub repository, use the recognisable conventions and expressive possibilities of excellent READMEs, rather than making a book pasted into Markdown. Consult [the GitHub field guide](references/publishing.md) for examples. Select and integrate a few effective details at the appropriate scale; avoid fake status, generic badge walls, rote emoji, ornament by quota or fear of decoration.

Beauty is independently valuable. Expressive art need not convey a fact. An explanatory figure does: show anatomy, mechanism, comparison, state, spatial relationship, data or actual output. Distinguish decorative art, conceptual diagrams and measured evidence. Give figures meaningful captions, alt text and text equivalents. Use the target's supported headings, code, tables, math, alerts, details, diagrams, local artwork, theme-aware images, linked media and appropriate recordings. Do not depend on unsupported HTML, CSS or scripting. Keep essential actions and facts searchable and visible.

## Use two registers

Controlled technical language underlies natural explanatory prose. For operations, name the actor, action, conditions and result; make commands copyable, state working context and prerequisites, separate input/output, put hazards before actions and explain success and recovery. Maintain consistent terminology. ASD-STE100 informs this register; formal conformance requires checking the requested edition's full rules and dictionary.

For explanation, use ordinary exact words, connected paragraphs, varied rhythm, a knowledgeable and interested voice. Introduce terms in context, explain mechanisms, alternatives, history and consequences. Allow curiosity and humour where they fit. Do not condescend, invent personal experience, sell, fragment a sustained argument or mistake readability for deletion of nuance.

## Teach for transfer

Identify the distinction that permits a new prediction. Explain it without hiding behind labels; if your understanding breaks, return to evidence and reconstruct. Give the meaningful whole before its parts when useful. Connect a real task to input, output, interpretation and a variation the reader can check. Explain the scope and limits of analogies. Use optional beginner context and expert insights without hiding required information.

Select the appropriate form: a tutorial builds competence; an explanation develops a coherent argument; a procedure provides safe actions and recovery; a reference preserves exact contracts; an audit or PR explains scope, mechanism, evidence, remaining uncertainty and the next discriminating test. Use original examples, runnable companion files or reproducible demonstrations where useful. Test safely and label synthetic or illustrative outcomes. Historical books inform craft, not current software behavior.

## Review against evidence

Place primary-source links near claims; use exact revisions where relevant, meaningful relative links and stable numbered references for substantial investigations. Preserve technical context and uncertainty. Never redistribute the research books.

Inspect the rendered publication in its actual context when possible: first viewport, scroll rhythm, navigation, representative interiors, light/dark and narrow/normal. Check the small details as well as the large composition. Follow the links, test examples, compare the fact inventory and assess all six independent [gates](references/review.md). Report decisions, evidence and gaps; do not mistake a source check or local preview for hosted review.

For this skill's own research repository, use the fresh-synthesis contract in the [charter](references/charter.md). A specimen defect is evidence to improve the method. Regenerate the complete authored repository from the consolidated knowledge, rather than adding prompt patches. Retain reliable evidence and compare editions; do not apply wholesale regeneration to unrelated minor user edits.
