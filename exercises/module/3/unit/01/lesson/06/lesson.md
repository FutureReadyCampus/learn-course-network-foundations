---
id: m3-u01-l06
title: 응용 1-1 · 기록 재판정과 미사용 권한 찾기
render: markdown
source:
  repository: FutureReadyCampus/learn-missions
  path: network/075_day01_pm_rbac.md
  mission_id: GichanSource.m3-1021-pm-rbac
  commit: 61cf07917bdf13aa2571a551160363c425443504
---

# 응용 1-1 · 기록 재판정과 미사용 권한 찾기

## 이번에 할 것: 기록 재판정과 미사용 권한

> **여유가 되면 해 보세요.** 핵심 실습 1-1 ~ 1-3과 글쓰기를 먼저 마칩니다. 이 응용을 하지 않아도 다음 Unit을 따라가는 데 문제가 없습니다.

> **오늘 들어온 일**
> A사 보안 담당이 보낸 메시지: 「만든 판정 함수가 그때 있었다면 어떤 요청이 막혔을지 기록으로 확인해 주세요. 그리고 역할마다 준 권한 중에 실제로 한 번도 쓰이지 않은 것이 있는지도 찾아 주세요. 필요 없는 권한은 줄이려고 합니다.」
> - 이 실습에서 하는 일: 접속 기록 가운데 조회 15건을 `check_permission` 으로 다시 판정해 건수를 셉니다. 역할의 권한과 실제 사용을 맞춰 보고 쓰이지 않는 권한을 찾습니다.
> - 끝나면: 어떤 문제가 있었고 어떻게 확인했는지 생각해 봅니다.

## 왜 지난 기록으로 다시 판정하는가

1. 새 규칙을 켜기 전에 지난 기록에 적용해 보면, 막아야 할 것이 막히는지와 정상 업무가 막히지 않는지를 미리 확인할 수 있습니다. 이것을 기록 재판정(replay · 리플레이)이라고 부릅니다. 지난 경기 영상을 다시 돌려 보며 새 규칙으로 판정해 보는 것과 같습니다.
2. 권한은 주기는 쉬워도 거두기는 잊기 쉽습니다. 실제 사용 기록과 맞춰 보면 쓰이지 않는 권한이 드러나고, 그것이 최소권한 점검의 출발점입니다.
3. 오늘의 미사용 권한 찾기는 Unit 3(권한 점검하기)에서 하는 과다권한 탐지(필요보다 많은 권한 찾기. 90일 동안 안 쓴 권한을 찾음)로 이어집니다.

## 3.1 접속 기록 파일

접근 기록 20줄 가운데 **조회(QUERY) 15줄**만 남겼습니다(로그인 · 로그아웃 줄은 권한 판정 대상이 아니라 뺐습니다). 번호는 그 기록의 번호 그대로입니다.

이 기록은 A사 정산 포털의 하루 접속 기록입니다. A사가 지금까지 쓰던 막는 방식은 **점수 판단**이었습니다. 어떤 기기로, 몇 시에, 몇 번 들어왔는지를 보고 위험 점수를 매겨, 점수가 높은 요청만 막았습니다. 그래서 등록 기기(회사에 미리 적어 둔 그 직원의 컴퓨터)에서 낮에 들어온 12 · 14 ~ 17번은 점수가 낮아 막지 못했습니다.

<h2><code>access_log.py</code></h2>

아래 내용을 그대로 붙여 넣습니다. 학생이 쓰는 줄은 없습니다.

| 칸 | 예 | 뜻 |
|---|---|---|
| 번호 | `1` · `3` | 원래 기록의 번호 그대로입니다. 로그인 줄을 빼서 번호가 띄엄띄엄 있습니다 |
| 시각 · 사용자 | `"02:00"` · `"batch-night"` | 언제 · 누가 |
| 자원 · 행위 | `"SETTLE"` · `"QUERY"` | `check_permission` 에 그대로 전달하는 값 |

