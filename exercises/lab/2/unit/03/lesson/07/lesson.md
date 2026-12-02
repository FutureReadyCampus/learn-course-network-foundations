---
id: lab2-u03-l07
title: 정답
render: markdown
---

# 정답

## 정답 보는 법

설명하는 답은 한 예이고, 핵심이 같으면 맞습니다.

1. **핵심 실습**: 실습 3-1 · 3-2 정답입니다. 오늘 모두가 하는 실습이니 먼저 맞춰 봅니다.
2. **응용(여유가 되면)**: 응용 3-1 ~ 3-3 정답입니다. 응용을 한 사람만 봅니다.
3. 정답마다 채운 코드, 결과, 왜, 자주 틀리는 곳, 관제에서는 순서로 읽습니다.

---

## 실습 3-1 정답

**터미널에 입력합니다.**

```bash
pwd
python exercise3-1_run.py
```
- 명령 풀이: `pwd` 지금 있는 폴더의 위치 확인 · `python exercise3-1_run.py` 파이썬으로 실행 파일 실행

<h2>채운 코드 (한 예)</h2>

채운 줄만 보여 줍니다.

```python
    # (1) times 에 .dt.floor("min") 을 붙여 초를 버린 시각을 minutes 에 담는다   # ← 이 주석 바로 아래 줄에 씁니다 (4칸)
    minutes = times.dt.floor("min")                              # 시각에서 초를 버린다 (09:12:03 → 09:12:00)
```

```python
    # (2) minute_request_counts 가 limit 이상인지 비교한 결과(>=)를 is_spike 에 담는다   # ← 이 주석 바로 아래 줄에 씁니다 (4칸)
    is_spike = minute_request_counts >= limit                    # 분마다 「기준 이상인가?」를 비교해 True 또는 False 를 만든다
```

<h2>결과</h2>

<h3>이 실습에서 답할 질문</h3>

- **질문:** 센 결과에 `>=` 를 쓰면 줄마다 「기준 이상인가?」를 비교해 `True` · `False` 를 만듭니다. 실습 2-3 의 `is_many = ip_login_fail_counts >= limit` 와 같은 모양입니다.
- **질문:** 같은 아홉 요청이 두 분의 경계에 나뉘어 들어왔다면 같은 규칙이 잡아낼까요?


- (a) 출력은 다음과 같고, 급증 기준은 <mark>**6.0번 이상**</mark>, 요청이 급증한 분은 <mark>**09:12(요청 9개)**</mark> 한 분입니다.

```
--- 단계 1: time 열과 minute 열의 처음 3개 비교
0    2026-11-02 02:14:08
1    2026-11-02 09:01:05
2    2026-11-02 09:01:06
Name: time, dtype: object
0   2026-11-02 02:14:00
1   2026-11-02 09:01:00
2   2026-11-02 09:01:00
Name: minute, dtype: datetime64[ns]
--- 단계 2: 웹 서버의 분당 요청 수
minute
2026-11-02 09:01:00    2
2026-11-02 09:03:00    2
2026-11-02 09:04:00    1
2026-11-02 09:05:00    2
2026-11-02 09:12:00    9
2026-11-02 09:20:00    3
2026-11-02 09:22:00    1
2026-11-02 09:25:00    1
2026-11-02 09:26:00    1
2026-11-02 09:28:00    2
2026-11-02 09:31:00    1
2026-11-02 09:33:00    1
2026-11-02 09:35:00    1
2026-11-02 09:36:00    1
dtype: int64
--- 단계 3: 급증 기준(평소 평균의 3 배) 6.0 번 이상
--- 단계 4: 요청이 급증한 분
minute
2026-11-02 09:12:00    9
dtype: int64
```

- 판다스 3 에서는 단계 1 의 두 `Name:` 줄이 `Name: time, dtype: str` 와 `Name: minute, dtype: datetime64[us]` 로 나옵니다. 이름만 다르고 뜻은 같으니 맞게 나온 것입니다.
- (b) 09:12 에 들어온 요청 9개는 모두 **203.0.113.50** 이 보낸 것입니다. 이 분의 이벤트는 다음과 같습니다.

