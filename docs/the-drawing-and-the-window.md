# The drawing and the window

<p><sub>WORKSHOP 01 &nbsp; / &nbsp; SVG COORDINATES</sub></p>

[← Reading room](../README.md#reading-room) · [Try it](#try-it) · [Mechanism](#mechanism) · [Reference](#reference)

A square drawing arrives in a rectangular window. SVG has to choose between fitting the whole drawing, filling the window without distorting its proportions, or stretching the drawing to occupy the available space. These are choices about a mapping between two coordinate systems, not about changing the original paths.

![Meet fits a square drawing with space on either side; slice fills by cropping top and bottom; none stretches it.](../assets/viewport-comparison.svg)

*Figure 1. The source drawing is unchanged; only its transform into the viewport changes.*

## Try it

Open [window.svg](../examples/window.svg) in a browser that supports SVG, or save this listing as an SVG file.

```xml
<svg xmlns="http://www.w3.org/2000/svg"
     width="240" height="120"
     viewBox="0 0 100 100"
     preserveAspectRatio="xMidYMid meet">
  <rect width="100" height="100" fill="#e2eee7"/>
  <circle cx="50" cy="50" r="40" fill="#176c69"/>
  <circle cx="50" cy="50" r="10" fill="#f4bd68"/>
</svg>
```

The 100 × 100 coordinate rectangle is expected to occupy 120 × 120 CSS pixels, centred in a 240 × 120 viewport. The circle remains round. Change `meet` to `slice` and reload the SVG. Now the transformed viewBox covers 240 × 240 pixels: 60 pixels extend beyond the top and 60 beyond the bottom. These results are calculated from the specification, not observations from your browser.

> [!TIP]
> When artwork seems distorted, inspect the viewBox, viewport and preserveAspectRatio before modifying the paths.

## Mechanism

The horizontal scale needed to fill the window is 240/100 = 2.4; the vertical scale is 120/100 = 1.2. Keeping the original shape requires a common scale. Choose the smaller to fit everything, the larger to fill the window, or both independently to stretch.

Alignment determines the translation. `xMidYMid` centres the scaled rectangle in both directions. The [normative SVG 2 algorithm](https://www.w3.org/TR/SVG/coords.html#ComputingAViewportsTransform) gives the exact transformation. Remember two rectangles, a scale and a translation rather than memorising three keywords in isolation.

## Reference

For this zero-origin viewBox with positive dimensions:

| Setting | Scale (x, y) | Transformed bounds; offset |
| --- | --- | --- |
| `xMidYMid meet` | 1.2, 1.2 | 120 × 120; (60, 0) |
| `xMidYMid slice` | 2.4, 2.4 | 240 × 240; (0, −60) |
| `none` | 2.4, 1.2 | 240 × 120; (0, 0) |

Bounds describe the viewBox, not the circle's painted extent. Visible overflow also depends on clipping and CSS.

<details>
<summary><strong>Under the surface: a nonzero origin</strong></summary>

A viewBox beginning away from (0, 0) requires additional translation. Alignment places the scaled rectangle rather than its original unscaled coordinate origin. Follow the full normative algorithm when implementing a renderer.

</details>

## Experiment

Set width to 120 and height to 240. Predict the scale and spare space for meet, then compare slice and none.

<details>
<summary>Check your prediction</summary>

Meet uses 1.2 on both axes and leaves 60 pixels at top and bottom. Slice uses 2.4 and extends 60 pixels past each side. None uses 1.2 horizontally and 2.4 vertically. The orientation changes; the mapping principle does not.

</details>

**Further reading:** [SVG 2 — coordinate systems, transformations and units](https://www.w3.org/TR/SVG/coords.html). Figure 1 is original conceptual art, not a screenshot.

<p align="center"><sub><a href="../README.md#reading-room">READING ROOM</a> · <a href="reading-a-counter.md">NEXT / TELEMETRY →</a></sub></p>
