# The README as a lobby

*GitHub field guide · supplementary implementation research, 10 December 2026*

The [charter](charter.md) governs the publication. The eight canonical influences remain unchanged. This survey concerns how to realise that ambition within GitHub's medium, not how to redefine good technical writing.

## A visit, not a document template

A visitor arrives with a question, often before they know the vocabulary of the project. The lobby should establish identity, give a reason to care, show an honest glimpse of what is inside, and direct them to their next destination.

Sketch the opening in the actual repository context. GitHub already surrounds the README with a file tree, sidebar, repository description and navigation. A giant duplicated title, three banners, a dozen counters and a long table of contents can make the first useful sentence surprisingly difficult to find.

Consider distinct visits:

| Visitor | The question they bring | An appropriate entrance |
| --- | --- | --- |
| Curious reader | What is this, and why is it interesting? | An honest one-sentence premise and an intriguing example or original visual identity |
| Potential user | Will this do what I need? | Actual capabilities, example output, requirements, known limitations |
| New adopter | How do I make it work? | One safe, reproducible path or a direct platform-specific installation guide |
| Returning practitioner | Where is the exact thing I need? | Descriptive links to tasks, reference, FAQ, troubleshooting |
| Contributor | How does it fit together, and how can I help? | Architecture, source, tests, contribution expectations and status |

Do not mechanically create five sections. Choose the right routes and make them visible. A tiny library may need only a sentence, a working example and API links. A large ecosystem may benefit from a distinct entry gallery, concept map, user guide and developer handbook. Keep essential constraints visible and avoid hiding them behind expandable details.

A lobby has aesthetic character independent of how efficiently it directs people. Art direction can make an austere systems project feel precise, a creative tool feel playful, or an educational project feel inviting. The style comes from the project, not from a generic README template.

## A survey of actual repository presentations

The following examples were inspected in GitHub's retrieved README text/structure, including references to examples and media. The survey is qualitative, not a ranking, and does not establish reader preference or independently certify the visual rendering of every page. The examples are public and change over time.