```python
# 접근 기록 중 조회 15줄. (번호, 시각, 사용자, 자원, 행위)
LOG = [
    (1,  "02:00", "batch-night", "SETTLE", "QUERY"),             # 서비스 계정의 정산 집계
    (3,  "02:14", "seoyeon",     "SETTLE", "QUERY"),             # 새벽 · 등록 안 된 기기 NB-7741
    (4,  "02:15", "seoyeon",     "SETTLE", "QUERY"),             # 새벽 · NB-7741
    (5,  "02:15", "seoyeon",     "SETTLE", "QUERY"),             # 새벽 · NB-7741
    (7,  "09:05", "junho",       "SETTLE", "QUERY"),             # 재무의 정산 조회
    (9,  "10:44", "seoyeon",     "SALES",  "QUERY"),             # 영업의 영업 실적 조회
    (10, "11:30", "junho",       "SETTLE", "QUERY"),             # 재무의 정산 조회
    (11, "13:15", "seoyeon",     "SALES",  "QUERY"),             # 영업의 영업 실적 조회
    (12, "13:40", "seoyeon",     "SETTLE", "QUERY"),             # 낮 · 등록 기기에서 정산 조회
    (13, "14:02", "junho",       "SETTLE", "QUERY"),             # 재무의 정산 조회
    (14, "14:10", "seoyeon",     "SETTLE", "QUERY"),             # 낮 · 등록 기기에서 정산 조회
    (15, "14:35", "seoyeon",     "SETTLE", "QUERY"),             # 낮 · 등록 기기에서 정산 조회
    (16, "15:00", "seoyeon",     "SETTLE", "QUERY"),             # 낮 · 등록 기기에서 정산 조회
    (17, "15:25", "seoyeon",     "SETTLE", "QUERY"),             # 낮 · 등록 기기에서 정산 조회
    (18, "16:30", "seoyeon",     "SALES",  "QUERY"),             # 영업의 영업 실적 조회
]
```

**이 시간에 나오는 말** (먼저 짧게 봅니다)

| 쓰는 모양 | 뜻 |
|---|---|
| `old_count = d.get(키, 0)` | 키별 건수 세기 첫 줄. 지금까지 센 수를 꺼냄(처음이면 0) |
| `d[키] = old_count + 1` | 키별 건수 세기 둘째 줄. 1 늘려 다시 적음 |
| `for 키, 값 in d.items():` | 딕셔너리의 키와 값을 함께 꺼냄 |
| `from … import` 로 변수 불러오기 | `from rbac import check_permission, ROLES, USERS` 처럼 함수뿐 아니라 파일 맨 위의 변수도 같은 방법으로 불러옴 |

<figure class="page-figure"><img src="assets/f01.svg" alt="sales 가 가진 권한 중 기록에서 쓰지 않은 SALES:CHANGE 가 줄일 후보다"></figure>

<h2>기록 재판정(replay)과 두 파일이 하는 일</h2>

<figure class="page-figure"><img src="assets/f02.svg" alt="지난 기록을 새 규칙으로 다시 판정하고, audit 파일은 두 단계로 결과를 낸다"></figure>

- `allowed` · `denied` · `counts` · `used` 는 파일 맨 위에 미리 만들어져 있습니다.
- 실제 회사에서는 결과를 숫자로 보고한 뒤에 규칙을 켭니다. 같은 기록으로 실제로 쓴 권한도 함께 모읍니다.

<h3>문법 상자 · 단계 1 · 단계 2에서 쓰는 모양 (예시 값 · 읽기만 합니다)</h3>

키를 문자열로 만들어 건수 세기 — 예시 사용자 `minsu`

```python
counts = {}                                                       # 값별 횟수를 담을 빈 딕셔너리
key = "minsu" + " 허용"                      # "minsu 허용"

old_count = counts.get(key, 0)                                   # 그 키의 지금까지 센 수(처음이면 0)
counts[key] = old_count + 1                                      # 1 늘려서 다시 적는다
```

