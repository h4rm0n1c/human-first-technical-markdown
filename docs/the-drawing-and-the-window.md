# The drawing and the window

*Illustrated workshop · Coordinates and aspect ratio*

[Back to the reading room](../README.md) · [Try it](#try-it) · [The mechanism](#the-mechanism) · [Exact reference](#exact-reference) · [Workshop](#workshop)

A square drawing arrives on a rectangular screen. You have three perfectly reasonable desires: keep the whole drawing visible, fill the available area, or use every pixel without leaving any gaps. You cannot satisfy all three without compromise.

SVG makes that choice explicit. The useful distinction is between **the drawing's coordinate system** and **the window in which it appears**.

![Three differently fitted views of a circular lighthouse emblem in a rectangular viewport. The meet view keeps the circle round with space at each side; slice clips top and bottom; none stretches the circle into an ellipse.](../assets/viewport-comparison.svg)

*Figure 1. The artwork has not changed. Only the transformation from its coordinates into the viewport has changed.*

## Try it

Save the following as `window.svg`, or open the [companion SVG](../examples/window.svg) in a modern SVG-capable browser. This is an original self-contained example with no external dependencies.

```xml
<svg xmlns="http://www.w3.org/2000/svg"
     width="240" height="120"
     viewBox="0 0 100 100"
     preserveAspectRatio="xMidYMid meet">
  <rect width="100" height="100" fill="#edf0e9"/>
  <circle cx="50" cy="50" r="40" fill="#246a75"/>
  <circle cx="50" cy="50" r="10" fill="#f5bd58"/>
</svg>
```

The square coordinate area occupies 120 by 120 CSS pixels, centred in the 240 by 120 viewport. Its circle remains round. Change only `meet` to `slice` and reopen the file. The drawing now fills the width, with part of the drawing outside the viewport. These are expected results derived from the specification, not a measurement of your browser.

> [!TIP]
> When an SVG looks distorted in a layout, inspect the outer dimensions and viewBox before editing the paths. The problem may be the transform, not the artwork.

## The mechanism

The `viewBox` defines a rectangle in the drawing's user coordinates. The viewport defines the rectangle available for display. With our dimensions, a 100-unit horizontal span must fit 240 pixels; a 100-unit vertical span must fit 120. Those are scale factors of 2.4 and 1.2 respectively.

To preserve the drawing's proportions, SVG must use the same scale factor for both axes. Which one?

- With `meet`, use the smaller factor, 1.2. The complete drawing fits; 60 pixels remain at each side.
- With `slice`, use the larger factor, 2.4. The drawing fills the width, but extends 60 pixels above and below the viewport.
- With `none`, use both factors independently. The circle becomes an ellipse.

The alignment keywords determine where the uniform scaling is placed. `xMidYMid` centres the transformed viewBox on both axes. The behaviour follows the transform algorithm in the [SVG 2 coordinate systems specification, §8.2](https://www.w3.org/TR/SVG/coords.html#ComputingAViewportsTransform).

The point is not to memorise three words. It is to recognise two rectangles and a mapping between them. The same mental model helps when reasoning about video aspect ratio, image crops or viewport fit, though those APIs have their own semantics.

## Exact reference

For an outer SVG with a positive viewBox width and height and a positive viewport:

| Setting | Scale | Result for this example |
| --- | --- | --- |
| `xMidYMid meet` | min(240/100, 120/100) = 1.2 | Drawing bounds 120 × 120, offset (60, 0) |
| `xMidYMid slice` | max(240/100, 120/100) = 2.4 | Drawing bounds 240 × 240, offset (0, −60) |
| `none` | x = 2.4, y = 1.2 | Drawing bounds 240 × 120, offset (0, 0) |

The bounds refer to the transformed viewBox, not the circle's own painted bounds. Actual visible overflow also depends on viewport clipping and applicable CSS. See [SVG 2: viewBox and preserveAspectRatio](https://www.w3.org/TR/SVG/coords.html).

<details>
<summary>Under the surface: why the offset matters</summary>

A viewBox does not have to start at (0, 0). A nonzero minimum coordinate changes the translation needed to map the drawing into the viewport. Alignment adds the offset required to position the scaled rectangle in the available space. If you are implementing an SVG renderer, use the full normative transform algorithm rather than this simplified zero-origin case.

</details>

## Workshop

Change the dimensions to `width="120" height="240"`. Before opening the image, predict the scale and the location of the unused space for `meet`. Then compare with `slice` and `none`.

<details>
<summary>Check your prediction</summary>

The scale factors are 1.2 horizontally and 2.4 vertically. With meet the viewBox still occupies 120 × 120 pixels, but this time 60 pixels remain at the top and at the bottom. With slice the viewBox is 240 × 240, so it extends 60 pixels to either side. With none the scale differs on the two axes. The important change is the orientation of the spare space or cropping.

</details>

---

**Further reading:** [W3C SVG 2 — Coordinate Systems, Transformations and Units](https://www.w3.org/TR/SVG/coords.html). For the source inspiration behind this chapter, consult [the source shelf](../skills/human-first-technical-markdown/references/corpus-study.md), especially the coordinate examples in *SVG Essentials*, the DK conceptual figures and the progressive examples of Sams.

*Figure 1 is an original conceptual illustration, not a browser screenshot. Its fit geometry is calculated for a 2:1 viewport.*
