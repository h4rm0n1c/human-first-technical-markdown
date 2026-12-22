<p align="center"><sub>REVIEW DESK &nbsp; / &nbsp; SIX INDEPENDENT GATES</sub></p>

<h1 align="center">Review the publication</h1>

<p align="center"><a href="#quality-gates">Quality gates</a> · <a href="#visual-proof">Visual proof</a> · <a href="#research-iterations">Research</a></p>

Evaluate independent gates as pass, fail, not applicable with reason, or unverified. Do not average them into a score that hides a failure.

## Quality gates

| Gate | Evidence to inspect |
| --- | --- |
| Technical fidelity | Source inventory, exact conditions, version scope, commands, examples, risks, uncertainty and references. Execute safe tests where possible. |
| Intellectual quality | Mechanism, consequences, exceptions and predictions in a novel case. No empty labels or misleading analogies. |
| Pedagogical quality | Prerequisites, first useful action, observable outcome, recovery and transfer. |
| Aesthetic quality | Rendered opening, interior sequence, reference and asset family. Beauty, character, composition, typography, colour, rhythm, optical finish, actual-size legibility and theme/width behavior. Human judgement remains essential. |
| Editorial character | Connected, knowledgeable, interested prose; appropriate humour and curiosity without hype or invented experience. |
| Navigability | First-use and later lookup routes, meaningful links, anchors, actual destinations and contribution entry points. |

For a documentation set, first check its reach: which of the [eight questions](../SKILL.md#3-give-the-whole-publication-all-eight) does it answer about its own subject, and where? A technique shown off on one page and missing from the rest is a failure of application.

For editorial character and pedagogy, name the [moves](influences.md) the page set out to make and quote the passage that makes each one. A heading that announces a move does not count.

### A review that changes the page

Which intervals were idle? Read the draft first, then compare it with the correction.

<p align="center">
  <img src="../assets/draft.svg" width="344" alt="Draft shows zero at B and D.">
  <img src="../assets/corrected.svg" width="344" alt="Only B is zero. D is unknown, with a gap on both sides.">
</p>

| Synthetic interval | A | B | C | D | E |
| --- | ---: | ---: | ---: | ---: | ---: |
| Byte count after each second, starting at 1,000 | 1,300 | 1,300 | 1,450 | 100 | 400 |
| Average B/s | 300 | 0 | 150 | unknown | 300 |

**B** is the only measured zero. At **D** the counter fell. Connecting C directly to E would also tell a story we cannot support. Leave E as an isolated observation.

<details>
<summary>Reproduce the five values with Python 3</summary>

```python
counts = [1000, 1300, 1300, 1450, 100, 400]
for before, after in zip(counts, counts[1:]):
    print(after - before if after >= before else "unknown")
```

Each interval lasts one second. The numeric difference therefore gives the rate in bytes per second.

</details>

| Gate | Finding from this example |
| --- | --- |
| Technical fidelity | **Fail.** The graph assigns a value the program withheld. |
| Intellectual quality | **Fail** if the lesson gives no way to distinguish an invalid interval from an idle one. |
| Pedagogical quality | **Unverified.** Ask the reader to predict both cases before running them. |
| Aesthetic quality | **Unverified.** Inspect the rendered figure and legend at reading size. |
| Editorial character | **Unverified.** Read the surrounding explanation in sequence. |
| Navigability | **Unverified.** Follow the route from the figure to the input cases. |

Mark the missing observation explicitly and leave a gap in the line. Run one equal pair and one decreasing pair over the same positive interval. Check that only the equal pair appears at zero. Keep the other findings open until you have the corresponding evidence.

## Visual proof

Enter through a deep link. Compare the chapter with its cover, follow a local example and use the closing links. Repeat at a narrow width. Record where the visual identity or the reading route breaks down.

For a substantial new visual system inspect the first render and the refined render; record defects and remedies. Check native display sizes rather than only magnified artwork. Include related assets in a common proof and test theme contrast, fallback, alignment and clipping. Distinguish visual proof, factual figure validation and actual hosted-page review. A local SVG proof does not prove GitHub HTML layout or user preference. Review the lobby's large composition and its native small details together, including whether the repository's About description, topics and any website accurately express the project in search results and the sidebar.

## Research iterations

Record the user's observed defect and the underlying hypothesis: missing guidance, poor application, conflicting requirements, incomplete evidence or renderer limits. Repair the passage in a new branch. If the structure is at fault and you rewrite the tree, compare it with the old one influence by influence; preserve factual research and intentional successful design. Record manual corrections transparently.

To compare skills, freeze the input, agent/model/settings and evidence. Test a substantial README, conceptual lesson, engineering review and exact reference/procedure with both versions. Preserve outputs, blind labels when possible, compare factual inventories, run safe tests, render publications and gather human judgement independently for all six gates. Do not claim performance improvement merely from shorter prompts or better self-authored examples.

Edition 08 includes local actual-size graphic proofs, not independent agent or human trials. Hosted light/dark/narrow review remains open. Consult [art direction](https://github.com/h4rm0n1c/human-first-technical-markdown/blob/main/docs/art-direction.md) in the distribution repository for this specimen's local proofing notes; the portable skill does not require that file for normal use.

---

<p align="center"><a href="publishing.md">← Field guide</a> · <a href="../SKILL.md">Skill</a> · <a href="sources.md">Source shelf →</a></p>
