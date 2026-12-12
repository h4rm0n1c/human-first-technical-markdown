<p align="center"><img src="../assets/icon-art.svg" width="25" alt=""><br>
<sub>WORKSHOP 01 &nbsp; / &nbsp; SVG COORDINATES</sub></p>

<h1 align="center">The drawing and the window</h1>

<p align="center"><a href="#try-it">Try it</a> · <a href="#the-mechanism">Mechanism</a> · <a href="#reference">Reference</a> · <a href="#experiment">Experiment</a><br>
<sub>Companion file · <a href="../examples/window.svg">window.svg</a></sub></p>

Your logo contains a circle. In a wide banner it turns into an oval. A colleague fixes the oval, but now the top and bottom are missing. You compare the two files. Every coordinate in the drawing is identical.

The choice lies in how the drawing’s square coordinate system (the **viewBox**) fits the rectangular space on screen (the **viewport**). Would you accept empty space around the drawing, crop its edges or stretch the circle?

![Meet fits the full drawing; slice fills and crops above and below; none stretches.](../assets/viewport-comparison.svg)

**Figure 1.1** · *Watch the circle and the outer rectangle separately. A round circle can survive even when the rectangle extends beyond the window.*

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

1. With `xMidYMid meet`, look for a 120 × 120 square centred in a 240 × 120 viewport. The outer circle should be 96 CSS pixels across.

   <a href="../examples/window.svg"><img src="../examples/window.svg" width="240" alt="wide · meet"></a>

2. Change `meet` to `slice`, save and reload. The square now spans 240 × 240 pixels. It extends 60 pixels past each horizontal edge. The circle stays round.

   <a href="../examples/window-wide-slice.svg"><img src="../examples/window-wide-slice.svg" width="240" alt="wide · slice"></a>

3. Replace the **whole** attribute value with `none`. The square fills the rectangle exactly. The circle becomes an ellipse 192 pixels wide and 96 high.

   <a href="../examples/window-wide-none.svg"><img src="../examples/window-wide-none.svg" width="240" alt="wide · none"></a>

These are predictions for the stated viewport. If the page scales the entire image, check the ratio of width to height first. A uniformly enlarged circle still has equal diameters.

> [!TIP]
> Inspect the viewBox, viewport and preserveAspectRatio before changing paths to fix an apparent distortion.

## The mechanism

A 100-unit span must map to 240 pixels horizontally and 120 vertically. The candidate scale factors are 2.4 and 1.2. To keep the drawing's proportions, choose a common scale: the smaller fits everything, the larger fills the window. With `none`, use both factors independently.

Alignment sets the translation. `xMidYMid` centres the scaled rectangle in both directions. For the full algorithm, see the [SVG 2 specification](https://www.w3.org/TR/SVG/coords.html#ComputingAViewportsTransform).

### Where did the missing pixels go?

<img src="../skills/human-first-technical-markdown/assets/clip.svg" width="344" alt="The viewport clips 24 pixels of margin and 36 pixels of the circle at each end.">

Under `slice`, the vertical offset is `(120 − 240) / 2 = −60`. The outer circle starts at drawing coordinate `y = 50 − 40 = 10`. Its top therefore lands at `10 × 2.4 − 60 = −36` CSS pixels.

With clipping at the viewport, **36 pixels of the circle’s height** disappear at the top. The other 24 pixels belong to the margin above it. Measuring the missing part of the circle alone would give you the wrong offset.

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

| Meet | Slice | None |
| :---: | :---: | :---: |
| <a href="../examples/window-tall-meet.svg"><img src="../examples/window-tall-meet.svg" width="120" alt="tall · meet"></a> | <a href="../examples/window-tall-slice.svg"><img src="../examples/window-tall-slice.svg" width="120" alt="tall · slice"></a> | <a href="../examples/window-tall-none.svg"><img src="../examples/window-tall-none.svg" width="120" alt="tall · none"></a> |

Meet uses scale 1.2 and leaves 60 pixels above and below. Slice uses 2.4, extending 60 pixels to either side. None uses 1.2 horizontally and 2.4 vertically.

</details>

**Further reading:** [SVG 2 — coordinate systems and units](https://www.w3.org/TR/SVG/coords.html). The diagrams show calculated geometry.

<p align="center"><img src="../assets/colophon.svg" width="400" alt=""></p>

<p align="center"><a href="../README.md#reading-room">Reading room</a> · <a href="reading-a-counter.md">Reading a counter →</a></p>
