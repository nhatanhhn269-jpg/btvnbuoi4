# Rate Analysis Skill

Phân tích lịch sử và xu hướng tỷ giá hối đoái sử dụng Frankfurter API.

## Scripts

### rate_history.py — Lịch sử tỷ giá

```bash
# Theo khoảng ngày
python3 rate_history.py --from USD --to EUR --start 2025-01-01 --end 2025-03-01

# Theo số ngày gần nhất
python3 rate_history.py --from USD --to EUR --days 30
python3 rate_history.py --from GBP --to JPY --days 90
```

Output: min/max/avg rate, best date to buy, trend direction + % change

### trend_analyzer.py — Phân tích xu hướng

```bash
python3 trend_analyzer.py --from USD --to EUR --days 30
python3 trend_analyzer.py --from GBP --to JPY --days 60
```

Output: MA7, MA30, volatility score, khuyến nghị MUA NGAY / CHỜ THÊM / CÓ THỂ MUA

## Output

Kết quả lưu tại `output/rate_history.json` và `output/trend_analysis.json`

## API

- Base URL: `https://api.frankfurter.dev/v1`
- Endpoint lịch sử: `/{start}..{end}?from=USD&to=EUR`
- Không cần API key
