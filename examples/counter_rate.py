"""Calculate average rates from fixed synthetic observations."""

def rate(before, after, seconds):
    if seconds <= 0 or after < before:
        return None
    return (after - before) / seconds


if __name__ == "__main__":
    cases = (
        ("normal", 1000, 1600, 2),
        ("idle", 1600, 1600, 2),
        ("reset or wrap", 1600, 100, 2),
        ("no elapsed time", 100, 200, 0),
    )
    for label, before, after, seconds in cases:
        value = rate(before, after, seconds)
        display = "unknown" if value is None else f"{value:g} B/s"
        print(f"{label:16} {display}")
    assert rate(1000, 1600, 2) == 300
    assert rate(1600, 1600, 2) == 0
    assert rate(1600, 100, 2) is None
    assert rate(100, 200, 0) is None
