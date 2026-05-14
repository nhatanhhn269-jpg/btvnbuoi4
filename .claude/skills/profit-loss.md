---
name: profit-loss
description: Compare current portfolio value against its value on a specific past date to calculate profit/loss per currency and total P&L in both amount and percentage.
agent: portfolio-agent
---

## Usage

```bash
python3 /Users/nguyenthinhatanh/claude-skills/portfolio/profit_loss.py \
  --holdings "1000 EUR 50000 JPY 800 GBP" \
  --base USD \
  --date 2025-01-01

python3 /Users/nguyenthinhatanh/claude-skills/portfolio/profit_loss.py \
  --holdings "500 AUD 2000 SGD" \
  --base USD \
  --date 2025-03-01
```

## Output

- Past value vs current value for each currency
- Profit/loss per currency (amount + percentage)
- Total portfolio profit/loss
- Which currency performed best/worst

Saves to: `portfolio/output/profit_loss.json`
