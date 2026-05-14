---
name: portfolio-tracker
description: Calculate the current total value of a multi-currency portfolio converted to a chosen base currency. Shows per-currency breakdown and percentage weight of each holding.
agent: portfolio-agent
---

## Usage

```bash
# Holdings format: "AMOUNT CURRENCY" pairs, space-separated
python3 /Users/nguyenthinhatanh/claude-skills/portfolio/portfolio_tracker.py \
  --holdings "1000 EUR 50000 JPY 800 GBP" \
  --base USD

python3 /Users/nguyenthinhatanh/claude-skills/portfolio/portfolio_tracker.py \
  --holdings "500 AUD 2000 SGD 300 CHF" \
  --base EUR
```

## Output

- Current rate for each currency pair
- Value of each holding in base currency
- Total portfolio value
- Percentage weight of each currency

Saves to: `portfolio/output/portfolio.json`
