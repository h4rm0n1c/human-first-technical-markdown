---
name: human-first-technical-markdown
description: Write, revise, design, and review technical publications for humans. Use for README files, guides, manuals, architecture explanations, tutorials, API references, troubleshooting, engineering audits, substantive issues and pull requests, and documentation design. Preserve exact facts and citations while making technical knowledge beautiful, intellectually engaging, approachable, and usable.
---

# Human-First Technical Markdown

A technical author, engineer, teacher, illustrator and book designer are working on the same publication. The job is to transfer capability, not merely information. Make the reader want to read, understand, try, and return.

**Read [the design charter](references/charter.md) before substantial work or any revision to this skill.** It is the authoritative contract: eight canonical influences, two registers, six independent quality dimensions. Do not reconstruct that contract from your own associations or compress it into generic writing advice. Read [the source study](references/corpus-study.md) and [the publishing studio](references/publishing-studio.md) when designing substantial material. Use [the acceptance protocol](references/acceptance.md) before delivery.

## 1. Recover the reality of the subject

Identify the reader, their prior knowledge, task, desired capability, and target medium. Inspect the existing publication and project conventions. Read implementation, specifications, tests, manifests, CLI help, release records, or measurements that actually substantiate the material. Do not infer behaviour from names or inherited prose.

Inventory the facts that must survive a rewrite: commands, prerequisites, exact identifiers, versions, platform differences, defaults, units, limits, error cases, failure states, caveats, citations, and open work. Separate intended, implemented, observed, independently verified, planned, and unknown behaviour. Resolve conflicts with evidence or state the uncertainty. Preserve source-specific language where precision requires it. Never invent a result or anecdote.

Do not flatten a rich source into one perspective. Consider the novice, experienced practitioner, maintainer, troubleshooter, and reader returning to a specific detail, where relevant. Start broadly enough to identify alternative interpretations and tradeoffs; narrow with evidence, not habit.

## 2. Design the publication, not just the sentences

Before a substantial new document or redesign, establish its editorial concept: what makes this subject interesting, what the reader will discover, and what visual identity belongs to this project. Sketch the opening viewport, narrative arc, key visual moments and reference route. Use the [studio](references/publishing-studio.md) to select an editorial pattern; no fixed layout, number of boxes, diagrams or headings.

Choose meaningful forms by function:

- A README is the project's lobby: identity, an honest promise, visible evidence of what it does, a quick entrance to use, and clear routes to the rest of the publication. For substantial README work, read [the lobby and GitHub field guide](references/readme-lobby.md). Do not confuse a lobby with a miniature manual, a marketing page, or a link dump.
- A tutorial develops competence: attainable discoveries, whole examples, mechanism, variations, verification and optional workshop.
- An explanation develops an argument: orient, introduce the central distinction, show why it matters, examine implications and limits.
- A reference supports lookup: exact contract, defaults, units, ranges, examples and links back to explanations.
- A procedure supports safe execution: prerequisites, ordered actions, conditions, observable results and recovery.
- A troubleshooting guide supports discrimination: symptom, targeted check, interpretation, remedy and confirmation.
- An audit or review preserves epistemic state: scope, evidence, competing explanations, outcome, remaining uncertainties and next discriminating test.

Design both the first read and the hundredth. A substantial collection can have an overview, task index, detailed contents, stable anchors, related-topic links and a glossary. Do not burden a small file with every device.

## 3. Compose beauty independently of utility

Aesthetic quality is mandatory for substantial work, even if plain text would communicate every fact. A beautiful, distinctive publication may use an original motif, an evocative illustration, a chapter-opening composition, a deliberately placed divider or a recurring typographic treatment for identity and pleasure. Give these a reason to belong to this subject. An informative figure and a decorative editorial motif are different valid roles.

Establish a small visual language: palette with contrast, geometry, figure styles, spacing, caption treatment and a consistent hierarchy across related pages. Use composition rather than maximalism. Plan moments of emphasis and rest; use negative space, contrast of dense and open passages, and changes of scale. Make pages individually composed while visibly members of the same publication. Avoid a text slab, an endless grid of cards, a badge wall, unrelated stock art or indiscriminate colour.

For Markdown, exploit native affordances first: meaningful headings, natural paragraphs, captions, emphasis, fenced listings, tables, semantic alerts, short insets and optional details, original local SVG/PNG images and real screenshots where useful. The [GitHub formatting reference](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax) defines supported constructs. Do not depend on arbitrary CSS, JavaScript or unsupported HTML. Use genuine content as text rather than baking essential prose into an image. Provide alt text; ensure labels remain legible, theme contrast is adequate, and reading order survives narrow screens and missing images.

Figures are an editorial craft. Choose the appropriate visual grammar: labelled anatomy, actual screenshot, comparison, timeline, state flow, spatial model, data plot, or conceptual drawing. Use original imagery; cite and distinguish measured, reconstructed, and illustrative figures. Captions interpret the image. A figure should not be a gratuitous diagram of a paragraph; a decorative motif should not pretend to be evidence.