| 시각 | 주소 | 행동 | 결과 |
|---|---|---|---|
| 09:12:01 | 203.0.113.50 | `GET /login` | 성공 |
| 09:12:03 | 203.0.113.50 | `POST /login` | 실패 |
| 09:12:06 | 203.0.113.50 | `POST /login` | 실패 |
| 09:12:09 | 203.0.113.50 | `POST /login` | 실패 |
| 09:12:12 | 203.0.113.50 | `POST /login` | 실패 |
| 09:12:15 | 203.0.113.50 | `POST /login` | 실패 |
| 09:12:18 | 203.0.113.50 | `POST /login` | 성공 |
| 09:12:25 | 203.0.113.50 | `GET /admin` | 실패 |
| 09:12:27 | 203.0.113.50 | `GET /admin/users` | 실패 |

  - 로그인 화면을 열고(`GET /login`), 로그인 정보를 6번 보냈고(`POST /login`, 5번 실패 뒤 1번 성공), 관리자 경로를 2번 요청했습니다(`/admin`, `/admin/users`).
  - <mark>이 급증이 공격이라고 확정할 수는 없습니다.</mark> 하지만 <mark>실습 2-3에서 로그인 실패 5번으로 알림 대상이 된 주소와 같은 IP 주소입니다.</mark> 한 주소가 1분도 안 되는 사이에 로그인을 반복하다 성공했고, 이어서 관리자 경로까지 요청했습니다. 이것은 먼저 살펴볼 일입니다.
  - 확정하려면 이 주소가 회사 직원의 주소인지, 성공한 계정이 누구인지 <mark>판정 서버 · SaaS 로그와 시각을 맞춰 봐야 합니다.</mark>
- (c) 09:20 의 요청 3개는 <mark>급증 기준(6.0번 이상)보다 적어서 탐지되지 않았습니다.</mark>
  - 그 3개는 모두 198.51.100.90 이 09:20:10 ~ 09:20:12 에 보낸 `GET /.env` · `GET /wp-login.php` · `GET /phpmyadmin` 이고 모두 실패했습니다. 서로 다른 경로를 차례로 요청한 모양입니다.
  - 급증 규칙은 요청의 **수**만 보기 때문에, <mark>수가 적으면 요청의 내용과 상관없이 알리지 못합니다.</mark> 이런 경로 스캔(취약한 경로를 하나씩 찾아보는 시도)은 응용 3-3 에서 다른 규칙으로 찾습니다.

<h2>왜</h2>

- <mark>「짧은 시간에 늘어난 요청」은 시간을 일정한 구간(여기서는 1분)으로 나눠 구간마다 세어야 보입니다.</mark> 구간 길이를 정하는 일이 초를 버리는 일입니다.

<h2>자주 틀리는 곳</h2>

- `times.dt.floor("min")` 에서 **`.dt` 를 빠뜨리고 `times.floor("min")` 으로 쓰면 오류가 납니다.**
  - 실행하면 다음 오류가 납니다(<mark>`'Series' object has no attribute 'floor'`</mark> 가 나오면 이 실수입니다).

```
Traceback (most recent call last):
  File "…/anomaly_detection/exercise3-1_run.py", line 4, in <module>
    events = add_minute_column(events)  # 시각에서 초를 버린 minute 열을 붙인다
  File "…/anomaly_detection/traffic_detection.py", line 22, in add_minute_column
    minutes = times.floor("min")  # .dt 를 빼먹었다
AttributeError: 'Series' object has no attribute 'floor'
```

  - 줄 번호는 사람마다 다릅니다. 실제 출력에는 `^^^^` · `~~~~` 표시 줄이나 판다스 안쪽 파일(`…/pandas/…`) 줄이 더 나올 수 있습니다. 맨 마지막 줄이 같으면 같은 오류입니다.
- (2) 에서 `limit` 대신 `SPIKE_MULTIPLE` 과 비교해 `minute_request_counts >= SPIKE_MULTIPLE` 로 쓰면 오류는 나지 않지만, 기준이 6.0 이 아니라 3 이 되어 **단계 4 에 `09:20:00    3` 줄이 하나 더 나옵니다.** 급증 기준은 평균 × 3 인 `limit` 입니다.
- (1) · (2) 를 8칸으로 쓰면 `IndentationError: unexpected indent` 가 납니다. 바로 위 미리 채운 줄과 같은 4칸에서 시작합니다.
- <mark>요청이 하나도 없던 분은 결과에 나오지 않습니다.</mark> 분당 요청 수 14줄은 요청이 있던 분만 센 것입니다.

<h2>관제에서는</h2>

- <mark>급증 기준은 요일 · 시간대마다 평소가 다르므로 시간대별 평소 평균을 따로 둡니다.</mark> 이 문서의 `baseline_traffic.csv`(지난 7일, 오전 9시대)는 연습용 하나뿐입니다.

---

## 실습 3-2 정답

**터미널에 입력합니다.**

```bash
pwd
python exercise3-2_run.py
```
- 명령 풀이: `pwd` 지금 있는 폴더의 위치 확인 · `python 파일이름` 파이썬으로 실행 파일 실행

<h2>채운 코드 (한 예)</h2>

채운 줄만 보여 줍니다.

```python
    # (1) repeated_users 의 .index(사용자 이름들)를 repeated_names 에 담는다   # ← 이 주석 바로 아래 줄에 씁니다 (4칸)
    repeated_names = repeated_users.index             # 반복된 사용자의 이름들(인덱스)을 꺼낸다
```

