<p align="center"><sub>FIELD GUIDE &nbsp; / &nbsp; TECHNICAL PUBLISHING</sub></p>

<h1 align="center">The art of the repository</h1>

<p align="center">
  <a href="https://agentskills.io/"><img src="../assets/badge-format.svg" alt="Format · Agent Skills"></a>
  <a href="../SKILL.md"><img src="../assets/badge-runtime.svg" alt="Runtime · none"></a>
</p>

<p align="center"><a href="#a-publication-has-a-signature">Identity</a> · <a href="#the-github-medium">GitHub</a> · <a href="#the-repository-around-the-page">Repository</a> · <a href="#graphic-design-is-iterative">Graphics</a> · <a href="#teach-through-the-publication">Teaching</a></p>

**[Try the live examples](#the-github-medium)** · [Trace a decision](#a-decision-you-can-trace) · [Edit a caption](#at-the-editors-desk) · [Design charter](charter.md)

## A publication has a signature

Tidewatch is an imaginary command-line tool that prints tide times. Here is the opening its README would probably get:

> Tidewatch is a powerful, flexible and easy-to-use CLI for retrieving tidal information.

Swap "tidal" for "weather" and you have another project's README. Now start with what only Tidewatch can show:

> ```console
> $ tidewatch cottesloe
> High 16:05   0.9 m
> Low  22:40   0.3 m
> Rock pools uncover around 20:50.
> ```
>
> Tide tables tell you when the water turns. Tidewatch tells you when to put your shoes on.

The second opening has a *signature*. It shows one real thing the project does, in the project's own voice, and it could not be pasted into another repository. Look for yours in whatever made the subject interesting to you. A driver might open with a puzzling hardware trace, a drawing tool with a drawing, a library with the three lines that replaced thirty.

**Try it.** Cover your project's name and read the first two sentences of its README. Could a stranger still tell what it is?

A README is the lobby of the building. It answers what this is, why anyone would want it, how to start and where to go next, then lets people through. Keep the manual in other pages. Someone on their hundredth visit wants a direct route, so give frequent tasks their own headings and link to them.

The identity continues in small things: one palette, captions written in one style, a mark that recurs, a footer that says goodbye properly. Some of that is there because it is lovely, and that is reason enough.

### Beyond the cover

Open a workshop halfway down the page. Can you reach the example file from the instructions? Can you move from the worked result to the reference and back?

A chapter number above the title ties a lesson to its cover. A short row of links gives returning readers a shortcut to the experiment. At the foot of the page, name the next lesson so readers can decide whether to follow it. Save the full masthead for the entrance.

## The GitHub medium

### One figure, two themes

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../assets/night.svg">
    <img src="../assets/day.svg" width="344" alt="The byte counter rises from 1,000 to 1,600 in two seconds. What happened at one second?">
  </picture>
</p>

The two dots are observations. What reading would you put above the one-second tick?

<details>
<summary>Reveal two possible answers</summary>

<p align="center">
  <a href="#at-the-editors-desk"><img src="../assets/even.svg" width="344" alt="Even increments · edit the caption"></a>
  <a href="review.md#a-review-that-changes-the-page"><img src="../assets/burst.svg" width="344" alt="Early burst · review the plot"></a>
</p>

**[A · Edit the caption](#at-the-editors-desk)** · **[B · Review the plot](review.md#a-review-that-changes-the-page)**

Both counters rose by 600 bytes. Only A rose during the last second. The pictures double as links. Choose one to continue.

</details>

<details>
<summary>Compare the day and night artwork without switching themes</summary>

<p align="center">
  <img src="../assets/day.svg" width="344" alt="Day · ink on paper">
  <img src="../assets/night.svg" width="344" alt="Night · paper on ink">
</p>

The axes stay put. The paper and ink trade places. The teal line gets lighter on dark paper.

</details>

<details>
<summary>View the source for the theme switch and linked gallery</summary>

```html
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../assets/night.svg">
    <img src="../assets/day.svg" width="344" alt="The byte counter rises from 1,000 to 1,600 in two seconds. What happened at one second?">
  </picture>
</p>

<p align="center">
  <a href="#at-the-editors-desk"><img src="../assets/even.svg" width="344" alt="Even increments · edit the caption"></a>
  <a href="review.md#a-review-that-changes-the-page"><img src="../assets/burst.svg" width="344" alt="Early burst · review the plot"></a>
</p>
```

The browser picks the dark source when its colour preference matches. The ordinary image supplies the fallback. Keep the destination in text as well as on the picture.

</details>

### A decision you can trace

Follow the readings 1,600 → 100 over two seconds. Then try 1,600 → 1,600. Where do the paths separate?

```mermaid
flowchart TD
  A{"Elapsed time positive?"} -->|No| U["Unknown"]
  A -->|Yes| B{"Counter decreased?"}
  B -->|Yes| U
  B -->|No| C["Divide the increase by elapsed time"]
  C --> D["Average rate, including zero"]
```

<details>
<summary>View the Mermaid source</summary>

````markdown
```mermaid
flowchart TD
  A{"Elapsed time positive?"} -->|No| U["Unknown"]
  A -->|Yes| B{"Counter decreased?"}
  B -->|Yes| U
  B -->|No| C["Divide the increase by elapsed time"]
  C --> D["Average rate, including zero"]
```
````

</details>

The decrease takes the first pair to **unknown**. Equal readings take the second through the division and give **0 B/s**.

$$
\frac{1600 - 1600}{2\,\mathrm{s}} = 0\,\mathrm{B/s}
$$

> [!WARNING]
> A graph that draws both results at zero invents an idle interval. [Compare the two plots](review.md#a-review-that-changes-the-page).

<details>
<summary>View the maths and alert markup</summary>

````markdown
$$
\frac{1600 - 1600}{2\,\mathrm{s}} = 0\,\mathrm{B/s}
$$

> [!WARNING]
> A graph that draws both results at zero invents an idle interval. [Compare the two plots](review.md#a-review-that-changes-the-page).
````

</details>

### Inside the opening

Both badges are small local files, so they load with the page and make no outside request. Each states something true and links to the evidence. A badge that only repeats what GitHub already shows beside the README, such as the star count, can go.

<details>
<summary>View the source for the badges and navigation</summary>

```html
<p align="center">
  <a href="https://agentskills.io/"><img src="../assets/badge-format.svg" alt="Format · Agent Skills"></a>
  <a href="../SKILL.md"><img src="../assets/badge-runtime.svg" alt="Runtime · none"></a>
</p>

<p align="center"><a href="#a-publication-has-a-signature">Identity</a> · <a href="#the-github-medium">GitHub</a> · <a href="#the-repository-around-the-page">Repository</a> · <a href="#graphic-design-is-iterative">Graphics</a> · <a href="#teach-through-the-publication">Teaching</a></p>
```

</details>

### The repository around the page

A visitor may meet your project in a search result, a chat preview or an issue form long before reading the README. Each of those places has its own question to answer.

| Where they meet you | What they are asking | What to put there |
| --- | --- | --- |
| Search results and the sidebar | Is this the thing I need? | An About description that names the thing and what it is for, plus topics people search for |
| A link pasted into a chat | Is this worth a click? | A [social preview image](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview) that is legible when small |
| The README | What is it, and how do I start? | The premise, one real result, the shortest working path |
| The Outline menu, or a deep link | Where is my answer? | Headings in the reader's words. GitHub builds the outline from them |
| The licence | Am I allowed to use this? | A `LICENSE` file. [Without one, default copyright applies](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository) |
| New issue | What do you need from me? | An [issue form](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/syntax-for-issue-forms) that asks only what you will use |
| Releases | What changed, and does it affect me? | Notes that lead with what the reader must do |

Three habits prevent most broken pages:

- **Link relatively inside the repository.** `docs/setup.md` works on any branch, in a fork and in a clone. A full `github.com` address always leads back to one branch.
- **Pin a link to code.** Press <kbd>y</kbd> while viewing a file on GitHub and the address changes to the exact commit. Line numbers drift; that link won't.
- **Look at it on GitHub.** Check light and dark themes and a phone-width window before you call a page finished.

### Further examples on GitHub

[Awesome README](https://github.com/matiassingers/awesome-readme) is a useful catalogue of techniques. Earlier research directly examined these five README openings, as source markup rather than independently verified hosted views:

| Project | Useful observation |
| --- | --- |
| [Sniffnet](https://github.com/GyulyVGC/sniffnet) | Linked custom badges, a shared palette, illustrated rules and an actual screenshot gallery. |
| [Choo](https://github.com/choojs/choo) | A tiny train motif, centred compact navigation, status badges and credits. Historical service links may be stale. |
| [Nerd Fonts](https://github.com/ryanoasis/nerd-fonts) | SVG title and subtitle, link bar, badges with custom platform support and a substantial explanatory flow diagram. |
| [ImPlot3D](https://github.com/brenocq/implot3d) | Gallery of actual plots, manual and discussion routes, platform workflow badges and accented headings. |
| [PostHog](https://github.com/PostHog/posthog) | Theme-aware logo, real repository metadata badges, compact links and a demo thumbnail. |

Other previously sampled examples: [Gum](https://github.com/charmbracelet/gum), [VHS](https://github.com/charmbracelet/vhs), [Starship](https://github.com/starship/starship), [Rich](https://github.com/Textualize/rich), [Excalidraw](https://github.com/excalidraw/excalidraw), [Dear ImGui](https://github.com/ocornut/imgui), [Doom Emacs](https://github.com/doomemacs/core), [bat](https://github.com/sharkdp/bat), [Fastfetch](https://github.com/fastfetch-cli/fastfetch), [Build Your Own X](https://github.com/codecrafters-io/build-your-own-x), [Mermaid](https://github.com/mermaid-js/mermaid), and [Agent Skills](https://github.com/agentskills/agentskills). They exemplify distinctive identity, real output, reproducible demonstrations, coherent navigation and source/result pairs. They are not additional canonical influences.

| Native device | Design opportunity |
| --- | --- |
| Original masthead, mark, icons, rules, covers | Identity, personality and rhythm. Use original local assets, not copied publisher trade dress. |
| Compact link bars, contents, anchors, credit lines | Orientation and a native repository character. Retain ordinary accessible text links. |
| Badges and status indicators | Link true format, compatibility, version, CI or community metadata to evidence. Verify branch and destination; never invent status. |
| Linked screenshots, recordings, galleries | Actual capabilities with reproducible inputs where practical. Label illustrative material; provide a static route. |
| Picture sources, simple HTML alignment, local SVG/PNG | Theme-aware and visually composed artwork within GitHub's supported subset. Include fallbacks. |
| Alerts, details, code, math, tables, native Mermaid/maps/STL | Different information forms; do not hide necessary conditions or misuse tables as general layout. |
| Releases, issues, discussions, Wiki, Pages, contributors | Routes to real destinations, not fictitious maturity or community activity. |

[VHS](https://github.com/charmbracelet/vhs) supports reproducible terminal demonstrations; [Shields.io](https://shields.io/) provides static and dynamic badges. A custom local badge can avoid external requests. Keep indicators honest and distinguish ornaments from evidence.

Primary renderer references: [README behavior](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes), [formatting](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax), [theme pictures](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/quickstart-for-writing-on-github), [diagrams](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams), [collapsed sections](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/organizing-information-with-collapsed-sections). Arbitrary CSS, JavaScript and scripting inside SVG are not reliable README techniques.

## Graphic design is iterative

Here is one panel from a figure about [Git's HEAD](influences.md#what-does-it-look-like), as first drawn and as published. The source of the first was valid, and every coordinate was where its author intended. Look at the two labels.

<p align="center">
  <img src="../assets/head-first-draft.svg" width="250" alt="First draft. The HEAD label covers part of the main label, and its arrow crosses the line between A and B.">
  <img src="../assets/head-refined.svg" width="250" alt="Refined. HEAD sits to the left of commit C, with a short arrow that crosses nothing.">
</p>

In the draft, HEAD sits on top of `main` and its arrow cuts through the line of history, suggesting a connection that does not exist. That is easy to miss in the code and obvious on the rendered page.

Look at the size readers will see. A 20-pixel badge and a 700-pixel plate need different drawings.

Use a design/proof/refine sequence for substantial new art:

1. Establish the brief: role, subject, audience, aspect ratio, expected displayed size, background, visual language and adjacent elements. Explore alternatives; choose deliberately.
2. Produce the first artwork with appropriate tools and editable sources when feasible. Set type, spacing, contrast, stroke weight, visual balance and geometry intentionally. Tiny icons need strong silhouettes, simple paths, optical centring and adequate breathing room. Small text needs actual size and fallback testing; avoid relying on unusual font glyphs for essential marks.
3. Render the actual assets. Inspect at native size, in context and on relevant light/dark surfaces. Use a sheet of related assets to catch unequal optical weights, inconsistent baselines, spacing and clipped labels. Inspect large explanatory art for semantics as well as visual finish.
4. Make a distinct refinement pass, then render the changed files again. Record what changed and why. Reuse a good visual family rather than rebuilding every asset for novelty. If a preview is unavailable, flag visual approval as unresolved.

Proofing also applies to decorative marks, figure captions and the combination of native badges with custom graphics. For the actual project, check the README as a whole after the individual graphics pass. Local renderers can differ from GitHub. A source check or an enlarged preview alone cannot certify aesthetic quality.

## Teach through the publication

The [source shelf](sources.md) records the mechanisms: Sams' progressive examples and chapter identity, Dummies' and Idiot's Guide's warm contextual guidance, Oxford's sustained argument, DK's visual relationships, O'Reilly's exact technical substance, Pogue's operational insight and the Feynman-style knowledge check.

Give the reader a meaningful question, a mechanism, evidence and an opportunity to vary the conditions. Match figures to the relationship they explain. Use captions that interpret the illustration, and retain searchable text and exact technical reference. Distinguish conceptual art, decoration and actual evidence. A runnable sample with a checked result is the contemporary companion disk.

Let the subject dictate the form. An expert reference can be dense and restrained; a tutorial can be richly illustrated; a PR can rely on excellent connected prose and one telling comparison. Use the precise operational register for conditions, actions and safety, the natural explanatory register for understanding. Do not make accessibility synonymous with reduction.

### At the editor's desk

Read the caption against both drawings. Which one disproves it?

<p align="center">
  <img src="../assets/even.svg" width="344" alt="A. Counter readings 1000, 1300 and 1600 bytes.">
  <img src="../assets/burst.svg" width="344" alt="B. Counter readings 1000, 1600 and 1600 bytes.">
</p>

> The interface transferred 300 bytes every second.

The counter read 1,000 at the start and 1,600 two seconds later. The arithmetic works. The word *every* is the problem. All 600 bytes could have arrived in the first second. The two endpoints would look exactly the same.

```diff
- The interface transferred 300 bytes every second.
+ The counter rose by 600 bytes in two seconds, an average of 300 B/s.
+ The two endpoints alone cannot tell us when the bytes arrived.
```

<details>
<summary>View the diff markup</summary>

````markdown
```diff
- The interface transferred 300 bytes every second.
+ The counter rose by 600 bytes in two seconds, an average of 300 B/s.
+ The two endpoints alone cannot tell us when the bytes arrived.
```
````

</details>

Fold the [two answers](#one-figure-two-themes) away again. The revised caption still holds when all you can see is the original pair of readings.

**Try the edit on another subject.** A diagram shows a square extending 60 pixels above a window. The caption says “The top 60 pixels of the logo are missing.” What else would you need to know?

<details>
<summary>Compare an editor’s answer</summary>

<img src="../assets/clip.svg" width="344" alt="The top 60 px comprise 24 px of margin and 36 px of the circle.">

Where does the painted logo begin, and does the window clip its contents? If the logo starts 24 pixels below the square’s top edge, clipping at the window hides only 36 pixels of the logo at the top. Label the square and the painted shape separately.

</details>

End with the [review](review.md): does the project feel unmistakably itself, at both the large and small scales? Is it beautiful in its own right? Can the visitor learn, act, verify and return?

---

<p align="center"><a href="charter.md">← Charter</a> · <a href="../SKILL.md">Skill</a> · <a href="review.md">Review →</a></p>
