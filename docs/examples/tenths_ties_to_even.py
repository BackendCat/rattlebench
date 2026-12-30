"""Check the public ties-to-even exercise over all unsigned 16-bit inputs."""

EXAMPLES = ((25, 2), (35, 4), (20, 2), (24, 2), (26, 3), (65535, 6554))


def round_tenths_to_even(value: int) -> int:
    """Round nonnegative tenths without converting to floating point."""
    half_up = (value + 5) // 10
    # A remainder of 5 modulo 20 is a tie with an even lower neighbor.
    return half_up - int(value % 20 == 5)


def check_oracle() -> None:
    for value, expected in EXAMPLES:
        actual = round_tenths_to_even(value)
        if actual != expected:
            raise AssertionError(f"{value}: expected {expected}, got {actual}")

    for value in range(65536):
        lower, remainder = divmod(value, 10)
        if remainder < 5:
            expected = lower
        elif remainder > 5:
            expected = lower + 1
        else:
            expected = lower if lower % 2 == 0 else lower + 1
        actual = round_tenths_to_even(value)
        if actual != expected:
            raise AssertionError(f"{value}: expected {expected}, got {actual}")

    print("Checked 6 examples and all 65,536 inputs.")


if __name__ == "__main__":
    check_oracle()