```python
    # (2) users 가 repeated_names 안에 있는지 isin 으로 구해 is_repeated_user 에 담는다   # ← 이 주석 바로 아래 줄에 씁니다 (4칸)
    is_repeated_user = users.isin(repeated_names)     # 각 행의 사용자가 반복된 사용자 이름 안에 있는지 구해 True 또는 False 를 만든다
```

```python
    # (3) check_permission 에 user, resource, permission_action 을 넣고, 결과를 is_allowed 와 reason 에 나눠 담는다   # ← 이 주석 바로 아래 줄에 씁니다 (4칸)
    is_allowed, reason = check_permission(user, resource, permission_action)  # Lab 1 판정 결과를 허용 여부와 이유로 나눠 받는다
```

<h2>결과</h2>

<h3>이 실습에서 답할 질문</h3>

- **질문:** [핵심 판단 근거] (1) dami 의 실패 4개는 Lab 1 규칙으로 어떤 이유로 판정됐고, 왜 1순위일까요? (2) gaeun 의 실패 3개는 규칙으로는 「허용」인데 서버가 거절했습니다. 공격이라고 확정할 수 있는지 적고, 먼저 무엇을 확인해야 하는지 적어 주세요.
- **질문:** gaeun의 경우 실제 서버가 쓰던 정책과 비교할 수 있도록 로그에 어떤 정보를 더 남기면 좋을까요?


- (a) 출력은 다음과 같고, 서버 실패는 <mark>**9개**</mark>, 먼저 확인할 이벤트는 <mark>**7개**</mark>, 1순위 사용자는 <mark>**dami**</mark> 입니다.

```
--- 단계 1: 판정 서버의 실패 이벤트 9 개
--- 단계 2: 먼저 확인할 실패 이벤트 7 개
--- 단계 3: 우선순위
1 퇴사한 계정 dami SALES:QUERY 2026-11-02 11:02:00
1 퇴사한 계정 dami SALES:QUERY 2026-11-02 11:03:00
1 퇴사한 계정 dami SALES:CHANGE 2026-11-02 11:05:00
1 퇴사한 계정 dami SALES:QUERY 2026-11-02 11:08:00
3 규칙은 허용인데 서버가 거절 gaeun ACCOUNT:CHANGE 2026-11-02 10:05:00
3 규칙은 허용인데 서버가 거절 gaeun ACCOUNT:CHANGE 2026-11-02 10:09:00
3 규칙은 허용인데 서버가 거절 gaeun ACCOUNT:CHANGE 2026-11-02 10:14:00
```

- (b) (1) dami 의 실패 4개는 Lab 1 규칙으로 <mark>「퇴사한 계정」</mark>으로 판정됩니다.
  - 퇴사한 계정이 서버에 4번 요청했다는 것은 <mark>계정이 정리되지 않았다는 뜻이라 1순위</mark>입니다.
  - 실패 4번은 `SALES:QUERY` 3번과 `SALES:CHANGE` 1번이고, 모두 11:02 ~ 11:08 에 있습니다.
- (2) gaeun 의 `ACCOUNT:CHANGE` 실패 3개는 규칙으로는 <mark>「허용」</mark>입니다(역할 `account_admin` 에 `ACCOUNT:CHANGE` 가 있습니다).
  - 규칙과 서버의 판단이 어긋난 것이라 <mark>공격이라고 확정할 수 없습니다.</mark>
  - 먼저 서버가 이 요청을 거절한 이유(서버 설정 · 다른 조건)를 확인합니다.
- (c) seoyeon 의 서버 실패는 11:40 `SETTLE:QUERY` 와 18:20 `SALES:CHANGE` 두 번이라 <mark>반복 기준(3번)에 못 미쳐서</mark> 먼저 확인할 이벤트에서 빠졌습니다.
  - 놓칠 수 있는 경우: 11:40 `SETTLE:QUERY`(정산 조회)는 Lab 1 규칙으로 「권한 없음」이었습니다. 정산처럼 중요한 자원을 권한 없이 건드렸는데 <mark>횟수 기준만 보면 한 번씩이라서 놓칩니다.</mark>
  - 그래서 현업에서는 횟수 기준과 함께 민감한 행동을 따로 보는 규칙을 더합니다.

<h2>왜</h2>

- <mark>거절 기록을 이유별로 다시 판정하면 급한 것부터 읽을 수 있습니다.</mark> 퇴사자 계정은 정리 작업, 권한 없음은 시도 이유 확인, 규칙은 허용인데 거절은 서버 점검으로 해야 할 일이 다릅니다.

<h2>자주 틀리는 곳</h2>

