# The art of the repository

*Field guide / Composition, character and GitHub craft*

The [charter](charter.md) fixes the intellectual and aesthetic foundations. This guide translates the source books into digital publishing, and uses excellent repositories to understand the medium.

## Start with a signature

A technical publication should be recognisable without its logo. Start with its subject and the audience's real curiosity. Consider three plausible directions: a beautiful visual metaphor, a reproducible striking result, a progressive tour, an elegant argument or something else specific to the project. Choose a focal point with a meaningful next action. A gallery is appropriate for a visual system; an annotated trace may be the memorable device for a driver. Don't invent an unrelated mascot or impose this repository's bookshelf on another project.

Think at two scales. The macro-composition establishes the opening, pace, hierarchy and relationship of pages. The fine details give the work texture: a tiny chapter mark, a carefully drawn rule, a badge, icon, quick link, caption, compact footer or recurring graphic treatment. They may serve beauty, identity, orientation, or evidence. Coherence does not require sparseness; decoration is not intrinsically bad. Neither should every square inch demand attention.

## The GitHub medium

[Awesome README](https://github.com/matiassingers/awesome-readme) is a catalogue of this medium's repertoire. Its entries cover far more than cover images: badges, centred menus, custom artwork and separators, animated examples, icons, release/download routes, collapsible details, contributor sections, architectural maps, credits and community links. Use the catalogue to discover actual implementations, not as a compulsory template.

The following five README openings were inspected directly for edition 07 (source markup, not independent rendered-page evaluation):

| Repository | Observed details | Adaptation |
| --- | --- | --- |
| [Sniffnet](https://github.com/GyulyVGC/sniffnet) | Centred banner, linked custom download/roadmap/website/wiki badges, flag links, graphical rules and mixed-size screenshot gallery. | Integrate small furniture with the palette and the user's destinations. |
| [Choo](https://github.com/choojs/choo) | Train emoji motif, compact centred badges, pipe-separated navigation and small credit line. | The joke, navigation and visual identity can share one composition. Historical badge targets may be stale. |
| [Nerd Fonts](https://github.com/ryanoasis/nerd-fonts) | SVG logo and subtitle, compact link bar, badges including a customised platform-support image, then a substantial visual explanation. | Use recognisable GitHub furniture beside serious technical content. |
| [ImPlot3D](https://github.com/brenocq/implot3d) | Two rows of real plot thumbnails, compact documentation/discussion links, platform workflow badges and emoji-accented headings. | Let the actual capabilities be the showcase; connect real platform status to evidence. |
| [PostHog](https://github.com/PostHog/posthog) | Theme-aware logo, live repository badges, compact navigation and linked demo thumbnail. | Make the entrance immediately actionable, with status grounded in real links. |

Earlier qualitative research also identified [Gum](https://github.com/charmbracelet/gum) and [VHS](https://github.com/charmbracelet/vhs) for reproducible visual terminal demos; [Starship](https://github.com/starship/starship) for a consistent theme; [Rich](https://github.com/Textualize/rich), [Excalidraw](https://github.com/excalidraw/excalidraw) and [Dear ImGui](https://github.com/ocornut/imgui) for recognisable output and galleries; [Doom Emacs](https://github.com/doomemacs/core) for distinctive voice and navigation; [bat](https://github.com/sharkdp/bat) and [Fastfetch](https://github.com/fastfetch-cli/fastfetch) for practical examples and reproducible configurations; [Build Your Own X](https://github.com/codecrafters-io/build-your-own-x) for an invitation to explore; [Mermaid](https://github.com/mermaid-js/mermaid) for source/result pairs; and [Agent Skills](https://github.com/agentskills/agentskills) for a conceptual model and precise specification. These are implementation references, not additional canonical book influences.

### Repository furniture

Choose details according to project type and evidence:

| Detail | Purpose and constraints |
| --- | --- |
| Masthead, logo, accent icons, original separators, illustrated covers | Recognition, personality and visual rhythm. Use local assets and deliberate visual relationships; no arbitrary decoration quota. |
| Centred navigation, quick links, mini index, small typographic credits | Make the lobby feel deliberate and connect to actual destinations. Keep link text meaningful and readable when wrapped. |
| Static/custom badges and linked marks | Format, compatibility, status, documentation, version or destinations. Prefer cohesive colours and accurate labels; do not imply endorsement or conformance without evidence. |
| Dynamic badges (GitHub Actions, repository metadata, package registries) | Surface real CI, releases or community signals. Verify the source and branch, link to evidence, allow a text fallback. Do not invent CI, downloads, license, stability or support. External services may cache data or fail. |
| Real screenshots, demos, recordings, small galleries and source links | Show capabilities, not marketing claims. Make actual results reproducible when possible; static text remains valuable. |
| Native alerts, details/summary, code fences, math, tables, Mermaid, maps, STL | Give a different editorial form to distinct kinds of information. Verify renderer support; never hide a required condition or use tables as a fragile layout engine. |
| Theme-aware picture, linked local SVG/PNG, simple supported HTML alignment and image sizing | Give the page a considered visual language within the host's restrictions. Provide fallback, accessible descriptions and legible small-screen layout. |
| Community/credits/colophon, changelog, releases, issues and contributor routes | Make it feel like a living repository. Use real destinations; acknowledge sources and people appropriately. Don't create vanity metrics or fake endorsements. |

For GIFs or terminal recording, [VHS](https://github.com/charmbracelet/vhs) is one option; generate actual demos, not fabricated screenshots. [Shields.io](https://shields.io/) offers static and dynamic badges. Custom SVG badges can be more coherent and avoid unnecessary third-party requests. A status badge is a factual statement; an ornamental mark is not.

GitHub references: [README behavior](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes), [basic formatting](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax), [theme-aware pictures](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/quickstart-for-writing-on-github), [native diagrams](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams), [collapsed sections](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/organizing-information-with-collapsed-sections). Check what the actual renderer supports. Arbitrary inline CSS, JS, and scripting inside SVG are not a dependable publishing technique.

## The lobby and its rooms

A visitor wants to know what the project is, whether it is relevant, how to use it, where the deeper reference lives, and how to participate. Put a truthful premise, memorable element and useful next action early. Use a concise capability list, platform/installation routes and genuine examples as appropriate. A native repository status strip can establish context without several paragraphs. The main page should remain useful even without its images.

Interior pages need their own forms. The first read is a journey; the hundredth is a lookup. A large collection may have sequential chapters, topic maps, task indexes, reference entries, cross-links and a glossary. A small project may only need a working example and reference links. Design the whole route before adding decoration.

## Teaching and visual composition

Use the source book mechanisms according to their roles: Sams' progression and recurring lesson identity; Dummies and Idiot's Guide context, friendly voice and misconceptions; Oxford's sustained argument and space; DK's visual relationships; O'Reilly's precision and real examples; Pogue's practical knowledge and layered expertise. Explain and test a mechanism in the Feynman spirit. [The evidence register](sources.md) records the editions and sampled pages.

Build a meaningful whole before unpacking its parts. Match examples to actual behavior, compare conditions, name exceptions, and offer a checked variation. Give operational text exact actions and results. A reference may be dense, a narrative expansive, a warning brief. The art director chooses hierarchy, typography within artwork, palette, scale, line weights and the amount of negative space; an annotated figure has an explanatory purpose, a decorative plate may simply be beautiful. Keep essential information in text.

Review the result in its native setting: does it read like a living, distinctive repository as well as a serious publication? Are the small details integrated with the big idea? Does the aesthetic survive without banners and is it still recognisable? Follow the destinations, inspect actual rendering and ask a human to judge the pleasure of reading. See [review](review.md).
