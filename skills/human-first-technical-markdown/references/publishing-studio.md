# The publishing studio

*Composition, illustration, prose and teaching are the same design problem.*

Read [the charter](charter.md) for the normative requirements and [the source shelf](corpus-study.md) for evidence. Use this studio to make decisions, not to impose a visual template.

## Select an editorial character

| Publication mood | Useful source mechanism | Digital treatment |
| --- | --- | --- |
| A practical expedition | Sams progression and Dummies approachability | Distinct section openings, short achievable goals, examples, task routes and occasional illustrated asides. |
| An elegant explanation | Oxford's argument and Feynman-style reconstruction | A compelling question, continuous prose, a precise conceptual distinction, a carefully selected figure and further reading. |
| A visual atlas | DK's topic spread and contextual diagrams | Original thematic illustration, high contrast title, clear conceptual maps, meaningful colour and cross-links. |
| A serious engineering desk reference | O'Reilly's examples and exact reference | Precise tables, listings, input/output, labelled diagrams, reference anchors and citations. |
| An experienced user's companion | Missing Manual's expertise-specific panels | Practical discoveries, traps, alternate workflows, actual interface evidence and optional background. |

Most substantial publications combine several modes. Select the blend from the subject and audience; do not copy a publisher's colours, logo or branded layouts.

## Art direction in a constrained medium

Start with a thumbnail sketch of the opening, a typical interior section and a reference section. Think in terms of visual mass, alignment, density, scale, empty space and sequence. Decide what the eye encounters first and where it rests. Let a dominant visual moment breathe. Keep the text readable beside it.

Make an original, reusable visual vocabulary. Select a limited palette with enough contrast in the target theme, a recurring shape or motif appropriate to the subject, a consistent illustration line weight and label system, a coherent caption convention and a hierarchy of headings. Allow intentional variation: a striking part opening and restrained reference pages are not contradictory. An ornamental mark can establish personality even when it teaches nothing; don't make it masquerade as a technical figure. Avoid arbitrary repetition of the same composition on every page.

On GitHub, typography and layout are host-controlled. Design with the rendered hierarchy, native paragraphs, code fences, alert semantics, images, relative links and details. Create original SVG artwork where exact geometry or a distinctive visual system helps; use PNG for real screenshots. A self-contained coloured figure can work on light and dark surfaces. A purely visual panel must not contain the only copy of critical instructions or source evidence. Decorative artwork has empty alt text where appropriate; explanatory artwork has meaningful alt text and text equivalents.

Use whitespace and typographic contrast without gimmicks. Check the first viewport, scroll sequence, and image/paragraph relationship. Test native light and dark themes and narrow widths when possible. If only a local preview is available, label it as such.

## The lobby as a distinct publication surface

The README is the public entrance to the whole project, not a compressed copy of its manual. Design it for arrival, recognition, trust, a first useful action, and onward discovery. Inspect the opening together with GitHub's surrounding repository interface; consider visitors entering via a search result or a deep link as well as returning contributors. Keep the project's substantive documentation connected, but let interior chapters and references develop their own forms. The [lobby and GitHub field guide](readme-lobby.md) records observed repository mechanisms, native capabilities, and a practical design/review process.

## Eight practical devices

| Device | Use it when | Avoid |
| --- | --- | --- |
| Editorial opener | A substantial page needs identity or an inviting entry | Giant unrelated cover or repeated marketing slogans |
| Annotated anatomy | Parts and their relationships matter | Dense unlabelled screenshot or fictional interface evidence |
| Controlled comparison | One change reveals a mechanism | Comparing unrelated states without explaining confounders |
| In-context panel | Background or a neighbouring concept helps | Dumping prerequisites into optional content |
| Workshop | The reader can change a condition and check the result | Unnecessary quizzes in lookup material |
| Expert aside | A subtle exception, shortcut or deeper mechanism deserves its own route | Hiding essential constraints |
| Term review / exact contract | Precision and later lookup matter | Redefining already familiar vocabulary just to fill a template |
| Source trail | A claim or method needs verification or deeper study | Generic homepage link or invented citation |

## Prose and references

Build a paragraph around a single connected idea. Teach the important mechanism before piling on incidental facts. Alternate connected explanation with visual or operational material where the content calls for it. Vary paragraph and sentence lengths naturally. Prefer a sustained argument when the subject requires it. For a procedure, use exact action sentences and visible outcomes; do not bury a hazardous condition in a joke.

When using analogy, identify the correspondence and limits. When making an empirical or technical assertion, cite primary evidence near the assertion, link to actual files and tests, and label what is illustrative. In substantial reports use a consistent clickable references scheme. Do not turn a bibliography into a substitute for supporting a specific claim.

## Work examples at the right scale

- **Short PR:** change summary, mechanism, evidence, limitation and relevant links; use a table or one figure only if warranted. Strong explanatory prose is the aesthetic at this scale.
- **Repository README:** a composed introduction and immediate useful action, navigational routes and a recognisable project identity. Use art if it adds beauty or insight; keep actual instructions textual.
- **Technical chapter:** establish a real question, develop the mechanism, show a worked comparison, provide exact reference and an optional experiment. Use a deliberate visual composition.
- **Multi-chapter collection:** choose recurring part/chapter identifiers, figure styles, motifs and an overview plus a detailed navigation system. Individual chapters may take very different forms.

See the distribution repository's original specimen, **The drawing and the window**, for one possible interpretation. The older counter exercise is a separate, simpler example. Neither is a mandatory template. Review the work using [the independent gates](acceptance.md).