- `isin` 에 `repeated_users` 를 그대로 넣고 `.index` 를 빼면 오류는 나지 않지만 **단계 2가 7개가 아니라 0개로 줄어듭니다.** `repeated_users` 의 값은 횟수이고 사용자 이름은 왼쪽 인덱스에 있어서, 이름을 담은 `.index` 를 넣어야 합니다.
- `.index` 뒤에 괄호를 붙여 `.index()` 라고 쓰면 `TypeError` 오류가 납니다. **`.index` 는 괄호 없이 씁니다.**
  - 실행하면 다음 오류가 납니다(<mark>`'Index' object is not callable`</mark> 이 나오면 이 실수입니다).

```
Traceback (most recent call last):
  File "…/anomaly_detection/exercise3-2_run.py", line 10, in <module>
    suspicious = pick_suspicious(server_failures)                # 먼저 확인할 실패 이벤트만 골라낸다
  File "…/anomaly_detection/access_detection.py", line 40, in pick_suspicious
    repeated_names = repeated_users.index()  # 반복된 사용자의 이름들(인덱스)을 꺼낸다
TypeError: 'Index' object is not callable
```

  - 줄 번호는 사람마다 다릅니다. 실제 출력에는 `^^^^` · `~~~~` 표시 줄이나 판다스 안쪽 파일(`…/pandas/…`) 줄이 더 나올 수 있습니다. 맨 마지막 줄이 같으면 같은 오류입니다.
- (3) 에서 이름 하나로 `reason = check_permission(…)` 이라고 받으면 오류는 나지 않지만 **단계 3 아래에 아무 줄도 나오지 않습니다.** `reason` 에 `(False, '퇴사한 계정')` 처럼 두 값이 한꺼번에 담겨 `PRIORITY` 에서 찾지 못하고 모두 4순위가 되기 때문입니다.
- (3) 에서 `permission_action` 대신 `action` 을 넣으면 gaeun 의 세 줄이 `2 권한 없음 …` 으로 바뀝니다. `action` 은 `"ACCOUNT:CHANGE"` 전체라 권한 문자열이 `ACCOUNT:ACCOUNT:CHANGE` 가 되기 때문입니다.

<h2>관제에서는</h2>

- 서버가 거절한 요청을 권한 규칙으로 다시 판정하면, 그 거절이 규칙대로였는지 확인할 수 있습니다. <mark>「규칙은 허용인데 거절」이 반복되면 공격이 아니라 설정 오류일 수 있어,</mark> 점검 대상으로 따로 분류합니다.

---

## 응용 3-1 정답

> **여유가 되면 해 보세요.** 여기부터는 응용 정답입니다. 핵심 실습 정답은 앞의 실습 3-1 · 3-2 정답에 있습니다.

**터미널에 입력합니다.**

```bash
pwd
python apply3-1_run.py
```
- 명령 풀이: `pwd` 지금 있는 폴더의 위치 확인 · `python apply3-1_run.py` 파이썬으로 실행 파일 실행

<h2>채운 코드 (한 예)</h2>

직접 쓰는 곳은 네 함수입니다.

(1) `make_alert` 안

```python
    alert = {"type": alert_type, "target": target, "count": count, "note": note, "status": "확인 필요"}  # 알림 한 건의 키 다섯 개
```

(2) `make_login_alerts` 안

```python
        alert = make_alert("비정상 로그인", ip_address, count, note)  # 로그인 실패 알림 한 건을 만든다
```

(3) `make_traffic_alerts` 안

```python
        target = str(minute)                                    # 시각 값을 문자열로 바꾼다 — JSON 에는 시각 값을 그대로 쓸 수 없다
        alert = make_alert("트래픽 급증", target, count, note)  # 트래픽 급증 알림 한 건을 만든다
```

(4) `save_alerts` 안

```python
    with open(path, "w", encoding="utf-8") as file:            # 파일을 쓰기 위해 열고 file 변수로 쓴다
        json.dump(alerts, file, ensure_ascii=False, indent=2)  # 한글은 그대로, 들여쓰기를 해서 파일에 쓴다
```

<h2>결과</h2>

<h3>이 실습에서 답할 질문</h3>

- **(a) 질문:** 실행한 출력을 보고, `alerts.json` 의 내용도 붙여 넣은 뒤 알림이 모두 몇 건인지 적어 주세요.
- **(b) 질문:** (1) 203.0.113.50 이 `normalized_events.json` 의 `source` 가 `web` 인 줄에 몇 시에 나오는지 찾아 주세요. (2) 그 시각이 급증 알림의 분(09:12)과 같은지 비교해 주세요. (3) 두 알림이 같은 일과 관련이 있는지 적고, 담당자가 두 건을 한 건으로 합쳐 조사할지 따로 조사할지 고른 이유도 적어 주세요.
- **(c) 질문:** 203.0.113.50 알림을 조사해 보니 직원이 비밀번호를 잊어 반복해서 입력한 것이었습니다. (1) `status` 를 어떤 값으로 바꿀지(이 Unit 응용 3-1 레슨 2.1 의 처리 상태 순서를 참고), (2) `note` 에 무엇을 더 적을지, (3) 알림을 지우지 않고 남겨 두는 편이 좋은 이유를 적어 주세요. 코드는 고치지 않고 글로만 적습니다.


