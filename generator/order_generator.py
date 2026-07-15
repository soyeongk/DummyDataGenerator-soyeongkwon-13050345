import random
from datetime import datetime, timedelta

CUSTOMER_NAMES = [
    "한빛반도체",
    "청람팹리스",
    "대한파운드리",
    "신성머티리얼즈",
    "우주반도체연구소",
    "코스모테크놀로지",
    "은하팹리스",
    "미래소재연구원",
    "태양전자소재",
    "블루칩세미콘",
]

ORDER_STATUSES = ["RESERVED", "REJECTED", "PRODUCING", "CONFIRMED", "RELEASED"]


def _generate_order_number(base_time, existing_order_numbers, used_in_batch):
    prefix = f"ORD-{base_time.strftime('%Y%m%d-%H%M')}"
    seq = 1
    while True:
        candidate = f"{prefix}-{seq:02d}"
        if candidate not in existing_order_numbers and candidate not in used_in_batch:
            return candidate
        seq += 1


def generate_orders(existing_orders, samples, count, start_time=None):
    if not samples:
        raise ValueError("주문을 생성하려면 등록된 시료가 최소 1개 이상 필요합니다.")

    existing_order_numbers = {o.get("order_number") for o in existing_orders}
    used_in_batch = set()
    base_time = start_time or datetime.now()
    sample_ids = [s["sample_id"] for s in samples]

    new_orders = []
    for i in range(count):
        order_time = base_time + timedelta(minutes=i // 5)
        order_number = _generate_order_number(order_time, existing_order_numbers, used_in_batch)
        used_in_batch.add(order_number)

        order = {
            "order_number": order_number,
            "sample_id": random.choice(sample_ids),
            "customer_name": random.choice(CUSTOMER_NAMES),
            "quantity": random.randint(1, 100),
            "status": random.choice(ORDER_STATUSES),
        }
        new_orders.append(order)
    return new_orders