| 읽은 기록(예시) | 만든 키 | 센 뒤 `counts` |
|---|---|---|
| minsu 허용 | `"minsu 허용"` | `{'minsu 허용': 1}` |
| minsu 허용 | `"minsu 허용"` | `{'minsu 허용': 2}` |
| minsu 거부 | `"minsu 거부"` | `{'minsu 허용': 2, 'minsu 거부': 1}` |

역할마다 빈 리스트를 먼저 만들고 쌓기 — 예시 역할 `hr`

```python
if role not in used:                          # 이 역할이 처음이면
    used[role] = []                           # 빈 리스트부터
used[role].append(f"{resource}:{action}")     # 쓴 권한을 추가함
```

| 읽은 허용 기록(예시) | 쌓은 뒤 `used` |
|---|---|
| hr · STAFF:QUERY | `{'hr': ['STAFF:QUERY']}` |
| hr · PAY:QUERY | `{'hr': ['STAFF:QUERY', 'PAY:QUERY']}` |

- 빈 리스트 없이 바로 `append` 하면 `KeyError` 가 납니다.

`items()` 와 `used.get(역할, [])` — 기록에 없는 역할은 빈 리스트

```python
ROLES = {"hr": ["STAFF:QUERY", "PAY:QUERY"], "guest": ["NEWS:QUERY"]}   # 예시
# 예시: 실제로 쓴 기록(hr 은 STAFF:QUERY 만 썼다)
used  = {"hr": ["STAFF:QUERY"]}

for role, role_permissions in ROLES.items():                      # 역할 이름과 그 역할의 권한 리스트를 하나씩 꺼낸다
    print(role, role_permissions, used.get(role, []))             # 역할 · 권한 · 쓴 기록을 출력한다
# hr ['STAFF:QUERY', 'PAY:QUERY'] ['STAFF:QUERY']
# guest ['NEWS:QUERY'] []          ← 기록에 없는 역할은 빈 리스트
```

- 거부 줄 출력 모양(예시): `[거부] 99 03:00 kim SALES QUERY - 등록되지 않은 사용자` (이 기록에 없는 예시입니다. 이유는 실습 1-2 함수가 리턴한 `reason` 입니다.)

## 응용 1-1 · 기록 재판정과 미사용 권한 찾기

<h2>이런 상황이 있습니다</h2>

- 보안 담당이 「RBAC 를 그때 켰다면 무엇이 막혔을지」 숫자로 알고 싶어 합니다. 막혀야 할 것이 막히는지와 정상 업무가 막히지 않는지를 모두 봐야 합니다.
- 같은 기록으로 「매트릭스의 ○ 중 실제로 쓰이지 않는 것」도 찾아 달라고 합니다. 쓰이지 않는 권한은 줄일 후보지만, 하루 기록에 안 보였다고 모두 지우면 정상 업무가 막힐 수 있습니다.
- 실제 회사에서는 새 규칙을 켜기 전에 과거 기록에 적용해 보고 결과를 숫자로 보고합니다.
- 이 점검을 정해진 때마다(예: 한 달에 한 번) 돌려 「쓰이지 않은 권한 리스트」를 만들고, 그 역할을 맡은 사람(담당자)이 확인한 뒤 권한을 거둬들입니다(회수).

<h2>할 일</h2>

1. `access_log.py` 와 `apply1-1_audit.py` 를 만듭니다(3.1).
2. `apply1-1_audit.py` 의 <mark>단계 1: 재판정 반복문</mark>(건수 세기 · 거부 출력 · 쓴 권한 모으기)과 <mark>단계 2: 미사용 점검</mark>(쓰이지 않은 권한 출력)를 직접 씁니다.
3. 실행해서 <mark>거부된 기록</mark>, <mark>사용자별 허용 · 거부 건수</mark>, <mark>쓰이지 않은 권한</mark>을 읽습니다.
4. 쓰이지 않은 권한 중 <mark>줄일 것과 남길 것</mark>을 이유와 함께 나눕니다.

