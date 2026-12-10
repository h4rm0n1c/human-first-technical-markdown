# Reading a counter

<p><sub>WORKSHOP 02 &nbsp; / &nbsp; TELEMETRY</sub></p>

[← Reading room](../README.md#reading-room) · [Try it](#try-it) · [Mechanism](#mechanism) · [Reference](#reference)

A network monitor reports 1,600 bytes. Is it busy? That depends on how long it took to accumulate the bytes. A counter measures a total; a second reading at a known interval measures the average change per unit of time.

![Two counter observations, 1,000 and 1,600 bytes, separated by two seconds.](../assets/counter-rate.svg)

*Figure 1. The average rate is the slope between the two points. Their connecting line does not establish the path the counter took between observations.*

## Try it

The [companion program](../examples/counter_rate.py) uses four synthetic input pairs. It requires Python 3. From the repository root:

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

Zero in the idle case is a valid result. Unknown means the input does not establish a rate. That distinction matters to anyone diagnosing a monitoring system.

## Mechanism

```python
def rate(before, after, seconds):
    if seconds <= 0 or after < before:
        return None
    return (after - before) / seconds
```

Subtracting the previous value removes all traffic that arrived before the measurement interval. Dividing by the elapsed time gives its average rate. If time did not advance, there is no usable denominator. If the counter decreases, it may have reset or wrapped; without further evidence, a corrected-looking number can still be wrong. This small program leaves the policy to a real collector.

> [!TIP]
> Plotting an unavailable measurement as zero makes a collector failure look like an idle interface.

## Reference

| Input or result | Contract |
| --- | --- |
| `before`, `after` | Nonnegative cumulative byte counts of the same counter |
| `seconds` | Elapsed seconds between samples |
| Return value | Average bytes per second as a float; `None` on decrease or nonpositive elapsed time |

The example assumes finite numeric inputs and consistent counter identity. Production code also needs a monotonic clock, defined sampling boundaries and explicit missing-data/reset/wrap policies.

<details>
<summary><strong>Under the microscope: modulo counters</strong></summary>

A known modulo-N counter can be unwrapped if resets are excluded and fewer than N counts can occur between samples. Without this bound even a nondecreasing pair may conceal wraps. The example makes no such assumption.

</details>

## Experiment

Change the first case's second observation from 1,600 to 2,000. Predict the result, then run the program. Its assertions still check the original fixed cases.

<details>
<summary>Check your prediction</summary>

The average is now 1,000 bytes / 2 seconds = 500 B/s. You have changed the observation, not the mechanism.

</details>

All numbers are synthetic. Neither the chart nor the program demonstrates actual network performance.

<p align="center"><sub><a href="the-drawing-and-the-window.md">← PREVIOUS / SVG</a> · <a href="../README.md#reading-room">READING ROOM</a></sub></p>
