<p align="center"><img src="../assets/icon-art.svg" width="25" alt=""><br>
<sub>WORKSHOP 01 &nbsp; / &nbsp; SVG COORDINATES</sub></p>

<h1 align="center">The drawing and the window</h1>

<p align="center"><a href="#try-it">Try it</a> · <a href="#the-mechanism">Mechanism</a> · <a href="#reference">Reference</a> · <a href="#experiment">Experiment</a><br>
<sub>Companion file · <a href="../examples/window.svg">window.svg</a></sub></p>

A square drawing meets a wide window. To display it, SVG can preserve its shape and show everything, preserve its shape and fill the window, or stretch it in each direction. The original drawing is the same in every case; the mapping between two coordinate rectangles changes.

![Meet fits the full drawing; slice fills and crops above and below; none stretches.](../assets/viewport-comparison.svg)

**Figure 1.1** · *Three transformations of the same drawing.*

## Try it

Open [window.svg](../examples/window.svg) in an SVG-capable browser, or save this complete listing as an SVG file:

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

The transformed viewBox should be 120 × 120 CSS pixels, centred in the 240 × 120 viewport. Change `meet` to `slice` and reload. The viewBox now covers 240 × 240 pixels, extending 60 pixels above and below. These predictions follow the specification; they are not browser measurements.

> [!TIP]
> Inspect the viewBox, viewport and preserveAspectRatio before changing paths to fix an apparent distortion.

## The mechanism

A 100-unit span must map to 240 pixels horizontally and 120 vertically. The candidate scale factors are 2.4 and 1.2. To keep the drawing's proportions, choose a common scale: the smaller fits everything, the larger fills the window. With `none`, use both factors independently.

Alignment sets the translation. `xMidYMid` centres the scaled rectangle in both directions. For the full algorithm, see the [SVG 2 specification](https://www.w3.org/TR/SVG/coords.html#ComputingAViewportsTransform).

## Reference

For this zero-origin viewBox with positive dimensions:

| Setting | Scale (x, y) | Transformed viewBox; offset |
| --- | --- | --- |
| `xMidYMid meet` | 1.2, 1.2 | 120 × 120; (60, 0) |
| `xMidYMid slice` | 2.4, 2.4 | 240 × 240; (0, −60) |
| `none` | 2.4, 1.2 | 240 × 120; (0, 0) |

These bounds are the transformed coordinate rectangle, not the circle's painted extent. Actual overflow visibility also depends on viewport clipping and CSS.

<details>
<summary><strong>Under the surface: nonzero origins</strong></summary>

A nonzero viewBox minimum changes the required translation. Alignment positions the scaled rectangle, not the original coordinates. Follow the normative transformation algorithm when implementing a renderer.

</details>

## Experiment

Swap the width and height to 120 × 240. Predict which direction contains spare space with meet before reloading. Then compare slice and none.

<details>
<summary>Check your prediction</summary>

Meet uses scale 1.2 and leaves 60 pixels above and below. Slice uses 2.4, extending 60 pixels to either side. None uses 1.2 horizontally and 2.4 vertically.

</details>

**Further reading:** [SVG 2 — coordinate systems and units](https://www.w3.org/TR/SVG/coords.html). Figure 1 is original conceptual art, not a screenshot.

<p align="center"><img src="../assets/colophon.svg" width="400" alt=""></p>

<p align="center"><a href="../README.md#reading-room">Reading room</a> · <a href="reading-a-counter.md">Reading a counter →</a></p>
