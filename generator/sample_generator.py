import random

SAMPLE_NAME_PARTS = [
    "실리콘 웨이퍼-8인치",
    "실리콘 웨이퍼-12인치",
    "GaN 에피택셜-4인치",
    "SiC 기판-6인치",
    "InP 웨이퍼-3인치",
    "사파이어 기판-2인치",
    "게르마늄 웨이퍼-4인치",
    "석영 기판-6인치",
    "실리콘 카바이드 잉곳-8인치",
    "질화갈륨 템플릿-6인치",
]


def _next_sample_id(existing_samples):
    max_num = 0
    for s in existing_samples:
        sid = s.get("sample_id", "")
        if sid.startswith("S-"):
            try:
                num = int(sid.split("-")[1])
                max_num = max(max_num, num)
            except (IndexError, ValueError):
                continue
    return max_num + 1


def generate_samples(existing_samples, count):
    next_num = _next_sample_id(existing_samples)
    new_samples = []
    for i in range(count):
        sample_id = f"S-{next_num + i:03d}"
        sample = {
            "sample_id": sample_id,
            "name": random.choice(SAMPLE_NAME_PARTS),
            "avg_production_time": round(random.uniform(0.2, 1.0), 2),
            "yield_rate": round(random.uniform(0.75, 0.98), 3),
            "current_stock": random.randint(0, 500),
        }
        new_samples.append(sample)
    return new_samples
