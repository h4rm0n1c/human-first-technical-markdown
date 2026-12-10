# The art of the repository

*Field guide · Composition, discovery and modern Markdown*

[The charter](charter.md) defines why we publish; this guide describes how to turn those intentions into a real reading experience. The source books remain the intellectual foundation. Modern repositories demonstrate how the medium can carry it.

## The memorable encounter

A visitor usually sees a repository before they know its terminology. Give them something specific to remember: an intriguing capability, a delightful real example, an unusual illustration, a revealing question, a distinctive editorial voice or a gallery. Make the promise visible and give the visitor a next action. A terminal demonstration can lead to its script; an original cover can open its chapter; a conceptual plate can lead to a working experiment.

Consider three or more plausible directions for a substantial redesign. A high-performance tool might feature a reproducible trace, a hardware driver an original annotated board or architecture plate, a visual application a gallery of genuine outputs, an educational project a bookshelf. A striking editorial image can be justified by beauty and identity alone. Don't choose the same aesthetic for all four. Integrate the most compelling device into the project, then repeat its visual language only where useful. Novelty without substance or character is noise.

## The GitHub medium

The following qualitative survey consolidates earlier retrieved README structures, media references and links, not a fresh exhaustive visual inspection or controlled ranking. Each repo is an implementation example; none replaces the book canon.

| Repository | What to observe and adapt |
| --- | --- |
| [Gum](https://github.com/charmbracelet/gum) | Playful visual brand and a terminal demo with source. Delight and reproducible evidence can coexist. |
| [VHS](https://github.com/charmbracelet/vhs) | The project generates its own showcase; input and output lead to further examples. |
| [Starship](https://github.com/starship/starship) | The spaceflight identity extends into naming, presets and community vocabulary. |
| [Rich](https://github.com/Textualize/rich) | A gallery of rendered terminal capabilities is more compelling than a feature inventory. |
| [Excalidraw](https://github.com/excalidraw/excalidraw) | A distinctive drawing aesthetic expresses the software's actual character, with a route to the live application. |
| [Doom Emacs](https://github.com/doomemacs/core) | Strong authorial viewpoint, explicit design philosophy and direct entrances to setup and documentation. |
| [Dear ImGui](https://github.com/ocornut/imgui) | Community gallery, integration guidance, examples and help form separate but connected destinations. |
| [bat](https://github.com/sharkdp/bat) | Concrete workflow integrations beside the commands that produce them. |
| [Fastfetch](https://github.com/fastfetch-cli/fastfetch) | Visually engaging results connected to reusable configuration. |
| [Build Your Own X](https://github.com/codecrafters-io/build-your-own-x) | An invitation to explore a curated collection by the visitor's interests. |
| [Mermaid](https://github.com/mermaid-js/mermaid) | Diagram syntax beside a rendered result, with routes to experimentation and reference. |
| [Agent Skills](https://github.com/agentskills/agentskills) | A compact conceptual model before precise specification links. |
| [Awesome README](https://github.com/matiassingers/awesome-readme) | A discovery catalogue; inspect its actual project links rather than applying a template. |

Use a project's strongest truthful result or intrinsic aesthetic as a focal point. A curated gallery can reveal variety, a live demo can invite experimentation, and an unexpected technical fact can earn the next scroll. The choice is an editorial decision, not a required media type.

### A medium-specific toolkit

| GitHub affordance | Useful application and limit |
| --- | --- |
| Local images, linked images, SVG/PNG | Original art, figures, screenshots, galleries and visual entrances. Keep essential content and text links outside the image. |
| HTML picture and prefers-color-scheme sources | Distinct light/dark variants with a fallback image; test actual host behavior. |
| Native alerts; details/summary | Distinct semantic panels and optional depth. Never collapse essential hazards or prerequisites. |
| Fenced syntax, math, tables | Accurate commands, outputs, equations and comparisons. Do not misuse tables as arbitrary page layout. |
| Native Mermaid, GeoJSON, TopoJSON, ASCII STL | Architecture, geographic or geometric models where supported. Provide text equivalents or fallback for other renderers. |
| Animated GIFs and recordings | Reproducible time-dependent demonstrations; link input/source and provide a static route. Avoid motion as decoration that impairs reading. |
| Meaningful badges, icons, custom marks | A few verified status signals, anchors or original visual motifs. Link actual release/CI evidence; do not fabricate adoption, endorsements or status. |
| Repository navigation, Releases, Wiki, Discussions, Issues, contributor files and Pages | Connect the lobby to a real supporting publication. Use features that actually exist; no website required for a small repo. |

Prefer native Markdown and supported HTML; the host controls typefaces, sanitisation and much of the layout. Do not assume arbitrary CSS, inline SVG scripting or JS will work. Compose original SVG assets with editable sources and consistent labels, use real screenshots for actual interfaces, and use media size economically. Check dark/light, narrow/normal, accessible labels and non-image fallback. Review the full scroll, not only the hero.

Primary references: [README behavior](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes), [formatting syntax](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax), [theme-aware pictures](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/quickstart-for-writing-on-github), [native diagrams](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams), [collapsed sections](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/organizing-information-with-collapsed-sections). [VHS](https://github.com/charmbracelet/vhs) is an optional demonstration tool, not a mandatory dependency.

## Compose the lobby and the rooms

Start with arrival: can the curious reader identify the project and its distinctive idea, the adopter find the first working action, the experienced user locate exact reference, and the contributor reach implementation and expectations? The README should make those routes visible without duplicating the whole documentation tree. Design in the context of GitHub's own surrounding interface. Leave room for the project rather than stacking several headers and logos.

Design each interior page for its own function. A tutorial can use progressive discoveries, a large opening figure and a workshop. A reference might be dense, elegantly restrained and fast to search. An engineering review may need one excellent comparison figure and a sustained argument. A larger collection can benefit from recurring chapter identities, a conceptual index, topic cross-links and a visual vocabulary. A short bug fix explanation should not be inflated into a publication.

## The editorial toolkit

A figure can show anatomy, causal sequence, change over time, two controlled alternatives, a real interface or a conceptual relationship. A caption should explain what to notice. Use expressive artwork as art; do not disguise it as measured evidence. Establish a palette, typography within artwork, alignment, consistent line weight and intentional contrast. Let major chapter openings differ from technical plates. Choose hierarchy, spacing and rhythm before polishing sentences.

To teach a mechanism, find the distinction that makes a new prediction possible. Introduce a real question and a whole example. Explain the important steps, provide the exact contract, vary one condition and give a way to check the prediction. Distinguish assumptions and limits. A small runnable example or fixture is a modern companion disk. Link to the code and test where feasible.

Use precise operational language and natural explanatory prose where each belongs. Keep essential safety conditions and prerequisites in the main route. Give an optional novice on-ramp or expert aside when it helps. Use cross-references, term review and further reading without mechanical repetition. A sustained argument should remain sustained; do not force everything into bullets. A factually accurate source inventory must survive any rewrite.

## A final design question

If the logo were removed, could this page belong to any unrelated project? Does its most memorable moment express something distinctive, and lead to something real? Does the identity continue into the rooms beyond the lobby? Does the reader have a reason to open another page?

Those questions belong to the [review](review.md). They cannot be answered by counting images or badges.
