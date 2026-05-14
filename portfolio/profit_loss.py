#!/usr/bin/env python3
import argparse
import json
import os
import re
import sys
import requests
from datetime import datetime

BASE_URL = "https://api.frankfurter.dev/v1"


def parse_holdings(holdings_str):
    tokens = holdings_str.upper().split()
    holdings = []
    i = 0
    while i < len(tokens) - 1:
        try:
            amount = float(tokens[i].replace(",", ""))
            currency = tokens[i + 1]
            if re.match(r"^[A-Z]{3}$", currency):
                holdings.append((amount, currency))
                i += 2
                continue
        except ValueError:
            pass
        i += 1
    if not holdings:
        print("Không parse được holdings. Format: '1000 EUR 50000 JPY 800 GBP'")
        sys.exit(1)
    return holdings


def get_rate(from_currency, to_currency, date=None):
    params = {"from": from_currency, "to": to_currency}
    endpoint = f"{BASE_URL}/{date}" if date else f"{BASE_URL}/latest"
    response = requests.get(endpoint, params=params)
    response.raise_for_status()
    data = response.json()
    return data["rates"][to_currency], data["date"]


def main():
    parser = argparse.ArgumentParser(description="Tính lãi/lỗ danh mục so với ngày quá khứ")
    parser.add_argument("--holdings", required=True, help="VD: '1000 EUR 50000 JPY 800 GBP'")
    parser.add_argument("--base", default="USD", help="Đồng tiền quy đổi (mặc định: USD)")
    parser.add_argument("--date", required=True, help="Ngày so sánh quá khứ (YYYY-MM-DD)")
    args = parser.parse_args()

    base = args.base.upper()
    compare_date = args.date
    holdings = parse_holdings(args.holdings)

    print(f"Đang so sánh danh mục: hiện tại vs ngày {compare_date} (quy về {base})...\n")

    results = []
    total_now = 0.0
    total_past = 0.0

    for amount, currency in holdings:
        if currency == base:
            rate_now, date_now = 1.0, "today"
            rate_past, date_past = 1.0, compare_date
        else:
            rate_now, date_now = get_rate(currency, base)
            rate_past, date_past = get_rate(currency, base, compare_date)

        value_now = amount * rate_now
        value_past = amount * rate_past
        pl = value_now - value_past
        pl_pct = ((value_now - value_past) / value_past) * 100 if value_past else 0

        total_now += value_now
        total_past += value_past

        results.append({
            "currency": currency,
            "amount": amount,
            "rate_past": rate_past,
            "rate_now": rate_now,
            "value_past": round(value_past, 2),
            "value_now": round(value_now, 2),
            "profit_loss": round(pl, 2),
            "profit_loss_pct": round(pl_pct, 4),
        })

        sign = "+" if pl >= 0 else ""
        print(f"  {amount:>10,.0f} {currency}: {value_past:>10,.2f} → {value_now:>10,.2f} {base}  ({sign}{pl:,.2f}, {sign}{pl_pct:.2f}%)")

    total_pl = total_now - total_past
    total_pl_pct = ((total_now - total_past) / total_past) * 100 if total_past else 0
    sign = "+" if total_pl >= 0 else ""

    print(f"\n  {'TỔNG':<14}: {total_past:>10,.2f} → {total_now:>10,.2f} {base}")
    print(f"  Lãi/Lỗ tổng: {sign}{total_pl:,.2f} {base} ({sign}{total_pl_pct:.2f}%)")

    best = max(results, key=lambda x: x["profit_loss_pct"])
    worst = min(results, key=lambda x: x["profit_loss_pct"])
    print(f"\n  Tốt nhất:  {best['currency']} ({'+' if best['profit_loss_pct'] >= 0 else ''}{best['profit_loss_pct']:.2f}%)")
    print(f"  Tệ nhất:   {worst['currency']} ({'+' if worst['profit_loss_pct'] >= 0 else ''}{worst['profit_loss_pct']:.2f}%)")

    output = {
        "type": "profit_loss",
        "base_currency": base,
        "compare_date": compare_date,
        "holdings": results,
        "total_past": round(total_past, 2),
        "total_now": round(total_now, 2),
        "total_profit_loss": round(total_pl, 2),
        "total_profit_loss_pct": round(total_pl_pct, 4),
        "best_performer": best["currency"],
        "worst_performer": worst["currency"],
        "fetched_at": datetime.now().isoformat(),
    }

    output_dir = os.path.join(os.path.dirname(__file__), "output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "profit_loss.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)
    print(f"\nKết quả đã lưu tại: {path}")


if __name__ == "__main__":
    main()
