# The publishing studio

A good computer book has several layers. Its narrative builds a mental model; its figures make mechanisms visible; its listings let the reader reproduce results; its sidebars offer shortcuts and warnings; its index and headings make the same material useful a second time. Modern Markdown can reproduce much of that functionality without trying to look like a scanned book.

## Read the source material, not just the brand names

The [primary-source field notes](source-study.md) supersede the earlier sample-level research summary below where more precise evidence is now available. In particular, the follow-up includes Apple's developer reference tradition, Peachpit's visual task units and actual Pogue chapter excerpts. Use the access labels and page locations in the field notes rather than assuming a complete book was inspected.

The table below records specific techniques observed in accessible source samples and identifies what to carry into Markdown. These are editorial influences, not a requirement to copy their look or text.

| Source | Observed technique | Translation |
| --- | --- | --- |
| Aitken and Jones, *Teach Yourself C in 21 Days*, 4th ed. [1] | Distinct program, output and analysis treatments; syntax examples; do/don't panels; workshops; debugging exercises | A complete worked example, exact code, result and explanation; optional challenge; contrasting choices |
| Taylor and Armstrong, *Sams Teach Yourself UNIX in 24 Hours*, 2nd ed. (1998) [2] | Short instructional units with objectives and workshops | Reachable milestones, a concrete first result, cumulative understanding |
| Wiley's history of *For Dummies* [3] | Recurring illustrated cues for tips, reminders, danger and technical asides; distinct typographic hierarchy | Native alerts, optional deeper explanation, deliberate headings, consistent visual language |
| Schwartz and Christiansen, *Learning Perl*, 2nd ed. (1997) [4] | Carefully paced lessons, short code examples and exercises; deeper reference distinguished from introductory study | Teach a small concept in context, then provide a route to detailed reference |
| Pogue, *Mac OS 9: The Missing Manual* (2000) [5] | Addresses missing practical documentation; publisher account and contemporary review describe useful explanation of memory and other everyday tasks | Explain the hidden operational detail and connect it to a real problem. This source was reviewed via publisher and contemporary descriptions, not a full scan |
| Freeman et al., *Head First Design Patterns* (2004) [6] | Concrete scenario develops into a design problem, alternative approaches, implementation and testing; illustrations support the explanation | A meaningful example that evolves; show why the first solution fails; visualise the mechanism |
| Atwood, Task Manager article (2005) [7] | Opens with a familiar predecessor; proceeds through actual interface screenshots, overlooked controls, metric meanings and practical judgement | An illustrated walk through a system from familiar to surprising, with evidence and useful personal observation |

Sams and Dummies are especially important: their visual signals are not decoration. They tell the reader what kind of information they are looking at before the reader processes it. That distinction was underdeveloped in the initial skill.

## A grammar for the reading surface

| Reader needs to… | Prefer… |
| --- | --- |
| Recognise a system or screen | A real screenshot with restrained labels and a caption |
| Understand components, boundaries or flow | A small, accurate diagram with a reading direction and meaningful labels |
| Compare related alternatives | A compact table or paired illustrations; explain the decision |
| Learn a command or API | Goal, runnable input, result, interpretation; optional extension |
| Avoid a mistake | A specific warning immediately before the risky action |
| Remember a useful invariant | An emphasized note or short labelled inset |
| Find an overlooked capability | A short tip embedded at the moment it becomes relevant |
| Explore without derailing a tutorial | A technical aside or genuinely optional collapsed section |
| Recognize recurring ideas across chapters | Consistent headings, figure treatment, navigation and terminology |

These are choices, not quotas. A compact reference entry may need only a table. A GUI guide normally needs the actual interface. A dense architectural chapter may require several small, carefully scoped figures rather than one enormous flowchart. Preserve technical substance and do not turn all prose into list items.

## From a listing to a lesson

Suppose a Git tutorial needs to explain why a file disappears from ordinary diff output after staging. Give a mental model before asking the reader to remember two commands. A diagram of the committed, staged and working copies of a tracked file, followed by read-only comparisons with `git diff` and `git diff --cached`, makes this relationship concrete. The point is to connect an observation to the mechanism, then allow the reader to test it in their own project.

For larger guides, design an opening spread: orientation, a meaningful visual or first result, and a small map of the paths through the material. A figure can serve as an anchor that the reader recognizes when scrolling. Use a consistent, subject-appropriate palette for local graphics, not a fixed brand theme for all projects. Never make invented images look like actual results.

## Editorial proof

Assess a substantial draft in four independent dimensions: technical fidelity, teaching, retrieval and visual composition. Do not let high marks in one conceal failure in another. Examine the rendered page in the target renderer when available. Check the first viewport, a typical middle section, and the return visit. Ask whether a reader can recognize what a figure means, find a command, understand why it works, and remember the central idea. If no render or human trial is available, distinguish a source inspection from actual visual or comprehension validation.

For GitHub-specific design, consult the supported Markdown syntax [8], expandable sections [9], and theme-aware images [10]. Do not depend on arbitrary CSS or hide essential instructions.

## References

1. Peter Aitken and Bradley L. Jones, *Teach Yourself C in 21 Days*, 4th ed., introduction and Day 7: https://kldp.org/files/c%2Bin%2B21%2Bdays.pdf
2. Dave Taylor and James C. Armstrong Jr., *Sams Teach Yourself UNIX in 24 Hours*, 2nd ed., 1998: https://www.oreilly.com/library/view/sams-teach-yourself/0672314800/
3. Wiley, *Dummies through the Ages*, chapter 1, especially printed pp. 8–9: https://catalogimages.wiley.com/images/db/pdf/9781118027332.excerpt.pdf
4. Randal L. Schwartz and Tom Christiansen, *Learning Perl*, 2nd ed., 1997: https://www.oreilly.com/library/view/learning-perl-second/1565922840/
5. O'Reilly, *Mac OS 9: The Missing Manual*, publisher announcement, 2000: https://www.oreilly.com/pub/pr/742 ; contemporary TidBITS review: https://tidbits.com/2000/08/28/bookbits-mac-os-9-the-missing-manual/
6. Eric Freeman, Elisabeth Robson, Bert Bates and Kathy Sierra, *Head First Design Patterns*, 2004, chapter 1 preview: https://www.oreilly.com/library/view/head-first-design/0596007124/ch01.html
7. Jeff Atwood, “Everything you always wanted to know about Task Manager but were afraid to ask,” 21 September 2005: https://blog.codinghorror.com/everything-you-always-wanted-to-know-about-task-manager-but-were-afraid-to-ask/
8. GitHub, “Basic writing and formatting syntax”: https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax
9. GitHub, “Organizing information with collapsed sections”: https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/organizing-information-with-collapsed-sections
10. GitHub Blog, “How to make your images in Markdown on GitHub adjust for dark mode and light mode”: https://github.blog/developer-skills/github/how-to-make-your-images-in-markdown-on-github-adjust-for-dark-mode-and-light-mode/
