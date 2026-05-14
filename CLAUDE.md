# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

Personal workspace chứa các Claude Code Skills và Sub-Agents — mỗi skill là một thư mục độc lập với file `SKILL.md` mô tả và script thực thi.

## Sub-Agents

Định nghĩa agent trong `.claude/agents/`. Claude sẽ tự động spawn agent phù hợp khi nhận nhiệm vụ lớn.

### rate-analysis-agent

Phân tích lịch sử và xu hướng tỷ giá hối đoái.

**Triggers:** "phân tích tỷ giá", "lịch sử tỷ giá", "khi nào nên đổi tiền", "xu hướng", "tỷ giá N ngày qua"

**Skills:**
- `rate-history` — lấy tỷ giá theo khoảng ngày hoặc số ngày gần nhất, tính min/max/avg/trend
- `trend-analyzer` — MA7, MA30, volatility score, khuyến nghị MUA/CHỜ/CÓ THỂ MUA

```bash
python3 rate-analysis/rate_history.py --from USD --to EUR --days 30
python3 rate-analysis/trend_analyzer.py --from USD --to EUR --days 90
```

### portfolio-agent

Theo dõi và phân tích hiệu suất danh mục đa tiền tệ.

**Triggers:** "danh mục đầu tư", "tổng giá trị", "lãi lỗ", "portfolio", "tôi đang giữ", "so với tháng trước"

**Skills:**
- `portfolio-tracker` — tính tổng giá trị danh mục quy về 1 đồng tiền gốc, breakdown từng loại
- `profit-loss` — so sánh giá trị hiện tại vs quá khứ, tính lãi/lỗ từng đồng và tổng

```bash
python3 portfolio/portfolio_tracker.py --holdings "1000 EUR 50000 JPY 800 GBP" --base USD
python3 portfolio/profit_loss.py --holdings "1000 EUR 50000 JPY 800 GBP" --base USD --date 2025-01-01
```

## Running Skills

```bash
# Cài dependency (chạy lần đầu)
pip3 install -r currency-exchange/requirements.txt

# currency-exchange — Flag mode
python3 currency-exchange/currency.py --from USD --to EUR --amount 100
python3 currency-exchange/currency.py --from USD --to JPY --date 2025-01-01
python3 currency-exchange/currency.py --list

# currency-exchange — Natural language mode
python3 currency-exchange/currency.py 100 usd to eur
python3 currency-exchange/currency.py 500 gbp jpy 2025-06-01
```

## Architecture

### currency-exchange skill

`currency.py` có hai chế độ nhận input:
- **Flag mode** (`--from`, `--to`, `--amount`, `--date`, `--list`): dùng argparse
- **Natural language mode**: nếu argv[1] không bắt đầu bằng `--`, toàn bộ args được parse bằng `parse_natural_language()` dùng regex để trích xuất số tiền, ngày, và mã tiền tệ

Mọi kết quả đều được lưu vào `currency-exchange/output/result.json` (ghi đè mỗi lần chạy).

### rate-analysis skill

Hai scripts độc lập dùng chung Frankfurter API:
- `rate_history.py` — fetch + phân tích cơ bản (min/max/avg/trend)
- `trend_analyzer.py` — MA7, MA30, volatility, recommendation engine

Output lưu tại `rate-analysis/output/`.

### portfolio skill

- `portfolio_tracker.py` — parse holdings dạng `"1000 EUR 50000 JPY"`, fetch rates, tính tổng
- `profit_loss.py` — so sánh rates hiện tại vs ngày quá khứ, tính P&L từng đồng

Output lưu tại `portfolio/output/`.

### API

- **Base URL:** `https://api.frankfurter.dev/v1` (lưu ý: không phải `frankfurter.app`)
- Không cần API key
- Chỉ hỗ trợ ~30 đồng tiền chính từ ECB — không có VND, NGN, và nhiều đồng tiền châu Á/Phi khác
- Supported: AUD, BRL, CAD, CHF, CNY, CZK, DKK, EUR, GBP, HKD, HUF, IDR, ILS, INR, ISK, JPY, KRW, MXN, MYR, NOK, NZD, PHP, PLN, RON, SEK, SGD, THB, TRY, USD, ZAR

## Adding New Skills

Mỗi skill mới cần:
1. Thư mục riêng: `<skill-name>/`
2. `SKILL.md` mô tả skill, cách chạy, và API/platform kết nối
3. Script thực thi và `requirements.txt` (nếu có dependencies)
4. Thư mục `output/` để lưu kết quả

Nếu skill gắn với agent: thêm entry vào `.claude/agents/<agent-name>.md` và `.claude/skills/<skill-name>.md`.