- (a) 출력은 다음과 같고, 알림은 모두 <mark>**2건**</mark>(로그인 실패 1건 + 트래픽 급증 1건)입니다.

```
--- 단계 1: 로그인 실패 알림 1 건
--- 단계 2: 트래픽 급증 알림 1 건
--- 단계 3: alerts.json 에 알림 2 건 저장
--- 단계 4: 저장된 알림
{'type': '비정상 로그인', 'target': '203.0.113.50', 'count': 5, 'note': '로그인 실패가 기준 이상 — 공격 확정이 아니라 먼저 살펴볼 곳', 'status': '확인 필요'}
{'type': '트래픽 급증', 'target': '2026-11-02 09:12:00', 'count': 9, 'note': '요청이 평소의 3배 이상으로 늘어남 — 공격 확정이 아니라 먼저 살펴볼 곳', 'status': '확인 필요'}
```

  - `alerts.json` 의 내용은 다음과 같습니다.

```
[
  {
    "type": "비정상 로그인",
    "target": "203.0.113.50",
    "count": 5,
    "note": "로그인 실패가 기준 이상 — 공격 확정이 아니라 먼저 살펴볼 곳",
    "status": "확인 필요"
  },
  {
    "type": "트래픽 급증",
    "target": "2026-11-02 09:12:00",
    "count": 9,
    "note": "요청이 평소의 3배 이상으로 늘어남 — 공격 확정이 아니라 먼저 살펴볼 곳",
    "status": "확인 필요"
  }
]
```

- (b) <mark>두 알림은 같은 일과 관련이 있어 보입니다.</mark>
  - 겹치는 단서: 로그인 실패 알림의 주소 `203.0.113.50` 이 09:12:03 ~ 09:12:15 에 로그인(`POST /login`)을 5번 실패했고, 트래픽 급증 알림의 분 `09:12` 에 들어온 요청 9개도 모두 이 주소의 것입니다.
  - 다루는 법: <mark>알림 두 건을 따로 처리하지 않고 「203.0.113.50 이 09:12 에 로그인을 반복한 한 사건」으로 통합해 한 번에 조사합니다.</mark> 성공한 로그인 계정과 뒤이은 관리자 경로 요청까지 함께 봅니다.
- (c) <mark>`status` 를 「조사 완료」로 바꾸고,</mark> `note` 에 「직원이 비밀번호를 잊어 반복 입력함」과 확인한 사람 · 날짜를 적습니다.
  - 알림을 지우지 않고 남겨 두면, 같은 주소에서 다시 알림이 났을 때 <mark>이전 조사 결과를 보고 빨리 판단할 수 있습니다.</mark> 같은 일이 자주 생기면 알림 기준을 고칠 근거도 됩니다.
  - 알림이 있어도 공격으로 확정된 것이 아니므로 <mark>조사 결과가 정상이든 공격이든 처리 상태는 「조사 완료」이고</mark>, 정상인지 대응이 필요한지는 `note` 에 적습니다.

<h2>왜</h2>

- <mark>알림의 모양을 하나로 맞추면 탐지 규칙이 늘어도 담당자의 처리 방법과 알림을 보내는 코드가 그대로입니다.</mark> `make_login_alerts` · `make_traffic_alerts` 처럼 규칙마다 알림을 만드는 함수 하나만 더 만들면 됩니다.

<h2>자주 틀리는 곳</h2>

- `target = str(minute)` 대신 **`target = minute` 으로 두면 `json.dump` 에서 오류가 납니다.** 판다스의 시각 값은 JSON 에 쓸 수 없습니다.
  - 실행하면 다음 오류가 납니다(<mark>`Object of type Timestamp is not JSON serializable`</mark> 이 나오면 이 실수입니다).

```
Traceback (most recent call last):
  File "…/anomaly_detection/apply3-1_run.py", line 23, in <module>
    saved_count = save_alerts(all_alerts, ALERTS_PATH)  # 모은 알림을 파일에 저장하고 저장한 건수를 받는다
  File "…/anomaly_detection/alerts.py", line 54, in save_alerts
    json.dump(alerts, file, ensure_ascii=False, indent=2)  # 한글은 그대로, 들여쓰기를 해서 파일에 쓴다
TypeError: Object of type Timestamp is not JSON serializable
```

  - 줄 번호는 사람마다 다릅니다. 실제 출력에는 `^^^^` · `~~~~` 표시 줄이나 판다스 안쪽 파일(`…/pandas/…`) 줄이 더 나올 수 있습니다. 맨 마지막 줄이 같으면 같은 오류입니다.