| Repository | Observed mechanism | What to take, and what not to take |
| --- | --- | --- |
| [VHS](https://github.com/charmbracelet/vhs) | Its own generated demo is linked to the source; the tutorial leads into a tape file, resulting GIF and examples directory. | Use the project itself to provide visible proof. Link the recipe that made the evidence; do not fabricate a demonstration. |
| [Doom Emacs](https://github.com/doomemacs/core) | Top navigation leads to installation, docs, FAQ, screenshots and contributions. The introduction tells a distinctive story and states project design principles. | Express a real point of view. Let personality emerge from the problem and its tradeoffs; do not force a mascot or joke. |
| [Dear ImGui](https://github.com/ocornut/imgui) | Navigation distinguishes integration, demo, galleries, documentation, community and support; a gallery shows actual projects. | Separate what the tool looks like from what people have built with it. Link examples, integration paths and supporting material. |
| [bat](https://github.com/sharkdp/bat) | Short usage examples move into concrete integration recipes with adjacent explanation. | Show the tool in a real workflow, including surprising behavior and limitations. |
| [Fastfetch](https://github.com/fastfetch-cli/fastfetch) | Screenshot presets are discoverable in the repository; platform installation, usage and customization are separated. | Make attractive output reproducible; avoid dumping all platform instructions into the first viewport. |
| [Build Your Own X](https://github.com/codecrafters-io/build-your-own-x) | Tutorials are grouped by the technology a reader wants to build. | Use the visitor's interest as the navigation vocabulary, rather than the maintainer's directory structure. |
| [Mermaid](https://github.com/mermaid-js/mermaid) | Example syntax is paired with native rendering and links to documentation and live editors. | Show the input and its visible outcome; let the reader modify it. Keep dense reference material accessible. |
| [Agent Skills](https://github.com/agentskills/agentskills) | Explains discovery, activation and execution before linking specification, examples and guides. | Give an unfamiliar format a compact mental model and a path to the exact contract. |
| [Awesome README](https://github.com/matiassingers/awesome-readme) | Curates projects and particular README techniques. | Use as a discovery catalogue, not a recipe, and inspect original repositories before adopting ideas. |

Different subjects call for different treatment. A gallery is powerful for an interface library but may be unnecessary for a cryptographic primitive. Animated terminal output can demonstrate a workflow, but a static transcript is often easier to search, quote and copy. Choose visual elements by editorial purpose and the cost of maintaining them.

## GitHub is a richer medium than headings and bullets

Use the affordances the target actually supports. The following are documented by GitHub, with sources linked below.

| Feature | Editorial use | Constraints |
| --- | --- | --- |
| Repository README, automatic outline, heading anchors, relative paths | Lobby and natural onward navigation | Do not duplicate the file tree or generate an enormous index automatically. Keep relative links valid across branches. |
| Local SVG/PNG and linked images | Original art direction, diagrams, real screenshots, visual galleries | Prefer text for commands and essential facts. Keep assets local where possible, use meaningful alt text and verify legibility. A linked image can lead to an example; give an ordinary text route too. |
| HTML picture with prefers-color-scheme sources | Purpose-designed light/dark artwork | Include a fallback image; avoid theme-dependent essential content. Check actual GitHub display, not only browser preference. |
| Fenced code with language identifiers, inline code and math | Exact syntax, example input and output, mathematical explanation | Keep code copyable and distinguish example from observed result. |
| Mermaid, GeoJSON, TopoJSON, ASCII STL fences | Native architecture diagrams, sequence/state flows, geographic models, 3D geometry where appropriate | Verify native rendering and supported syntax/version. Provide an explanation or fallback for other viewers. Use original SVG when precise composition matters. |
| Details and summary | Optional expert depth, alternative platforms, extended output | Do not collapse requirements, warnings or the only route to a task. Use descriptive summaries. |
| Native Note, Tip, Important, Warning, Caution alerts | Semantic editorial panels inspired by book sidebars | Use the meaning, not the colour; keep a critical condition adjacent to the affected action. |
| Tables, captions, emphasis and thematic breaks | Comparison, visual rhythm, figure interpretation | Tables are poor substitutes for arbitrary multi-column layout, particularly on mobile. |
| Releases, Wiki, Discussions, Issues and contributor files | Routes beyond the lobby | Direct visitors to actual destinations that exist. State whether help is provided and avoid fabricated status or claims of maturity. |

Where suitable, use GitHub Pages or a documentation site for complex multi-column layouts, search and deeper navigation. The README remains the front door even when the interior is hosted elsewhere. Do not require a website or build process for a simple repository. Do not assume arbitrary CSS, scripts, inline SVG or interactive widgets will survive GitHub sanitisation.

**Optional tooling:** reproducible terminal recordings such as [VHS](https://github.com/charmbracelet/vhs), local screenshots, SVG source, and documentation checks can support the art direction. Avoid adding a dependency solely to generate a decorative badge or banner. Record commands and source for generated evidence where practical.

## A practical composition pass

1. Establish the real promise and current status. Read the implementation and source docs. Identify the two or three destinations the most likely visitors need.
2. Create a subject-specific visual vocabulary: colour, geometry, illustration, typography within artwork, scale and caption style. Decide which images are expressive, which explanatory, and which are actual evidence. Choose the first focal point; do not stack several competing ones.
3. Build the opening with an honest premise, a direct next step, and concrete evidence. A short example with source is usually more persuasive than a paragraph of adjectives.
4. Arrange subsequent sections as a tour: enough explanation to understand the project, routes to richer documentation, requirements/status and contribution information. Keep authoritative facts, safety constraints and actual commands available as searchable text.
5. Review the lobby and follow its routes. Test links, examples, image rendering at different widths and themes, and the first useful action. Inspect the opening plus the scrolling sequence and at least one destination. Preserve useful details by relocating them rather than deleting them.

Aesthetic approval is independent of these mechanical checks. A beautiful cover does not prove that the lobby works; a working lobby is not automatically beautiful.

## Primary renderer references

- [About repository READMEs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes)
- [Basic writing and formatting syntax](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax)
- [Quickstart for writing on GitHub: theme-dependent pictures](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/quickstart-for-writing-on-github)
- [Creating diagrams](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams)
- [Organizing information with collapsed sections](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/organizing-information-with-collapsed-sections)
- [Creating screenshots](https://docs.github.com/en/contributing/writing-for-github-docs/creating-screenshots)

This field guide supplements the book corpus. It does not modify the canonical influences or turn GitHub features into requirements for non-GitHub publications.