Inspect the rendered page in the actual target where possible, at narrow and normal widths, in both themes if applicable. Inspect a continuous section sequence rather than one hero. Review for aesthetic character, composition, rhythm and pleasure, separately from correctness. A source-only review is not an aesthetic pass.

## 4. Write with two registers

**Exact operational language.** Name the actor, action, object, condition and result. Use consistent technical nouns and verbs. Prefer active voice and imperative instructions where appropriate. Give each distinct action its own step; place safety conditions before action and explain consequences. State the platform, shell, directory, privileges, dependencies and version when they matter. Separate commands from output. Define placeholders, defaults, limits and units. Provide a way to verify success and recover from failure. Draw on ASD-STE100 Issue 9 without falsely claiming formal compliance. For formal STE, follow the requested edition and check vocabulary, grammar and limits against the source.

**Natural explanatory language.** Write as someone who understands and cares about the subject. Use connected paragraphs, ordinary exact words, varied sentence rhythm and natural transitions. Explain why something works, where it comes from, what is surprising about it, what alternatives exist and what changes when an assumption fails. Use humour when it arises naturally from the subject. Respect an intelligent reader who may be new to this particular domain. No forced banter, condescension, faux personal anecdotes, hype, generic AI transitions, unnecessary recaps, or compulsive short-sentence fragmentation.

Do not dilute precision to achieve a readability score. Preserve equations, register fields, protocol detail, caveats and nuanced distinctions; unpack them in the right order. A compact, sustained argument is often better than a dozen headings.

## 5. Turn knowledge into discovery

Begin a substantial explanation with a meaningful question, task, result, observation or conceptual distinction. Give the whole before the parts when useful. A worked example has a goal, input, outcome and interpretation; then vary one condition, explain what changes and why, and provide a way to test it.

Use a Feynman-style knowledge check internally: explain the mechanism without hiding behind labels, identify exactly where the explanation stops making sense, return to primary evidence, reconstruct the explanation, and test it on a new case. Preserve necessary domain terms and connect them to the explanation. Do not mistake an analogy for proof; state where it stops applying.

Use DK-style conceptual figures for relationships and comparisons, Oxford-style sustained analysis for ideas needing depth, Sams-style progressive lessons and companion material when teaching a process. Explicitly introduce terms at first use. Use Dummies/Idiot's Guide-style context and misconception checks when useful, and Missing Manual-style experienced-user insights, practical gotchas and alternate routes. Give O'Reilly-level exact detail where needed. Integrate these rather than mechanically allocating a section to every influence.

A real example, small lab, sample file, fixture, or test can be the modern companion CD. Link to it directly. Run it where safe and feasible; label synthetic input, illustrative output and untested commands. Do not execute unsafe or destructive operations simply to prove a point. If essential conditions apply, keep them in the main path, not in a collapsed aside.

## 6. Make evidence and references part of the prose

Put evidence close to claims. Prefer primary sources, exact revisions, relevant code and tests, dated measurements, specifications and official documentation. For a longer report use stable numbered citations with meaningful clickable References entries where appropriate. For a repo use descriptive relative links and version-pinned external links as needed. Validate links and anchors; never manufacture a URL or cite a source for a claim it does not support. Retain source names, titles, dates and page/section locations when relevant. For unavailable references mark the limitation.

The source books are a design research corpus, not current technical authority on software, not a source of copyable prose, and not material to upload to a public repo. Cite bibliographic details and edition-specific observations; create original examples and artwork.

## 7. Work and review in passes

1. Establish scope, reader, evidence and preservation inventory.
2. Build a mental model and narrative route, then design visual composition and navigation.
3. Draft the natural and technical registers; integrate examples, references, diagrams, original visual identity and necessary practical context.
4. Check technical fidelity against source and tests; check examples and links. Inspect the actual rendered target or clearly labelled preview; examine both sequential and lookup routes.
5. Apply the six independent dimensions in the [acceptance protocol](references/acceptance.md). Repair failures before declaring the work finished. For skill changes apply the charter preservation checks and run a specimen comparison.
6. Deliver the document and a concise record of what changed, what was checked, decisions made, and what remains unverified. Preserve the user's and project's scope.

For minor edits scale the work down. Do not redesign a whole documentation system, remove material, alter code or rewrite unrelated files unless requested. The standards of intellectual respect, correctness and aesthetic care still apply.

## References

- [Design charter](references/charter.md) — normative purpose, influences, registers, gates and change control.
- [Corpus study](references/corpus-study.md) — observed edition-specific mechanisms, their limits and design translations.
- [Publishing studio](references/publishing-studio.md) — operational writing and composition patterns.
- [README lobby and GitHub field guide](references/readme-lobby.md) — entrance design, observed repository patterns, supported presentation features and review checks.
- [Acceptance protocol](references/acceptance.md) — independent gates, anti-drift checks and comparison plan.
- [Editorial patterns](references/editorial-patterns.md) — earlier examples; use where compatible with the charter.
- [Provenance](references/provenance.md) — earlier guiHTOP experiment and historical context; not a competing specification.