- `json.dump` 에서 `ensure_ascii=False` 를 빼면 한글이 `\ube44\uc815\uc0c1` 같은 코드(「비정상」을 코드로 쓴 모양)로 저장됩니다. <mark>오류는 나지 않지만 파일을 열어 보면 알림 내용을 알아볼 수 없습니다.</mark>
- `with` 줄 아래의 6번 코드는 **공백 8개로 씁니다.** 4개로 쓰면 `IndentationError` 오류가 납니다. `with` 줄 끝의 `:` 도 빠뜨리지 않습니다.

<h2>관제에서는</h2>

- 알림 파일에는 처리 상태 키(`status`)가 있어서, 담당자가 「확인 필요」 → 「조사 중」 → 「조사 완료」처럼 바꿔 가며 <mark>어디까지 봤는지 남깁니다.</mark>

---

## 응용 3-2 정답

**터미널에 입력합니다.**

```bash
pwd
python apply3-2_run.py
```
- 명령 풀이: `pwd` 지금 있는 폴더의 위치 확인 · `python 파일이름` 파이썬으로 실행 파일 실행

<h2>채운 코드 (한 예)</h2>

직접 쓰는 곳은 두 함수입니다.

(1) `find_off_hours_logins` 안

```python
    is_business_hour = hours.between(BUSINESS_START, BUSINESS_END)  # 시가 업무 시간 안인지 구해 True 또는 False 를 만든다
    is_off_hours = ~is_business_hour                  # True 와 False 를 뒤집어 업무 시간 밖인 행을 True 로 만든다
```

(2) `find_new_ip_users` 안 — 4번과 5번 주석 사이의 `if has_usual_ip and is_new_ip:` 줄은 이미 있으니 붙이지 않습니다.

3번 주석 아래

```python
        has_usual_ip = usual_ip is not None           # 평소 IP 기록이 있는지 구한다
```

4번 주석 아래(미리 채운 `if` 줄보다 위)

```python
        is_new_ip = ip != usual_ip                    # 이번 IP 가 평소 IP 와 다른지 구한다
```

5번 주석 아래(미리 채운 `if` 줄 안쪽)

```python
            new_ip_users.append(user)                 # 리스트에 사용자를 추가한다
```

내가 채운 코드는 위의 코드입니다. <mark>줄 수가 달라도 주석이 말한 일을 하면 맞습니다.</mark>

<h2>결과</h2>

<h3>이 실습에서 답할 질문</h3>

- **(a) 질문:** 실행한 출력을 보고, 규칙마다 해당한 사용자를 적어 주세요.
- **(b) 질문:** jiwoo 는 업무 시간 밖(02:14)과 평소와 다른 IP 두 규칙에 해당하지만 그 로그인은 실패였습니다. 이 기록만으로 계정 도용을 확정할 수 있나요? 그렇게 판단한 이유와, 샘플 로그에서 더 찾아볼 수 있는 것을 한 가지 적어 주세요.
- **(c) 질문:** gaeun 은 평소 IP 기록이 없어 「평소와 다른 IP」 규칙에서 제외됩니다. 제외하지 않으면 어떤 일이 생기고, 제외하면 어떤 위험이 남나요?


- (a) 출력은 다음과 같고, 규칙마다 해당한 사용자는 아래 표와 같습니다.

| 규칙 | 해당한 사용자 |
|---|---|
| 업무 시간 밖 로그인 | <mark>**jiwoo**</mark> |
| 평소와 다른 IP | <mark>**jiwoo · seoyeon**</mark> |
| 대량 다운로드 | <mark>**seoyeon**</mark> |

```
--- 단계 1: 업무 시간 밖 로그인 1 건
                  time source   user            ip action result
0  2026-11-02 02:14:08   saas  jiwoo  203.0.113.80  login     실패
--- 단계 2: 평소와 다른 IP 로 로그인한 사용자 ['jiwoo', 'seoyeon']
--- 단계 3: 파일을 5번 이상 내려받은 사용자 ['seoyeon']
```

- (b) <mark>확정할 수 없습니다.</mark>
  - jiwoo 의 02:14 로그인은 실패였고, 같은 날 16:02 에는 평소 IP(198.51.100.52)로 성공했습니다. 다른 IP 에서 실패한 시도가 있었을 뿐이라 <mark>계정이 도용됐다는 근거가 부족합니다.</mark>
  - 더 확인할 정보의 예: 같은 IP(203.0.113.80)가 17:38 에 seoyeon 으로 로그인했으므로, 이 IP 의 다른 활동이 더 있는지 봅니다.
