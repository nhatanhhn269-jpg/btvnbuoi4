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


def moving_average(values, window):
    if len(values) < window:
        return None
    return sum(values[-window:]) / window


def volatility_score(values):
    if len(values) < 2:
        return "không đủ dữ liệu"
    mean = sum(values) / len(values)
    variance = sum((v - mean) ** 2 for v in values) / len(values)
    std = variance ** 0.5
    cv = (std / mean) * 100  # coefficient of variation in %
    if cv < 0.5:
        return "thấp"
    elif cv < 1.5:
        return "trung bình"
    else:
        return "cao"


def recommend(current_rate, ma7, ma30, trend):
    signals = []
    if ma7 and current_rate < ma7:
        signals.append("rate dưới MA7 (thuận lợi để mua)")
    if ma30 and current_rate < ma30:
        signals.append("rate dưới MA30 (thuận lợi lịch sử)")
    if trend == "giảm":
        signals.append("xu hướng giảm (có thể chờ thêm)")

    if len(signals) >= 2 and trend == "tăng":
        return "MUA NGAY"
    elif current_rate < (ma7 or current_rate) and current_rate < (ma30 or current_rate):
        return "MUA NGAY"
    elif trend == "giảm":
        return "CHỜ THÊM"
    else:
        return "CÓ THỂ MUA"


def save_output(data):
    output_dir = os.path.join(os.path.dirname(__file__), "output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "trend_analysis.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"\nKết quả đã lưu tại: {path}")


def main():
    parser = argparse.ArgumentParser(description="Phân tích xu hướng tỷ giá")
    parser.add_argument("--from", dest="from_currency", default="USD")
    parser.add_argument("--to", dest="to_currency", default="EUR")
    parser.add_argument("--days", type=int, default=30, help="Số ngày phân tích (mặc định: 30)")
    args = parser.parse_args()

    from_c = args.from_currency.upper()
    to_c = args.to_currency.upper()
    end_date = datetime.now().strftime("%Y-%m-%d")
    start_date = (datetime.now() - timedelta(days=args.days)).strftime("%Y-%m-%d")

    print(f"Đang phân tích xu hướng {from_c} → {to_c} ({args.days} ngày qua)...\n")
    data = get_rate_history(from_c, to_c, start_date, end_date)

    sorted_rates = sorted(data["rates"].items())
    values = [r[to_c] for _, r in sorted_rates]

    if not values:
        print("Không có dữ liệu.")
        sys.exit(1)

    current = values[-1]
    ma7 = moving_average(values, 7)
    ma30 = moving_average(values, 30)
    vol = volatility_score(values)
    change_pct = ((values[-1] - values[0]) / values[0]) * 100
    trend = "tăng" if values[-1] > values[0] else "giảm"
    rec = recommend(current, ma7, ma30, trend)

    print(f"  Cặp tiền:          {from_c} → {to_c}")
    print(f"  Tỷ giá hiện tại:   {current:.4f}")
    print(f"  MA7 (7 ngày):      {f'{ma7:.4f}' if ma7 else 'không đủ dữ liệu'}")
    print(f"  MA30 (30 ngày):    {f'{ma30:.4f}' if ma30 else 'không đủ dữ liệu'}")
    print(f"  Biến động:         {vol}")
    print(f"  Xu hướng {args.days}N:     {trend} ({change_pct:+.2f}%)")
    print(f"\n  ► Khuyến nghị: {rec}")

    if ma7:
        diff7 = ((current - ma7) / ma7) * 100
        label = "cao hơn" if diff7 > 0 else "thấp hơn"
        print(f"    Tỷ giá hiện tại {label} MA7 {abs(diff7):.2f}%")

    save_output({
        "type": "trend_analysis",
        "from": from_c,
        "to": to_c,
        "days_analyzed": args.days,
        "current_rate": current,
        "ma7": ma7,
        "ma30": ma30,
        "volatility": vol,
        "trend": trend,
        "change_pct": round(change_pct, 4),
        "recommendation": rec,
        "fetched_at": datetime.now().isoformat(),
    })


if __name__ == "__main__":
    main()
