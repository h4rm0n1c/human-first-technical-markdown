<p align="center"><img src="../assets/icon-discovery.svg" width="25" alt=""><br>
<sub>WORKSHOP 02 &nbsp; / &nbsp; TELEMETRY</sub></p>

<h1 align="center">Reading a counter</h1>

<p align="center"><a href="#try-it">Try it</a> · <a href="#the-mechanism">Mechanism</a> · <a href="#reference">Reference</a> · <a href="#experiment">Experiment</a><br>
<sub>Companion file · <a href="../examples/counter_rate.py">counter_rate.py</a></sub></p>

Your monitor says an interface transferred 1,600 bytes. Is the interface busy? A running total cannot answer that. Observe the same counter twice and measure the interval. Now you can find its average rate.

![Counter readings of 1,000 and 1,600 bytes over two seconds.](../assets/counter-rate.svg)

**Figure 2.1** · *The line between the observations represents average change, not a measurement of the path between them.*

## Try it

The [companion program](../examples/counter_rate.py) needs Python 3 and uses four synthetic cases. From the repository root:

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

The idle value is a valid zero. Unknown means the observations do not establish a usable rate.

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

## Reference

| Input or result | Meaning |
| --- | --- |
| `before`, `after` | Nonnegative cumulative byte counts for the same counter |
| `seconds` | Elapsed seconds |
| Return | Average bytes per second as a float, or `None` for decrease or nonpositive interval |

This example assumes finite numeric inputs and consistent counter identity. Production code also needs monotonic timing, defined sampling boundaries, missing-data handling and reset/wrap policies.

<details>
<summary><strong>Under the microscope: wrapping counters</strong></summary>

A known modulo-N counter can be unwrapped if resets are ruled out and fewer than N counts could occur between the observations. Otherwise even a nondecreasing pair can hide wraps. The example makes no such guarantee.

</details>

## Experiment

Change the first case's second observation from 1,600 to 2,000 bytes. Predict the result and run the program. The assertions still test the original fixed values.

<details>
<summary>Check your prediction</summary>

The increment is 1,000 bytes in two seconds, or 500 B/s on average.

</details>

The figure and program use synthetic values, not measurements of actual network performance.

<p align="center"><img src="../assets/colophon.svg" width="400" alt=""></p>

<p align="center"><a href="the-drawing-and-the-window.md">← SVG</a> · <a href="../README.md#reading-room">Reading room</a> · <a href="../skills/human-first-technical-markdown/references/publishing.md">Field guide →</a></p>
