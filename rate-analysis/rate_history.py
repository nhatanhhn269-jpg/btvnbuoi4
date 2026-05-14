#!/usr/bin/env python3
import argparse
import json
import os
import sys
import requests
from datetime import datetime, timedelta

BASE_URL = "https://api.frankfurter.dev/v1"


def get_rate_history(from_currency, to_currency, start_date, end_date):
    params = {"from": from_currency, "to": to_currency}
    response = requests.get(f"{BASE_URL}/{start_date}..{end_date}", params=params)
    response.raise_for_status()
    return response.json()


def analyze(rates_dict, to_currency):
    values = [(date, r[to_currency]) for date, r in sorted(rates_dict.items())]
    if not values:
        print("Không có dữ liệu tỷ giá.")
        sys.exit(1)

    dates, nums = zip(*values)
    best_date = dates[nums.index(min(nums))]
    worst_date = dates[nums.index(max(nums))]
    change_pct = ((nums[-1] - nums[0]) / nums[0]) * 100

    return {
        "min_rate": min(nums),
        "max_rate": max(nums),
        "avg_rate": sum(nums) / len(nums),
        "best_date_to_buy": best_date,
        "worst_date_to_buy": worst_date,
        "trend": "tăng" if nums[-1] > nums[0] else "giảm",
        "change_pct": round(change_pct, 4),
        "first_rate": nums[0],
        "last_rate": nums[-1],
    }


def save_output(data):
    output_dir = os.path.join(os.path.dirname(__file__), "output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "rate_history.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"\nKết quả đã lưu tại: {path}")


def main():
    parser = argparse.ArgumentParser(description="Lấy lịch sử tỷ giá từ Frankfurter API")
    parser.add_argument("--from", dest="from_currency", default="USD")
    parser.add_argument("--to", dest="to_currency", default="EUR")
    parser.add_argument("--start", help="Ngày bắt đầu (YYYY-MM-DD)")
    parser.add_argument("--end", help="Ngày kết thúc (YYYY-MM-DD), mặc định hôm nay")
    parser.add_argument("--days", type=int, help="Số ngày gần nhất (thay cho --start/--end)")
    args = parser.parse_args()

    if not args.days and not args.start:
        parser.error("Cần --days hoặc --start")

    from_c = args.from_currency.upper()
    to_c = args.to_currency.upper()
    end_date = args.end or datetime.now().strftime("%Y-%m-%d")

    if args.days:
        start_date = (datetime.now() - timedelta(days=args.days)).strftime("%Y-%m-%d")
    else:
        start_date = args.start

    print(f"Đang lấy lịch sử tỷ giá {from_c} → {to_c} ({start_date} → {end_date})...\n")
    data = get_rate_history(from_c, to_c, start_date, end_date)
    stats = analyze(data["rates"], to_c)

    flat_rates = {date: r[to_c] for date, r in sorted(data["rates"].items())}

    print(f"  Kỳ phân tích:     {start_date} → {end_date} ({len(flat_rates)} ngày giao dịch)")
    print(f"  Tỷ giá đầu kỳ:   {stats['first_rate']:.4f}")
    print(f"  Tỷ giá cuối kỳ:  {stats['last_rate']:.4f}")
    print(f"  Thấp nhất:        {stats['min_rate']:.4f}  (ngày {stats['best_date_to_buy']})")
    print(f"  Cao nhất:         {stats['max_rate']:.4f}  (ngày {stats['worst_date_to_buy']})")
    print(f"  Trung bình:       {stats['avg_rate']:.4f}")
    print(f"  Xu hướng:         {stats['trend']} ({stats['change_pct']:+.2f}%)")
    print(f"\n  Thời điểm đổi {from_c}→{to_c} tốt nhất: {stats['best_date_to_buy']} (tỷ giá {stats['min_rate']:.4f})")

    save_output({
        "type": "rate_history",
        "from": from_c,
        "to": to_c,
        "start_date": start_date,
        "end_date": end_date,
        "rates": flat_rates,
        "analysis": stats,
        "fetched_at": datetime.now().isoformat(),
    })


if __name__ == "__main__":
    main()