<h3><code>apply1-1_audit.py</code></h3>

```python exercise
from rbac import check_permission, ROLES, USERS                  # 판정 함수와 역할 · 사용자 정보를 불러온다
from access_log import LOG                                       # access_log.py 의 기록 리스트를 불러온다

allowed = 0                                                      # 허용 건수
denied = 0                                                       # 거부 건수
counts = {}                                                      # "사용자 허용" · "사용자 거부" → 건수
used = {}                                                        # 역할 → 실제로 쓴 권한 리스트

# ← 단계 1 재판정: 기록을 하나씩 다시 판정하며 건수와 쓴 권한 모으기
# 1. LOG 에서 (번호, 시각, 사용자, 자원, 행위)를 하나씩 꺼낸다
# 2. check_permission 으로 판정해 is_allowed, reason 으로 나눠 받는다
# 3. is_allowed 이면 allowed 를 1 늘리고, counts 의 "사용자 허용" 을 1 늘리고(키를 count_key 에, 지금까지 센 수를 old_count 에 담은 뒤 old_count + 1 로 다시 적는다), 그 사용자의 역할을 role 에 담는다
# 4. 같은 허용 기록에서, used 에 role 이 아직 없으면 used[role] = [] 로 빈 리스트를 먼저 만들고,
#    used[role] 리스트에 "자원:행위" 문자열을 추가한다
# 5. 아니면 denied 를 1 늘리고, "[거부]" 와 번호 · 시각 · 사용자 · 자원 · 행위 · 이유를 출력하고,
#| for log_id, time, user, resource, action in LOG:
#|     is_allowed, reason = check_permission(user, resource, action)
#|     if is_allowed:
#|         allowed = allowed + 1
#|         count_key = user + " 허용"
#|         old_count = counts.get(count_key, 0)
#|         counts[count_key] = old_count + 1
#|         role = USERS[user]["role"]
#|         if role not in used:
#|             used[role] = []
#|         used[role].append(f"{resource}:{action}")
#|     else:
#|         denied = denied + 1
#|         print("[거부]", log_id, time, user, resource, action, "-", reason)
#|         count_key = user + " 거부"
#|         old_count = counts.get(count_key, 0)
#|         counts[count_key] = old_count + 1
#    counts 의 "사용자 거부" 를 같은 방법(count_key · old_count)으로 1 늘린다

print("허용", allowed, "거부", denied)                           # 전체 건수를 출력한다
print(counts)                                                    # 사용자별 건수를 출력한다

# ← 단계 2 미사용 점검: 쓰이지 않은 권한 출력하기
# 6. ROLES 에서 역할과 권한 리스트를 하나씩 꺼낸다
# 7. 그 리스트의 권한을 하나씩 꺼내, used.get(역할, []) 에 없으면 "쓰이지 않음", 역할, 권한 을 출력한다
#| for role, permissions in ROLES.items():
#|     for permission in permissions:
#|         if permission not in used.get(role, []):
#|             print("쓰이지 않음", role, permission)
```

