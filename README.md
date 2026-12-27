# Stock Allocation Calculator

A simple Python command-line tool I built to make recurring investing easier. When I had a job, I set aside part of each paycheck to invest in several stocks. This calculator helped me split that amount according to my chosen percentages.

## Run locally

You need Python 3. No extra packages are required.

```bash
python3 stockallocation.py
```

Enter the total amount you want to invest, then enter each stock ticker and its allocation percentage. Type `done` when you have finished. The percentages must add up to 100%.

For example, investing $1,000 with AAPL at 60% and MSFT at 40% gives

```text
AAPL: $600.00
MSFT: $400.00
```

The calculator only estimates dollar allocations. It does not place trades or retrieve stock prices.
