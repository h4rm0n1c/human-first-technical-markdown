# Reading a counter

*Workshop 02 · A small lesson in telemetry*

[Reading room](../README.md#the-reading-room) · [Try it](#try-it) · [Why it works](#why-it-works) · [Reference](#reference)

A network monitor reports 1,600 bytes. That might be a busy interface, a quiet one, or a machine whose collector stopped reporting several minutes ago. A cumulative counter measures a total, not speed. To learn how quickly the total is changing, take a second reading and measure the time between them.

![Two counter observations at zero and two seconds, with a rise of 600 bytes and an interval of two seconds.](../assets/counter-rate.svg)

*Figure 1. The slope of the line joining the observations measures average change per unit of time; it does not establish the path between them.*

## Try it

The [companion program](../examples/counter_rate.py) contains four synthetic cases. It needs only Python 3. From the repository root:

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

The first observation pair indicates traffic. The second shows an idle counter. The last two do not provide enough trustworthy information to calculate a rate.

## Why it works

The complete function is small:

```python
def rate(before, after, seconds):
    if seconds <= 0 or after < before:
        return None
    return (after - before) / seconds
```

Subtracting removes the bytes accumulated before the measurement interval began. Dividing by elapsed seconds turns the interval's count into its average rate. That is why idle and unknown must be different outcomes: zero is a valid measurement, whereas an invalid interval is not a measurement at all.

A device may reset, or a fixed-width counter may wrap. Either can make the second reading smaller. Without the counter's width and independent evidence about resets and the number of wraps, the two readings cannot disambiguate those cases. This function declines to invent an answer.

> [!TIP]
> A graph that plots a missing or invalid measurement as zero can conceal an observation failure.

## Reference

| Input or result | Contract |
| --- | --- |
| `before`, `after` | Nonnegative cumulative byte counts for the same counter |
| `seconds` | Elapsed seconds between observations |
| Return value | Bytes per second as a float, or `None` for a decreasing counter or nonpositive interval |

Inputs are assumed finite and numeric, with consistent counter identity. A production collector must also define a monotonic clock, sampling boundaries, missing-data policy and reset/wrap semantics.

<details>
<summary>Under the microscope: modulo counters</summary>

A known modulo-N counter can be unwrapped if you can rule out resets and guarantee that fewer than N counts occurred during the interval. Without that bound, even a nondecreasing pair can hide one or more wraps. This introductory function deliberately does not implement that policy.

</details>

## Experiment

Change the first case from 1,600 to 2,000 bytes. Predict the output before running the file again. The assertions still check the original fixed cases.

<details>
<summary>Check your prediction</summary>

The difference is 1,000 bytes over two seconds, so the first row becomes 500 B/s. The transferable principle is the distinction between accumulated total, change and rate.

</details>

The figure and program use synthetic measurements; neither is evidence of live network performance.
