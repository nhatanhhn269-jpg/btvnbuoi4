---
name: rate-history
description: Fetch historical exchange rates for a currency pair over a date range or number of days. Returns daily rates with min/max/avg analysis and trend direction.
agent: rate-analysis-agent
---

## Usage

```bash
# Date range
python3 /Users/nguyenthinhatanh/claude-skills/rate-analysis/rate_history.py --from USD --to EUR --start 2025-01-01 --end 2025-02-01

# Last N days
python3 /Users/nguyenthinhatanh/claude-skills/rate-analysis/rate_history.py --from USD --to EUR --days 30
python3 /Users/nguyenthinhatanh/claude-skills/rate-analysis/rate_history.py --from GBP --to JPY --days 90
```

## Output

- Daily rate for each trading day in the range
- Minimum rate + date
- Maximum rate + date
- Average rate
- Trend direction (tăng/giảm) + percentage change
- Best date to buy (lowest rate)

Saves to: `rate-analysis/output/rate_history.json`
