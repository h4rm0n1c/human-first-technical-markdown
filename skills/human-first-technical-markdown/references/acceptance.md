# Acceptance protocol

No aggregate score can hide a failed dimension. Review each dimension independently: pass, fail, not applicable (with reason), or unverified. Do not report a substantial publication as fully accepted if a required dimension is failed or unverified. Fix what can be fixed; identify what needs human judgement or another environment.

| Gate | Ask | Evidence to collect |
| --- | --- | --- |
| Technical fidelity | Can a reader execute safely, identify exact conditions, and distinguish known from unknown? Did all important original details survive? | Fact inventory/diff, actual source links, runnable example checks, correct output, platform/scope notes. |
| Intellectual quality | Can the reader explain the mechanism and predict a novel case without repeating labels? Are nuances and alternatives retained? | A mechanism explanation, counterexample or transfer question, primary sources; no unfounded analogies. |
| Pedagogical quality | Can the intended reader progress without guessing missing steps? | Task walkthrough, prerequisites, checked outcome, recovery; appropriate worked example and variation. |
| Aesthetic quality | Is the page genuinely appealing, recognisable, intentionally composed and pleasurable to browse, even apart from utility? | Rendered opening, representative interior sequence and reference section; light/dark, narrow/normal; contrast, scale, whitespace, typography, rhythm, original visual identity. Human judgement required for definitive approval. |
| Editorial character | Does this sound like a knowledgeable, interested person who respects the reader? | Read prose aloud; examine transitions, specificity, warmth, insight, absence of invented experience and mechanical AI filler. |
| Navigability | Can a new reader learn sequentially and an experienced reader retrieve a fact quickly? | Task and concept entry points, descriptive headings, anchors, references, precise lookup path. |

### Review at the appropriate scale

A small change may not require illustrations or a workshop. A full publication cannot excuse a monotonous text slab by pointing to its accurate contents. An ornamental image is not a substitute for composition. An elegant paragraph can be beautiful; aesthetic care does not mean visual clutter.

### README-specific inspection

Test the lobby as a first-time visitor, an adopter, a returning user, and a prospective contributor. Without scrolling unnecessarily, can each identify the project's purpose, distinguish its actual state from aspirations, and find the relevant next destination? Is evidence visible before marketing claims? Does the first useful action work? Is the opening visually memorable without displacing essential information? Follow the paths into the actual guide, example, reference or contribution instructions; check that each destination delivers what its link promises. Inspect representative interior pages for continuity of visual identity. See [the lobby field guide](readme-lobby.md). These checks specialise the existing six gates; they do not replace or average them.

### Regression protocol for edits to the skill

1. Compare the proposed change against [the charter](charter.md); retain the eight names, the six gates, two language registers, primary-evidence and reference requirements and the explicit independent value of beauty.
2. Read the skill as a fresh agent would. Check that authoritative instructions are inside the portable skill directory, that the charter is mandatory for substantial tasks and skill revisions, and that examples and older research do not silently override it.
3. Run the same frozen input against the previous and proposed skill with identical agent, model, settings and evidence. Use at least a substantial README, a concept guide, a small engineering PR/audit and a reference or procedure. Preserve all outputs; blind the labels for qualitative comparison when feasible.
4. Compare against a fact-preservation inventory, execute safe examples, validate paths/links, inspect the renderer and evaluate each dimension. A single aesthetically successful README does not establish portability across tasks. Do not invent quantitative scores or claim an experiment not conducted.
5. Record limitations and independent reviewer feedback. If a gate regresses, repair before merging. Keep previous revisions accessible and request explicit approval before changing the core charter.

### Current revision status

The corpus extraction and authored specimens are a research baseline. Repository read-back, relative link checks and static SVG/geometry checks are mechanical checks, not reader or multi-agent trials. Record actual results separately. Actual GitHub light/dark and narrow-screen inspection, and independent aesthetic acceptance, must not be inferred from static checks.
