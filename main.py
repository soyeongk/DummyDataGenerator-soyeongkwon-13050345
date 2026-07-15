import argparse
import json
import os
import random

from generator.sample_generator import generate_samples
from generator.order_generator import generate_orders

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SAMPLES_PATH = os.path.join(BASE_DIR, "data", "samples.json")
ORDERS_PATH = os.path.join(BASE_DIR, "data", "orders.json")


def load_json(path):
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as f:
        content = f.read().strip()
        return json.loads(content) if content else []


def save_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def main():
    parser = argparse.ArgumentParser(description="S-Semi 더미 데이터 생성 Tool")
    parser.add_argument("--samples", type=int, default=0, help="생성할 Sample 개수")
    parser.add_argument("--orders", type=int, default=0, help="생성할 Order 개수")
    parser.add_argument("--seed", type=int, default=None, help="랜덤 시드")
    args = parser.parse_args()

    if args.seed is not None:
        random.seed(args.seed)

    samples = load_json(SAMPLES_PATH)
    orders = load_json(ORDERS_PATH)

    if args.samples > 0:
        new_samples = generate_samples(samples, args.samples)
        samples.extend(new_samples)
        save_json(SAMPLES_PATH, samples)
        print(f"Sample {len(new_samples)}건 생성 완료 (누적 {len(samples)}건)")

    if args.orders > 0:
        new_orders = generate_orders(orders, samples, args.orders)
        orders.extend(new_orders)
        save_json(ORDERS_PATH, orders)
        print(f"Order {len(new_orders)}건 생성 완료 (누적 {len(orders)}건)")

    if args.samples <= 0 and args.orders <= 0:
        print("생성할 개수를 --samples 또는 --orders 옵션으로 지정하세요.")


if __name__ == "__main__":
    main()
