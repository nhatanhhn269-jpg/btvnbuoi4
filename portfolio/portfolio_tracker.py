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


def get_rate(from_currency, to_currency):
    params = {"from": from_currency, "to": to_currency}
    response = requests.get(f"{BASE_URL}/latest", params=params)
    response.raise_for_status()
    data = response.json()
    return data["rates"][to_currency], data["date"]


def main():
    parser = argparse.ArgumentParser(description="Tính tổng giá trị danh mục đa tiền tệ")
    parser.add_argument("--holdings", required=True, help="VD: '1000 EUR 50000 JPY 800 GBP'")
    parser.add_argument("--base", default="USD", help="Đồng tiền quy đổi (mặc định: USD)")
    args = parser.parse_args()

    base = args.base.upper()
    holdings = parse_holdings(args.holdings)

    print(f"Đang tính tổng danh mục quy về {base}...\n")

    results = []
    total = 0.0
    rate_date = None

    for amount, currency in holdings:
        if currency == base:
            rate = 1.0
        else:
            rate, rate_date = get_rate(currency, base)
        value = amount * rate
        total += value
        results.append({
            "currency": currency,
            "amount": amount,
            "rate": rate,
            "value_in_base": round(value, 2),
        })
        print(f"  {amount:>12,.2f} {currency}  ×  {rate:.4f}  =  {value:>12,.2f} {base}")

    print(f"\n  {'TỔNG':>27}       {total:>12,.2f} {base}")
    print(f"  (Tỷ giá ngày: {rate_date or 'N/A'})\n")

    for item in results:
        item["weight_pct"] = round((item["value_in_base"] / total) * 100, 2) if total > 0 else 0

    output = {
        "type": "portfolio_tracker",
        "base_currency": base,
        "rate_date": rate_date,
        "holdings": results,
        "total_value": round(total, 2),
        "fetched_at": datetime.now().isoformat(),
    }

    output_dir = os.path.join(os.path.dirname(__file__), "output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "portfolio.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)
    print(f"Kết quả đã lưu tại: {path}")


if __name__ == "__main__":
    main()
