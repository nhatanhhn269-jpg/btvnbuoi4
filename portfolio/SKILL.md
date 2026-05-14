# Portfolio Skill

Quản lý và phân tích hiệu suất danh mục đa tiền tệ sử dụng Frankfurter API.

## Scripts

### portfolio_tracker.py — Theo dõi danh mục hiện tại

```bash
python3 portfolio_tracker.py --holdings "1000 EUR 50000 JPY 800 GBP" --base USD
python3 portfolio_tracker.py --holdings "500 AUD 2000 SGD 300 CHF" --base EUR
```

Output: giá trị từng đồng tiền quy về base, tổng danh mục, % tỷ trọng

### profit_loss.py — Tính lãi/lỗ so với quá khứ

```bash
python3 profit_loss.py --holdings "1000 EUR 50000 JPY 800 GBP" --base USD --date 2025-01-01
python3 profit_loss.py --holdings "500 AUD 2000 SGD" --base USD --date 2025-03-01
```

Output: so sánh giá trị cũ vs hiện tại, lãi/lỗ từng đồng, đồng tốt nhất/tệ nhất

## Holdings Format

Nhập từng cặp `SỐ_TIỀN MÃ_TIỀN` cách nhau bằng dấu cách:
```
"1000 EUR 50000 JPY 800 GBP"
```

## Output

Kết quả lưu tại `output/portfolio.json` và `output/profit_loss.json`

## API

- Base URL: `https://api.frankfurter.dev/v1`
- Không cần API key
