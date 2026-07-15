# DummyDataGenerator (soyeongkwon)

"반도체 시료 생산주문관리 시스템(S-Semi / SampleOrderSystem)" 프로젝트의 개인과제 미션1 PoC 중 하나로,
본 프로젝트 구현 전 테스트용 더미 데이터를 생성하여 JSON DB(파일)에 추가하는 CLI 도구를 검증하기 위한 저장소입니다.

이 저장소는 독자적으로 실행 가능하도록 자체 `data/` 디렉토리를 사용하며, 다른 PoC 저장소와 데이터를 공유하지 않습니다.

## 도메인 모델

- **Sample**: 시료 ID(S-001, S-002, ...), 이름, 평균 생산시간(분), 수율(0~1), 현재 재고 수량
- **Order**: 주문번호(ORD-YYYYMMDD-HHMM-순번), 시료 ID(기존 등록된 시료 중 랜덤 선택), 고객명, 주문 수량, 상태(RESERVED/REJECTED/PRODUCING/CONFIRMED/RELEASED)

## 사용법

```bash
python main.py --samples 5 --orders 20
python main.py --samples 5 --orders 20 --seed 42
```

- `--samples N`: Sample N건 생성 후 `data/samples.json`에 추가
- `--orders M`: Order M건 생성 후 `data/orders.json`에 추가 (기존에 등록된 Sample 중에서 랜덤 참조)
- `--seed S`: 재현 가능한 랜덤 결과를 위한 시드값 (생략 가능)

실행할 때마다 기존 JSON 파일을 읽어 append하는 방식으로 동작하므로, 반복 실행 시 데이터가 누적됩니다.
Sample ID는 기존 최대 번호 다음부터 이어서 채번되며, Order 번호는 동일 분(minute) 내 여러 건이 생성되어도
일련번호 suffix를 붙여 유일성을 보장합니다.

## 디렉토리 구조

```
main.py
generator/
  sample_generator.py
  order_generator.py
data/
  samples.json
  orders.json
```
