# The drawing and the window

*Workshop 01 · Coordinates and aspect ratio*

[Reading room](../README.md#the-reading-room) · [Try it](#try-it) · [The transform](#the-transform) · [Reference](#reference)

A square illustration arrives in a window twice as wide as it is tall. You can keep its proportions, fill the window, or make sure every part of the drawing is visible — but not necessarily all three. SVG exposes the decision rather than making it for you.

The crucial distinction is between the coordinate rectangle in which the artwork was drawn and the viewport where it appears.

![Three 2:1 viewports contain a square design. Meet preserves the whole drawing with spare space, slice fills and clips, none stretches.](../assets/viewport-comparison.svg)

*Figure 1. Same source coordinates, different transformations.*

## Try it

Open [window.svg](../examples/window.svg) in an SVG-capable browser, or save this complete example as a file.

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

The transformed viewBox is 120 by 120 CSS pixels, centred in the 240 by 120 viewport. The circle remains round. Change `meet` to `slice` and reload. The artwork is now scaled to fill the width, with 60 pixels of the transformed viewBox beyond each of the top and bottom edges. These are expected results calculated from the specification, not observations from your browser.

> [!TIP]
> If an SVG looks stretched, inspect its viewport, viewBox and preserveAspectRatio before editing the path geometry.

## The transform

A 100-unit span must fit 240 pixels horizontally and 120 vertically. The candidate scale factors are therefore 2.4 and 1.2. Maintaining the shape requires one common scale. The smaller one fits the whole rectangle; the larger one covers the viewport. Independent scaling uses both, changing the shape.

The alignment keywords determine where the transformed rectangle sits. `xMidYMid` centres it on both axes; `none` permits nonuniform scaling. That is the useful mental model: two rectangles, a scale and a translation. The [SVG 2 viewport transform algorithm](https://www.w3.org/TR/SVG/coords.html#ComputingAViewportsTransform) specifies the exact rules.

## Reference

For this zero-origin, positive-dimension viewBox:

| Value | Scale (x, y) | Transformed viewBox and offset |
| --- | --- | --- |
| `xMidYMid meet` | 1.2, 1.2 | 120 × 120; (60, 0) |
| `xMidYMid slice` | 2.4, 2.4 | 240 × 240; (0, −60) |
| `none` | 2.4, 1.2 | 240 × 120; (0, 0) |

The bounds refer to the transformed viewBox, not the circle's painted extent. Actual visible overflow depends on clipping and CSS.

<details>
<summary>Under the surface: a viewBox that doesn't begin at zero</summary>

A nonzero minimum coordinate changes the required translation. The alignment offset is applied to the scaled rectangle, not simply to the unscaled user coordinates. Implementations should follow the full normative algorithm rather than generalise this zero-origin example.

</details>

## Experiment

Set the outer width to 120 and height to 240. Predict where the spare space appears with meet, then try slice and none.

<details>
<summary>Check your prediction</summary>

Meet uses 1.2 on both axes, leaving 60 pixels above and below the drawing. Slice uses 2.4, extending 60 pixels past both side edges. None uses 1.2 horizontally and 2.4 vertically. The orientation changes; the underlying decision does not.

</details>

Further reading: [SVG 2 coordinate systems and units](https://www.w3.org/TR/SVG/coords.html). The figure is an original conceptual plate, not a browser screenshot.