- (c) 제외하지 않으면 gaeun 의 로그인(198.51.100.77)이 「평소와 다른 IP」로 탐지되어 <mark>오탐(정상인데 울린 알림)이 늘어납니다</mark>.
  - 제외하면 다른 사람이 gaeun 계정을 쓰고 있어도 이 규칙으로는 찾지 못하는 <mark>위험이 남습니다</mark>.
  - 그래서 평소 기록을 수집한 뒤에 규칙을 적용합니다.

<h2>왜</h2>

- <mark>세 규칙을 따로 찾아 두면 사용자마다 어떤 기준에 해당하는지 바로 보입니다.</mark> jiwoo 와 seoyeon 은 두 규칙에 해당하고, Unit 4 실습 4-1 처럼 규칙마다 점수를 더하면 먼저 볼 순서가 정해집니다.

<h2>자주 틀리는 곳</h2>

- `~is_business_hour` 대신 `not is_business_hour` 라고 쓰면 `ValueError` 오류가 납니다. **열에는 `~` 를 씁니다.**
  - 실행하면 다음 오류가 납니다(<mark>`The truth value of a Series is ambiguous`</mark> 가 나오면 이 실수입니다).

```
Traceback (most recent call last):
  File "…/anomaly_detection/apply3-2_run.py", line 7, in <module>
    off_hours_logins = find_off_hours_logins(logins)             # 업무 시간 밖 로그인만 골라낸다
  File "…/anomaly_detection/saas_detection.py", line 49, in find_off_hours_logins
    is_off_hours = not is_business_hour  # True 와 False 를 뒤집어 업무 시간 밖인 행을 True 로 만든다
ValueError: The truth value of a Series is ambiguous. Use a.empty, a.bool(), a.item(), a.any() or a.all().
```

  - 줄 번호는 사람마다 다릅니다. 실제 출력에는 `^^^^` · `~~~~` 표시 줄이나 판다스 안쪽 파일(`…/pandas/…`) 줄이 더 나올 수 있습니다. 맨 마지막 줄이 같으면 같은 오류입니다.
- `ip != usual_ip` 대신 `ip == usual_ip` 라고 쓰면 오류는 나지 않지만 **평소 IP 로 로그인한 사용자가 나옵니다.** 단계 2에 junho 가 두 번 나오는 것이 이 실수의 모습입니다.

<h2>관제에서는</h2>

- <mark>규칙 하나마다 알림을 내면 오탐이 쌓여서 담당자가 알림을 무시하게 됩니다.</mark> 해당하는 규칙 수를 점수로 쓰면 먼저 볼 순서를 정할 수 있습니다. Unit 4 응용 4-2 에서는 오탐(문제가 아닌데 울린 알림)과 미탐(문제인데 놓친 것)을 직접 세어 봅니다.

---

## 응용 3-3 정답

**터미널에 입력합니다.**

```bash
pwd
python apply3-3_run.py
python advanced_detection.py
```
- 명령 풀이: `pwd` 지금 있는 폴더의 위치 확인 · `python 파일이름` 파이썬으로 실행 파일 실행

<h2>채운 코드 (한 예)</h2>

직접 쓰는 곳은 두 함수입니다.

(1) `find_scan_ips` 안

```python
    actions = web_failures["action"]                  # action 열만 꺼낸다
    is_scanner = actions.str.contains(SCANNER_PATTERN)  # 각 행에 스캐너 경로가 들어 있는지 구해 True 또는 False 를 만든다
    scanner_rows = web_failures[is_scanner]           # True 인 행만 골라 새 표로 만든다
    scan_counts = scanner_rows["ip"].value_counts()   # IP 별로 스캐너 경로를 몇 번 요청했는지 센다
```

(2) `explain_scan` 안

```python
    reason = "스캐너 경로를 " + str(request_count) + "번 요청"  # 문자열을 연결해 이유 문장을 만든다
    scan_info = {"ip": ip, "reason": reason}          # IP 와 이유를 딕셔너리로 만든다
```

내가 채운 코드는 위의 코드입니다. <mark>줄 수가 달라도 주석이 말한 일을 하면 맞습니다.</mark>

<h2>결과</h2>

<h3>이 실습에서 답할 질문</h3>

- **(a) 질문:** 실행한 출력을 보고, 스캔으로 본 IP 와 이유를 적어 주세요.
- **(b) 질문:** 203.0.113.50 은 실패한 요청이 7번 있지만 스캔에서 제외됐습니다. 제외된 이유와, 제외하지 않으면 담당자에게 어떤 일이 생기는지 적어 주세요.
- **(c) 질문:** 198.51.100.21 의 `GET /board/99` 실패 1건은 이 규칙에서 어떤 조건 때문에 제외되나요? 그리고 해킹 도구가 `SCANNER_PATTERN` 에 없는 경로(예: `/backup.zip`)를 요청하면 이 규칙이 탐지하지 못한다는 점을 설명해 주세요.