- 키는 `user + " 허용"` 처럼 사용자 이름과 문자열을 합쳐 만듭니다. 문자열과 문자열은 `+` 로 이어 붙입니다(`"seoyeon" + " 허용"` 은 `seoyeon 허용`).
- `for log_id, time, user, resource, action in LOG:` 처럼 반복문의 이름은 기록 한 줄의 값 개수(다섯 개)만큼 쓰고, 아래 코드에서는 같은 이름을 씁니다.
- 거부 줄은 `print("[거부]", log_id, time, user, resource, action, "-", reason)` 모양으로 출력합니다.
- `used.get(role, [])` 는 그 역할이 기록에 한 번도 없을 때 빈 리스트를 리턴합니다. 그러면 그 역할의 권한은 모두 「쓰이지 않음」이 됩니다.
- 거부된 기록은 쓴 권한으로 모으지 않습니다. 거부된 요청은 권한을 쓴 것이 아니기 때문입니다.
- 딕셔너리 안에 리스트를 만들어 쌓는 모양은 이렇습니다: `if role not in used:` 다음 줄에 `used[role] = []` 로 빈 리스트를 먼저 만들고, 그다음 줄에 `used[role].append(값)` 으로 추가합니다(`.append` 는 리스트 끝에 값 하나를 붙입니다).
- 코드는 `# ← 단계 1` 주석 아래, `print("허용", …)` 줄 **위**에 씁니다. 단계 2 코드는 `# ← 단계 2` 주석 아래에 씁니다. 들여쓰기 구조는 아래와 같습니다.

```
for … in LOG:                  # 단계 1: 들여쓰기 없음
    is_allowed, reason = …             # 4칸
    if is_allowed:                     # 4칸
        …                      # 허용일 때: 8칸 (그 안의 if role not in used: 안쪽은 12칸)
    else:                      # 4칸
        …                      # 거부일 때: 8칸

for … in ROLES.items():        # 단계 2: 들여쓰기 없음
    for … in …:                # 4칸
        if …:                  # 8칸
            print(…)           # 12칸
```

- 맞게 썼다면 단계 1 끝에 `허용 7 거부 8` 이 나오고, 단계 2 에서 `쓰이지 않음` 줄이 7개 나옵니다.

<h2>순서</h2>

1. **[터미널]** 위치가 `…/access_control` 인지 확인합니다. 아니면 그 폴더로 들어갑니다.
   ```bash
   pwd
   ```
   - 명령 풀이: `pwd` 지금 있는 폴더의 위치를 보여 줌
   - 결과가 `…/access_control` 로 끝나지 않으면 `cd access_control` 로 들어갑니다(`network-study-notes` 에서 시작했다면).
2. **[VS Code]** `access_log.py` 와 `apply1-1_audit.py` 를 만들고 각각 붙여 넣습니다.
   - **VS Code 에서 만들기**: 파일마다 아래 네 가지를 반복합니다.
     1. VS Code 왼쪽 목록에서 `access_control` 폴더를 클릭해 선택합니다(선택하지 않으면 다른 폴더에 만들어집니다).
     2. 목록 위쪽의 **새 파일**(New File, 파일 모양에 `+`) 아이콘을 누릅니다.
     3. 이름 칸에 파일 이름을 입력하고 Enter 를 누릅니다. 이름은 차례로 `access_log.py` · `apply1-1_audit.py` 입니다.
     4. 열린 파일에 위 코드 상자의 내용을 복사해 붙여 넣고 저장합니다.

<!-- checklist optional -->
- [ ] `access_control` 폴더 바로 아래에 `access_log.py` 를 만들어 붙여 넣고 저장했다
<!-- /checklist -->

3. **[VS Code]** `apply1-1_audit.py` 의 `# ←` 아래 단계 1 과 단계 2 를 직접 씁니다. 실습 1-2 의 `exercise1-2_run.py` 반복문과 건수 세기, 3.1 의 권한 대조 그림을 떠올립니다.

<!-- checklist optional -->
- [ ] `apply1-1_audit.py` 를 만들고 단계 1 · 단계 2 를 직접 써서 저장했다
<!-- /checklist -->

4. **[터미널]** 실행합니다.
   ```bash
   python apply1-1_audit.py
   ```
   - 명령 풀이: `python` 파이썬으로 파일을 실행 · `apply1-1_audit.py` 실행할 파일

<!-- checklist optional -->
- [ ] `python apply1-1_audit.py` 를 실행해 `허용 7 거부 8` 과 `쓰이지 않음` 일곱 줄이 나왔다
<!-- /checklist -->

