<p align="center"><img src="../assets/icon-discovery.svg" width="25" alt=""><br>
<sub>WORKSHOP 02 &nbsp; / &nbsp; TELEMETRY</sub></p>

<h1 align="center">Reading a counter</h1>

<p align="center"><a href="#try-it">Try it</a> · <a href="#the-mechanism">Mechanism</a> · <a href="#reference">Reference</a> · <a href="#experiment">Experiment</a><br>
<sub>Companion file · <a href="../examples/counter_rate.py">counter_rate.py</a></sub></p>

Your monitor says an interface transferred 1,600 bytes. Is the interface busy? A running total cannot answer that. Suppose the same byte counter read 1,000 two seconds ago. If it counted continuously without resetting or wrapping, the difference is 600 bytes. Divide by two seconds and you get **300 B/s on average**.

Was anything moving during the last second?

![Counter readings of 1,000 and 1,600 bytes over two seconds.](../assets/counter-rate.svg)

**Figure 2.1** · *The line between the observations represents average change, not a measurement of the path between them.*

<details>
<summary>Take a sample at one second. Compare two possible histories.</summary>

<p align="center">
  <img src="../skills/human-first-technical-markdown/assets/even.svg" width="344" alt="A. Counter readings 1000, 1300 and 1600 bytes.">
  <img src="../skills/human-first-technical-markdown/assets/burst.svg" width="344" alt="B. Counter readings 1000, 1600 and 1600 bytes.">
</p>

| Bytes on the counter | Start | After 1 s | After 2 s |
| --- | ---: | ---: | ---: |
| Steady increments | 1,000 | 1,300 | 1,600 |
| Early burst | 1,000 | 1,600 | 1,600 |

The last second gives you 300 B/s in the first case and zero in the second. Even that extra reading leaves the timing *within* each second a mystery.

</details>

## Try it

The [companion program](../examples/counter_rate.py) runs four synthetic cases. It requires Python 3.6 or later for f-strings. Run it from the repository root.

```sh
python3 examples/counter_rate.py
```

Expected output:

```text
normal           300 B/s
idle             0 B/s
reset or wrap    unknown
no elapsed time  unknown
```

The idle case has two equal readings over a positive interval. Under our assumptions, zero is a measurement. The last two rows say `unknown` because the program cannot justify a number.

If Python reports that it cannot open the file, check that your working directory contains `examples/`. If it points to a syntax error on an f-string, check `python3 --version`.

## The mechanism

```python
def rate(before, after, seconds):
    if seconds <= 0 or after < before:
        return None
    return (after - before) / seconds
```

Subtract the earlier total to isolate the increment in the interval; divide by elapsed time to get its average rate. A nonpositive interval gives no valid denominator. A decreasing count may indicate a reset or wrap. The example deliberately refuses to guess which occurred.

> [!TIP]
> Treating missing or invalid data as zero can make a collection failure appear to be an idle device.

[See what happens when a graph turns unknown into zero](../skills/human-first-technical-markdown/references/review.md#a-review-that-changes-the-page).

## Reference

| Input or result | Meaning |
| --- | --- |
| `before`, `after` | Nonnegative cumulative byte counts for the same counter |
| `seconds` | Elapsed seconds |
| Return | Average bytes per second as a float, or `None` for decrease or nonpositive interval |

This example assumes finite numeric inputs and consistent counter identity. Production code also needs monotonic timing, defined sampling boundaries, missing-data handling and reset/wrap policies.

<details>
<summary><strong>Under the microscope: wrapping counters</strong></summary>

A known modulo-N counter can be unwrapped if resets are ruled out and fewer than N counts could occur between the observations. Otherwise even a nondecreasing pair can hide wraps. Try an 8-bit counter that cycles from 255 to 0. Readings of 250 and 4 are ten increments apart if there was no reset and fewer than 256 increments were possible. Allow another full turn and 266 increments fit just as well. The example has no bound on the increment and returns `None` for this decrease.

</details>

## Experiment

Keep both readings fixed and double the interval. Then restore the original interval and raise the final reading to 2,000. Predict both answers before running this from the repository root in a POSIX shell.

```sh
python3 - <<'PYTHON'
from examples.counter_rate import rate
print(rate(1000, 1600, 4))
print(rate(1000, 2000, 2))
PYTHON
```

<details>
<summary>Check your prediction</summary>

The program prints `150.0` and `500.0`. Spreading the same 600 bytes over four seconds halves the slope. In the second case the increment grows to 1,000 bytes in two seconds.

</details>

The figure and program use synthetic values, not measurements of actual network performance.

<p align="center"><img src="../assets/colophon.svg" width="400" alt=""></p>

<p align="center"><a href="the-drawing-and-the-window.md">← SVG</a> · <a href="../README.md#reading-room">Reading room</a> · <a href="../skills/human-first-technical-markdown/references/publishing.md">Field guide →</a></p>