- (a) 출력은 다음과 같고, 스캔으로 본 IP 는 <mark>**198.51.100.90**</mark> 하나입니다. 이유는 「스캐너 경로를 3번 요청」입니다.

```
--- 단계 1: 웹 서버의 실패 이벤트 13 개
--- 단계 2: 스캐너 경로를 요청한 IP 와 횟수
ip
198.51.100.90    3
Name: count, dtype: int64
--- 단계 3: 스캔으로 본 IP 와 이유
{'ip': '198.51.100.90', 'reason': '스캐너 경로를 3번 요청'}
--- 단계 4: 스캐너 경로가 없어 제외한 IP
203.0.113.50
198.51.100.21
198.51.100.34
198.51.100.77
```

`advanced_detection.py` 의 출력은 다음과 같습니다.

```
판정 서버: 먼저 확인할 실패 이벤트 7 개
SaaS: 업무 시간 밖 ['jiwoo'] · 평소와 다른 IP ['jiwoo', 'seoyeon'] · 대량 다운로드 ['seoyeon']
웹 서버: 스캔으로 본 IP ['198.51.100.90']
```

- (b) 203.0.113.50 은 실패한 요청이 7번(`POST /login` 5번 · `GET /admin` · `GET /admin/users`)이지만 <mark>스캐너 경로가 하나도 없어서</mark> 제외됩니다.
  - 제외하지 않으면 경로 스캔 알림에 로그인과 관리자 화면 실패가 섞여, 담당자가 경로 스캔과 로그인 실패를 구분하기 어려워집니다.
  - 이 IP 는 실습 2-3 의 로그인 실패 규칙에서 따로 다룬 대상입니다.
- (c) 198.51.100.21 의 `GET /board/99` 는 <mark>`SCANNER_PATTERN` 의 세 경로(`/.env` · `/wp-login` · `/phpmyadmin`) 중 어느 것도 아니라서</mark> `is_scanner` 가 `False` 가 되어 제외됩니다.
  - 해킹 도구가 `/backup.zip` 처럼 목록에 없는 경로를 요청하면 `str.contains` 가 `False` 라서 이 규칙은 놓칩니다. 경로 목록을 정해 두었기 때문에 생기는 한계입니다.
  - 그래서 현업에서는 경로 목록을 새 위협에 맞춰 갱신합니다.

<h2>왜</h2>

- <mark>해킹 도구가 자주 요청하는 경로를 요청한 IP 만 골라 알리면 오타 실패와 섞이지 않습니다.</mark> 대신 목록에 없는 경로는 놓치므로, Unit 4 응용 4-2 처럼 오탐과 미탐을 세어 규칙을 점검합니다.

<h2>자주 틀리는 곳</h2>

- `.str.contains` 에서 `.str` 을 빼고 `actions.contains(…)` 라고 쓰면 `AttributeError` 오류가 납니다. **열의 문자열 메서드는 `.str.` 뒤에 씁니다.**
  - 실행하면 다음 오류가 납니다(<mark>`'Series' object has no attribute 'contains'`</mark> 가 나오면 이 실수입니다).

```
Traceback (most recent call last):
  File "…/anomaly_detection/apply3-3_run.py", line 8, in <module>
    scan_ips, scan_counts = find_scan_ips(web_failures)          # 스캔 IP 와 IP 별 요청 횟수를 찾는다
  File "…/anomaly_detection/malicious_detection.py", line 36, in find_scan_ips
    is_scanner = actions.contains(SCANNER_PATTERN)  # 각 행에 스캐너 경로가 들어 있는지 구해 True 또는 False 를 만든다
AttributeError: 'Series' object has no attribute 'contains'
```

  - 줄 번호는 사람마다 다릅니다. 실제 출력에는 `^^^^` · `~~~~` 표시 줄이나 판다스 안쪽 파일(`…/pandas/…`) 줄이 더 나올 수 있습니다. 맨 마지막 줄이 같으면 같은 오류입니다.
- 4번에서 `scanner_rows["ip"]` 대신 `web_failures["ip"]` 로 세면 오류는 나지 않지만 **스캐너 경로와 상관없이 모든 IP 가 스캔으로 나옵니다.** 203.0.113.50 이 7번으로 나오는 것이 이 실수의 모습입니다.

<h2>관제에서는</h2>

- 경로 스캔은 대응이 정해져 있는 편입니다(해당 IP 를 막을지 판단). <mark>조건을 정해 오탐을 줄인 알림은 담당자가 근거를 확인할 수 있습니다.</mark>

---