5. 거부된 번호를 기록에서 수상해 보이는 번호(새벽 3 · 4 · 5번, 낮의 12 · 14 · 15 · 16 · 17번)와 비교합니다. 2번은 로그인 줄이라 3.1 의 기록에서 뺐습니다.
   - 이 결과를 보고 왜 그렇게 판정되는지 생각해 봅니다.
6. 나온 「쓰이지 않음」 줄마다 실습 1-1 레슨 1.3 의 매트릭스와 계정 설명을 보고 「하루 기록에 없었을 뿐 필요한 권한」인지 「필요 없는 권한」인지 나눕니다.
   - 이 결과를 보고 왜 그렇게 판정되는지 생각해 봅니다.
7. **[생각해 보기]** 아래 질문을 살펴보고, 남기고 싶은 고민과 확인한 결과는 블로그 글에 적어도 좋습니다.
   - (가) [핵심 질문] 실행한 출력에서 허용 · 거부가 각각 몇 건이고 거부된 번호가 무엇인지 적어 주세요. 또 점수로 판단하던 방식은 낮의 12 · 14 ~ 17번을 막지 못했는데 RBAC 는 막은 이유를, 두 방식이 무엇을 보고 판정하는지 비교해 설명해 주세요.
   - (나) [핵심 질문] 이 결과만으로 「RBAC 를 켜면 정상 업무는 막히지 않는다」고 말할 수 있나요? 이 기록으로 확인되는 것, 확인되지 않는 것, 기록이 하루치뿐이라서 생기는 한계를 적어 주세요.
   - (다) [핵심 질문] 실습 1-1 (나)를 했다면 거기서 필요 이상이라고 고른 ○ 는 이 기록에서도 쓰이지 않았나요? (하지 않았다면 쓰이지 않은 권한 가운데 하나를 골라도 됩니다.) 쓰이지 않은 권한 가운데 줄일 것 하나와 남길 것 하나를 고르고 각각 이유를 적어 주세요(`auditor` 는 사용자가 없어 전부 쓰이지 않음으로 나오므로 이 역할은 빼고 고릅니다).

<!-- checklist optional -->
- [ ] 위 질문에 대한 생각을 정리했다
<!-- /checklist -->

<!-- answer: 11|응용 1-1 정답 -->

## 응용 1-1 정리

<section class="practice-debrief">

권한표를 바꾸기 전에 이미 지나간 요청을 다시 판정하면 새 규칙이 누구의 일에 영향을 주는지 가늠할 수 있습니다.

같은 기록에 권한 판정 함수를 적용하고 역할별로 사용된 권한을 모았습니다. 역할표에는 있는데 사용 목록에는 없는 항목 하나를 골라 보세요. 지금 확인한 사실은 관찰한 기간에 그 권한의 사용 기록이 없었다는 것입니다.

**더 생각해 보기**

분기 말에만 쓰는 권한이라면 어떤 기간의 기록을 더 보고 회수 여부를 결정할까요?

</section>

<details>
<summary>사용한 코드와 용어 찾아보기</summary>

<!-- page-figure -->

| 하려는 일 | 코드 · 말 |
|---|---|
| 지난 기록에 새 규칙 적용 | 기록 재판정(replay): `for … in LOG:` 안에서 `check_permission(…)` |
| 키별 건수 세기 | `old_count = counts.get(키, 0)` → `counts[키] = old_count + 1` |
| 역할별 사용 모으기 | 같은 반복문에서 `used[role].append(f"{resource}:{action}")` |
| 쓰이지 않은 권한 | 역할의 권한 중 `used.get(role, [])` 에 없는 것 |

</details>

- 응용 1-1 파일을 깃허브에 올리려면 「문제 해결 과정을 블로그에 기록하기」의 올리기 순서를 한 번 더 합니다.

---

<!-- learn:answers -->
