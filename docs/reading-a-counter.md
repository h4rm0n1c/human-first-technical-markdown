# Reading a counter

*Workshop 01 · A small lesson in telemetry*

[Home](../README.md) · [Try the example](#try-it) · [Under the hood](#under-the-hood) · [Reference](#reference) · [Workshop](#workshop)

Your network monitor says it has transferred 1,600 bytes. Is that fast or slow?

You can't tell. That number is a running total, not a speed. What you need is a second measurement and the time between the two.

![Two readings of a byte counter: 1000 bytes at t=0 and 1600 bytes at t=2 seconds. Their difference is 600 bytes, divided by two seconds, giving 300 bytes per second.](../assets/counter-rate.svg)

*Figure 1. The number on a cumulative counter is not the rate. The change between readings is.*

## Try it

The companion program uses four fixed inputs, so you can experiment without a network connection or special hardware. From this repository's root, with Python 3 installed:

```sh
python3 examples/counter_rate.py
```

**Output** (verified with the companion program):

```text
normal           300 B/s
idle             0 B/s
reset or wrap    unknown
no elapsed time  unknown
```

The first row means that 600 bytes arrived over two seconds. The second means the counter did not move, even though time advanced. In the third and fourth cases there is not enough trustworthy information to report a rate.

> [!TIP]
> An idle interface and an unavailable measurement are different states. A graph that plots both as zero can hide a collector failure.

## Under the hood

The entire calculation is small enough to read in one sitting. Here is the function from [the companion file](../examples/counter_rate.py).

```python
def rate(before, after, seconds):
    if seconds <= 0 or after < before:
        return None
    return (after - before) / seconds
```

Subtracting the earlier reading removes the traffic accumulated before our observation began. Dividing by elapsed time converts that interval's byte count into bytes per second.

The guard is just as important as the arithmetic. A device may reset its counter; a bounded counter can wrap around. With only these two samples and no reliable counter-width or reset information, the example cannot tell which occurred. It refuses to turn a decrease into a plausible-looking measurement. If time did not advance, the denominator is also unusable.

<details>
<summary>Under the microscope: what if the counter wraps?</summary>

A known modulo-N counter can be unwrapped if at most one wrap occurred between the samples and you can rule out a reset. Without those guarantees, a corrected-looking number may still be false. This little program deliberately leaves that policy to a real collector. A production implementation also needs a monotonic clock, well-defined sampling boundaries, counter identity and a policy for missing samples and resets.

</details>

## Reference

| Input | Meaning |
| --- | --- |
| `before`, `after` | Nonnegative cumulative byte counts for the same counter |
| `seconds` | Elapsed seconds between the observations |
| Return value | Bytes per second as a float, or `None` if the counter decreased or elapsed time is nonpositive |

This example assumes valid finite numeric inputs and consistent counter identity. It is not a complete production telemetry library.

## Workshop

Change the first case in the companion program from 1,600 to 2,000 bytes. Before running it again, predict the new result. The program's assertions still check the original fixed cases.

<details>
<summary>Check your answer</summary>

The change is now 1,000 bytes over two seconds, so the first row prints 500 B/s. The distinction between total, change and rate is the transferable idea.

</details>

---

**Why this lesson is here.** It demonstrates the publication method on a real, tiny runnable example: a meaningful opening question, a diagram that explains the calculation, a listing and measured output, a misconception, an optional advanced route, an exact reference and an exercise. The figure is conceptual; the numbers are synthetic test inputs, not measurements from a live network.
