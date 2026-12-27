# Practice rounding tenths to even

Given an integer from 0 to 65,535 that represents a measurement in tenths, return the nearest whole number.
When the measurement is exactly halfway between two integers, choose the even one.
For example, 25 represents 2.5 and rounds to 2, while 35 represents 3.5 and rounds to 4.
Use integer arithmetic.

| Input in tenths | Expected whole number | Why |
| ---: | ---: | --- |
| 25 | 2 | The lower neighbor is even. |
| 35 | 4 | The upper neighbor is even. |
| 20 | 2 | The measurement is already whole. |
| 24 | 2 | It is just below the tie at 2.5. |
| 26 | 3 | It is just above the tie at 2.5. |
| 65,535 | 6,554 | At 6,553.5, the upper neighbor is even. |

Run the [Python oracle](examples/tenths_ties_to_even.py) from the repository root.

```sh
python -B docs/examples/tenths_ties_to_even.py
```

It checks the examples and compares all 65,536 inputs against a second calculation based on the quotient and remainder.
Rounding every half upward would incorrectly return 3 for input 25.
These practice inputs are synthetic and are outside the scored catalog.
