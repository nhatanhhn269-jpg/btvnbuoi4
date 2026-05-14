---
name: trend-analyzer
description: Analyze exchange rate trends with 7-day and 30-day moving averages, volatility scoring, and buy/sell/wait recommendations based on recent market movement.
agent: rate-analysis-agent
---

## Usage

```bash
python3 /Users/nguyenthinhatanh/claude-skills/rate-analysis/trend_analyzer.py --from USD --to EUR --days 30
python3 /Users/nguyenthinhatanh/claude-skills/rate-analysis/trend_analyzer.py --from GBP --to JPY --days 90
python3 /Users/nguyenthinhatanh/claude-skills/rate-analysis/trend_analyzer.py --from USD --to AUD --days 60
```

## Output

- 7-day moving average
- 30-day moving average (if enough data)
- Volatility score (low/medium/high)
- Current rate vs moving average (above/below)
- Recommendation: BUY NOW / WAIT / SELL

Saves to: `rate-analysis/output/trend_analysis.json`
