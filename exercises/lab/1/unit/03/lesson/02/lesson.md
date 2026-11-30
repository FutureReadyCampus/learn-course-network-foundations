---
id: lab1-u03-l02
title: 실습 3-1 · 권한 현황 리스트 만들기
render: markdown
source:
  repository: FutureReadyCampus/learn-missions
  path: network/086_day04_am_access_review.md
  mission_id: GichanSource.m3-1029-am-access-review
  commit: 61cf07917bdf13aa2571a551160363c425443504
---

# 실습 3-1 · 권한 현황 리스트 만들기

## 목표: 권한 현황 리스트

> **이번 실습에 들어온 일**
>
> A사 관제 담당(시스템과 기록을 지켜보며 이상한 일을 찾는 사람)이 보낸 메시지:
> 「지난주에 감사팀이 물었습니다. "지금 우리 회사에서 누가 어떤 권한을 갖고 있나요?" 저는 사용자 파일, 역할 파일, 예외 파일을 하나씩 열어 맞춰 보느라 오래 걸렸고, 그래도 빠뜨린 것이 없는지 자신이 없었습니다.
>
> 판정 함수(Unit 1 의 `check_permission`)는 요청이 올 때 허용인지 거부인지는 잘 가려 줍니다. 하지만 권한이 지금 어떻게 부여돼 있는지를 한곳에서 보여 주지는 않습니다. 먼저 누가 어떤 권한을 어떤 방법(역할 · 예외)으로 갖고 있는지 한곳에서 볼 수 있는 리스트를 만들어 주세요.」
> - **감사팀**은 회사 일이 정해진 규칙대로 되고 있는지 따로 살펴보는 팀입니다. 시험 감독이 규칙대로 시험을 치는지 지켜보는 것과 비슷해서, 「누가 무엇을 할 수 있나」를 물으면 바로 보여 줄 수 있어야 합니다.
> - **왜 중요한가**: 지금은 누가 어떤 권한을 갖고 있는지 파일 세 개를 열어 직접 맞춰 봐야 해서, 빠뜨린 권한이 있어도 알 수 없습니다. 리스트 하나로 모으면 ① 감사팀이 물을 때 바로 보여 줄 수 있고 ② 필요 없는 권한을 찾아 정리할 수 있습니다. 실습 3-2 의 점검도 이 리스트에서 시작합니다.
> - 이 실습에서 하는 일: 현황 리스트를 만드는 함수 `build_access_list` 를 `review_list.py` 에 만듭니다. 대부분은 미리 채워 두었고, 리스트에 권한을 더하는 두 줄(①·②)만 직접 씁니다.
> - 끝나면 확인할 것: 전체 건수와 예외 건수, 권한이 없는 사용자의 이유. 고민한 기준은 두 핵심 실습 뒤 블로그에 기록합니다.

## 지난 Unit 흐름 복습

1. **Unit 1 권한 정하기**: 사용자 파일 `config/users.json` 과 역할 파일 `config/roles.json` 을 만들고, 판정 함수 `check_permission` 과 최종 판정 함수 `evaluate_access` 를 만들었습니다. 허용 리스트에 없으면 모두 거부하고, 퇴사한 사용자도 모두 거부합니다.
2. **Unit 1 · 기간이 정해진 예외**: 기간을 정해 따로 허용한 권한 다섯 건이 `config/exceptions.json` 에 있습니다. 만료 시각이 지나면 그 예외로는 허용되지 않습니다.
3. **Unit 2 권한 주기**: 요청서를 접수하고 승인 · 반려한 뒤, 승인된 요청에만 예외 권한을 주었습니다.
4. **이번 Unit 3 권한 점검하기**: 이렇게 준 권한이 지금 어떻게 남아 있는지 모아 보고, 필요 없어진 것을 찾습니다.

## 왜 접근 점검이 필요한가

1. 권한은 **부여할 때는 절차를 거치지만, 회수할 때(거둘 때)는 아무도 확인하지 않는** 일이 많습니다. 열쇠를 나눠 줄 때는 명단에 적지만, 돌려받는 일은 잊기 쉬운 것과 같습니다. 그래서 퇴사, 부서 이동(예: 영업팀에서 재무팀으로 옮겨 하는 일이 바뀜), 프로젝트 종료가 지나도 권한이 그대로 남습니다.
2. 실제 업무에 필요한 것보다 많은 권한을 가진 상태를 **과다권한**(over-privilege · 오버 프리빌리지)이라고 합니다. 누가 비밀번호를 훔쳐 그 계정으로 들어오면(계정 탈취), 그 계정이 가진 권한을 모두 쓸 수 있습니다. 그래서 권한이 많을수록 피해도 커집니다.
3. 이런 일을 막으려고 정해진 때마다 부여된 권한을 살펴보고 필요 없는 것을 가려냅니다. 이 일을 **접근 점검**(access review · 액세스 리뷰)이라고 합니다. 더 알고 싶으면 AI 에게 「회사에서 접근 점검을 왜 하는지 중학생에게 설명하듯 알려 줘」라고 물어보세요.
4. 점검은 이 실습에서 만드는 현황 리스트에서 시작합니다. 실습 3-2 에서는 먼저 파일에 적힌 사실(퇴사 · 만료)로 걸러 내고(핵심 준비 레슨에서 만든 `review_rules.py`), 남은 권한 가운데 오래 안 쓴 것을 사용 이력으로 찾습니다.

## 1.1 현황 리스트의 한 건

- 현황 리스트의 **한 건은 사용자 한 명의 권한 하나**이고, 딕셔너리로 적습니다. 같은 사용자가 권한을 세 개 가졌으면 세 건입니다. 코드에서는 이 한 건을 `entry`(엔트리)라고 부릅니다.
- **키**(key)는 딕셔너리에서 값을 찾는 이름입니다. 예를 들어 `entry["user"]` 라고 쓰면 키 `user` 에 짝지어 둔 값 `"seoyeon"` 이 나옵니다. 한 건의 키는 아래와 같습니다.

| 키 | 뜻 | 값의 예 |
|---|---|---|
| `user` | 권한을 가진 사용자 | `"seoyeon"` |
| `permission` | 권한 (`자원:행위`, 예: 영업 실적 조회) | `"SALES:QUERY"` |
| `source` | 어떻게 받았나 | `"역할 sales"` · `"예외 1번"` |
| `employed` | 재직 여부 (지금 회사에 다니면 `True`) | `True` · `False` |
| `expires` | 예외의 만료 시각 (**예외로 받은 권한에만 있음**) | `"2026-10-22 18:00"` |

- 사용자 가운데 `batch-night` 은 사람이 아니라 밤마다 자동으로 돌며 하루치 숫자를 모아 합계를 내는(집계) 프로그램이 쓰는 계정입니다(`employed` 는 `True` 로 둡니다).
- 권한을 받는 방법은 두 가지입니다.

| 받는 방법 | 들어오는 권한 | 적힌 파일 |
|---|---|---|
| **역할** | 그 역할의 권한 리스트 모두 | `config/roles.json` |
| **예외** | 기간이 정해진 권한 한 건 | `config/exceptions.json` |

<figure class="page-figure"><img src="assets/f01.svg" alt="build_access_list 는 역할로 받은 권한과 예외로 받은 권한을 한 리스트로 모은다"></figure>

**문법 상자 · 직접 쓰는 곳의 모양** (예시 값 · 읽기만 합니다)

`+` 로 리스트 두 개를 이으면 두 리스트의 값이 차례로 들어 있는 새 리스트가 됩니다. 값 하나를 뒤에 더할 때는 `.append(값)` 을 씁니다.

```python
first_list = ["QUERY", "CHANGE"]                                  # 첫째 리스트
second_list = ["SETTLE"]                                         # 둘째 리스트
first_list = first_list + second_list                            # 이은 리스트를 first_list 에 다시 담는다
print(first_list)                                                # first_list 가 길어진 것을 출력한다

first_list.append("DELETE")                                      # 값 하나를 맨 뒤에 더한다
print(first_list)                                                # 하나 더 길어진 것을 출력한다
```

실행 결과:

```
['QUERY', 'CHANGE', 'SETTLE']
['QUERY', 'CHANGE', 'SETTLE', 'DELETE']
```

- `first_list + second_list` 만 쓰면 이은 리스트가 어디에도 담기지 않고 버려집니다. 앞에 `first_list =` 를 붙여야 길어진 리스트가 남습니다.
- ① 은 이 상자의 첫째 모양(리스트 + 리스트), ② 는 둘째 모양(`.append`)입니다.

## 실습 3-1 · 역할·예외 합친 권한 현황 만들기

<h2>이런 상황이 있습니다</h2>

- **지금은**: 누가 어떤 권한을 갖고 있는지 알려면 사용자 파일, 역할 파일, 예외 파일을 따로따로 열어 맞춰 봐야 합니다. 퇴사자나 만료된 예외가 섞여 있어도 한눈에 보이지 않습니다.
- **그래서 만드는 것**: `build_access_list` 입니다. 사용자마다 역할로 받은 권한 리스트(미리 채운 `role_entries`)를 모으고, 예외로 받은 권한도 한 건씩 만들어 하나의 리스트로 리턴합니다. 건마다 어떻게 받았는지(`source`)와 재직 여부(`employed`)를 적습니다. 꺼내고 만드는 줄은 미리 써 두었고, 만든 것을 `access_list` 에 더하는 두 줄이 빠져 있습니다.
- **실행하면**: 단계 1은 현황 리스트를 한 줄씩 출력하고, 단계 2는 사용자별 권한 개수를 출력합니다.
- **현업에서는**: 접근 점검 도구도 먼저 「누가 어떤 권한을 어떤 방법(역할 · 예외)으로 갖고 있나」 현황 리스트부터 뽑습니다.

<h2>할 일</h2>

1. `access_control` 폴더(작업 폴더 `network-study-notes/access_control`) 바로 아래에 `review_list.py` 와 `exercise3-1_run.py` 두 파일을 만들고, `review_list.py` 의 `# ←` 가 있는 <mark>두 곳</mark>(① · ②)을 한 줄씩 채웁니다.
2. 채우기 <mark>전과 후</mark>에 실행해서 <mark>부여돼 있는 권한 현황</mark>(단계 1: 현황)과 <mark>사용자별 권한 개수</mark>(단계 2: 점검)를 비교합니다.

<h3><code>review_list.py</code></h3>

```python exercise
from rbac import USERS, ROLES                                    # rbac.py 의 사용자 · 역할 딕셔너리를 불러온다
from exception_policy import EXCEPTIONS                          # exception_policy.py 의 예외 리스트를 불러온다


def role_entries(user, info):                                    # 사용자 이름과 그 사용자의 정보 딕셔너리를 받는 함수
    """사용자 한 명이 역할로 받은 권한을 현황의 권한 한 개씩 만들어 리스트로 리턴한다.
    현재 갖고 있는 권한을 정리하기 시작할 때 쓴다.
    """
    role = info["role"]                                          # 그 사용자의 역할을 꺼낸다
    entries = []                                                 # 역할로 받은 권한을 담을 빈 리스트
    for permission in ROLES.get(role, []):                       # 역할의 권한을 하나씩 꺼낸다(역할 파일에 없는 역할이면 빈 리스트)
        entry = {                                                # 현황의 권한 한 건을 만든다
            "user": user,                                        # 사용자
            "permission": permission,                            # 권한
            "source": f"역할 {role}",                              # 받은 방식
            "employed": info["employed"],                        # 재직 여부
        }
        entries.append(entry)                                    # 리스트에 추가한다
    return entries                                               # 역할로 받은 권한 리스트를 리턴한다


def build_access_list():                                         # 지금 부여돼 있는 권한을 모두 모아 리스트로 만드는 함수
    """부여된 권한을 사용자별 · 권한별 리스트로 모은다.
    정기 점검을 시작할 때 누가 무엇을 갖고 있는지 정리하는 데 쓴다.
    """
    access_list = []                                             # 현황을 담을 빈 리스트
    for user, info in USERS.items():                             # 사용자를 한 명씩 꺼낸다
        role_list = role_entries(user, info)                     # 그 사용자가 역할로 받은 권한 리스트를 만든다
        # ① access_list 와 role_list 를 + 로 이은 리스트를 access_list 에 다시 담는다   # ← 이 주석 바로 아래 줄에 씁니다 (8칸)
#|         access_list = access_list + role_list

    for exception in EXCEPTIONS:                                 # 예외를 하나씩 꺼낸다
        user = exception["user"]                                 # 예외를 받은 사용자 이름을 꺼낸다
        user_info = USERS[user]                                  # 그 사용자의 정보 딕셔너리를 꺼낸다
        exception_id = exception["id"]                           # 예외 번호를 꺼낸다
        source_text = f"예외 {exception_id}번"                      # 받은 방식 문자열을 만든다
        entry = {                                                # 현황의 권한 한 건을 만든다
            "user": user,                                        # 사용자
            "permission": exception["permission"],               # 권한
            "source": source_text,                               # 받은 방식
            "employed": user_info["employed"],                   # 재직 여부
        }
        entry["expires"] = exception["expires"]                  # 예외에만 있는 만료 시각 키를 추가한다
        # ② access_list 에 entry 를 추가한다 (.append)   # ← 이 주석 바로 아래 줄에 씁니다 (8칸)
#|         access_list.append(entry)

    return access_list                                           # 현황을 리턴한다
```

- 주석 줄은 그대로 두고, **각 주석 바로 아래 줄**에 씁니다. ① · ② 는 모두 `for` 안쪽 줄이라 8칸(Tab 키 두 번)에서 시작합니다. `role_entries` 와 나머지 줄은 미리 채워 두었으니 그대로 둡니다.
- 미리 채운 `for user, info in USERS.items():` 는 딕셔너리에서 키와 값을 한 쌍씩 꺼냅니다. `user` 에 사용자 이름(키)이, `info` 에 그 사용자의 정보 딕셔너리(값)가 차례로 들어갑니다.

<h3>직접 쓰는 곳</h3>

| 빈칸 | 쓰는 줄 | 들여쓰기 |
|---|---|---|
| ① | 역할 권한 리스트를 이어 붙여 다시 담기 (`+`) | 8칸 |
| ② | 예외 한 건을 리스트에 추가 (`.append`) | 8칸 |

- ① 확인: ① 만 쓰고 실행하면 `부여돼 있는 권한 9 건` 과 역할로 받은 권한 아홉 줄이 나와야 합니다. 막히면: 문법 상자의 `first_list = first_list + second_list` 에서 `first_list` 를 `access_list` 로, `second_list` 를 `role_list` 로 바꿉니다.
- ② 확인: ② 까지 쓰고 실행하면 `부여돼 있는 권한 14 건` 이 나와야 합니다. 10 건이면 ② 를 4칸에 써서 `for` 밖으로 나간 것입니다. 막히면: 문법 상자의 `first_list.append("DELETE")` 에서 `first_list` 를 `access_list` 로, `"DELETE"` 를 `entry` 로 바꿉니다.
- 채우기 전에 실행해도 오류 없이 돌아가지만 `부여돼 있는 권한 0 건` 과 빈 딕셔너리 `{}` 가 나옵니다. 권한을 만들기만 하고 `access_list` 에 하나도 더하지 않았기 때문입니다.

<h3><code>exercise3-1_run.py</code></h3>

그대로 붙여 넣습니다. 학생이 쓰는 줄은 없습니다. 단계 1은 현황을 한 줄씩 출력하고, 단계 2는 사용자별 권한 개수를 셉니다.

```python
from review_list import build_access_list                        # 방금 만든 현황 함수를 불러온다

access_list = build_access_list()                                # 지금 부여돼 있는 권한 현황을 만든다

print("--- 단계 1: 현황 - 부여돼 있는 권한", len(access_list), "건")   # 단계 1 시작을 알리는 줄
for entry in access_list:                                        # 현황의 권한을 한 건씩 꺼낸다
    print(entry["user"], entry["permission"], "<-", entry["source"], "| 재직", entry["employed"])   # 사용자 · 권한 <- 출처 | 재직 여부를 출력한다

print("--- 단계 2: 점검 - 사용자별 권한 개수")                     # 단계 2 시작을 알리는 줄
counts = {}                                                      # 사용자 → 권한 개수를 담을 빈 딕셔너리
for entry in access_list:                                        # 현황의 권한을 한 건씩 꺼낸다
    count_key = entry["user"]                                    # 세는 기준이 되는 키
    old_count = counts.get(count_key, 0)                         # 그 키의 지금까지 센 수(처음이면 0)
    counts[count_key] = old_count + 1                            # 1 늘려서 다시 적는다
print(counts)                                                    # 사용자별 개수를 출력한다
```

<h2>순서</h2>

1. **[VS Code]** 파일을 만들고 각각 붙여 넣습니다. 파일마다 아래 세 가지를 반복합니다.
   1. VS Code 왼쪽 목록에서 `access_control` 폴더를 오른쪽 클릭 › **New File** 을 누릅니다(다른 폴더를 오른쪽 클릭하면 그 폴더에 만들어집니다).
   2. 이름 칸에 파일 이름을 입력하고 Enter 를 누릅니다. 이름은 차례로 `review_list.py` · `exercise3-1_run.py` 입니다.
   3. 열린 파일에 같은 이름의 코드 상자(**`review_list.py`** 상자 · **`exercise3-1_run.py`** 상자) 내용을 복사해 붙여 넣고 저장합니다.

<!-- checklist -->
- [ ] `access_control` 폴더에 `review_list.py` 를 만들고 코드 상자 내용을 붙여 넣은 뒤 저장했다
- [ ] `access_control` 폴더에 `exercise3-1_run.py` 를 만들고 코드 상자 내용을 붙여 넣은 뒤 저장했다
<!-- /checklist -->

2. **[터미널]** `pwd` 의 결과가 `access_control` 로 끝나는지 확인하고, **채우기 전에** 한 번 실행합니다. `부여돼 있는 권한 0 건` 이 나오면 파일은 제대로 만든 것입니다.
   ```bash
   pwd
   python exercise3-1_run.py
   ```
   - 명령 풀이: `pwd` 지금 위치 확인 · `python` 파이썬으로 파일을 실행 · `exercise3-1_run.py` 실행할 파일
3. **[VS Code]** `review_list.py` 의 `# ←` 두 곳(① · ②)을 채웁니다. 1.1 의 그림과 문법 상자를 보고 씁니다.

<!-- checklist -->
- [ ] `review_list.py` 의 빈칸 ①·② 를 채우고 저장했다
<!-- /checklist -->

4. **[터미널]** 다시 실행합니다. 출력은 두 단계입니다. 단계 1은 `부여돼 있는 권한 N 건` 한 줄과 현황 리스트이고, 단계 2는 사용자별 권한 개수 딕셔너리 한 줄입니다.
   ```bash
   python exercise3-1_run.py
   ```

<!-- checklist -->
- [ ] `python exercise3-1_run.py` 를 실행해 `부여돼 있는 권한 14 건` 과 사용자별 개수 줄이 나왔다
<!-- /checklist -->

5. 출력의 전체 건수와 예외 건수, 권한이 없는 사용자의 이유를 확인합니다. 핵심 실습을 모두 마친 뒤 블로그 기록에서 실제 고민한 기준을 근거와 함께 적습니다.
   - (가) [핵심 질문] 실행한 출력을 보고, 부여돼 있는 권한이 모두 몇 건인지, 그중 예외로 받은 권한이 몇 건인지, 현황에 권한이 하나도 없는 사용자가 있다면 누구이고 그 이유는 무엇인지 적어 주세요.
     - 현황에 권한이 하나도 없는 사용자는 `config/users.json` 의 사용자와 출력의 사용자를 비교해 찾고, 이유는 그 사용자의 역할이 `config/roles.json` 에 있는지 열어 확인합니다.
   - 응용 질문은 선택입니다. 해 본 경우 결과와 판단 근거를 블로그 글에 덧붙일 수 있습니다.

**확인** — 다시 실행했을 때 `부여돼 있는 권한 14 건` 이 나오고, 마지막 줄이 `{'seoyeon': 3, 'junho': 3, 'gaeun': 3, 'dami': 3, 'batch-night': 2}` 이면 성공입니다. 안 나오면 실습 3-1 하단 바의 ‘정답 보기’ 출력과 한 줄씩 맞춰 보고, 건수가 다르면 위 「직접 쓰는 곳」의 확인을 다시 봅니다.


글감과 연결되는 입력이나 출력 한 줄을 골라 이번 유닛의 블로그 초안에 남깁니다.

<!-- answer: 08|실습 3-1 정답 -->

## 실습 3-1 정리

<section class="practice-debrief">

역할표만 보면 임시 예외로 받은 권한을 놓치고, 예외 목록만 보면 평소에 할 수 있는 일을 놓칩니다.

사용자별로 역할과 예외에서 얻은 권한을 한 목록에 모으고 각 행에 출처를 남겼습니다. 예외 행에만 만료 시각이 붙는지 보면 나중에 어떤 설정을 확인해야 할지도 알 수 있습니다.

**더 생각해 보기**

같은 권한을 역할과 예외 양쪽에서 받은 사람이 있다면 출처 하나를 지워도 접근이 막힐까요?

</section>

<details>
<summary>사용한 코드와 용어 찾아보기</summary>

<!-- page-figure -->

| 하려는 일 | 코드 · 말 |
|---|---|
| 현황의 권한 한 건 | 딕셔너리. 키는 `user` · `permission` · `source` · `employed` |
| 사용자와 정보를 같이 꺼내기 | `for user, info in USERS.items():` |
| 사용자가 역할로 받은 권한 리스트 | `role_list = role_entries(user, info)` (`role_entries` 는 미리 채움) |
| 리스트 이어 붙이기 (①) | `access_list = access_list + role_list` |
| 예외로 받은 권한에만 추가하는 키 | `entry["expires"] = exception["expires"]` |
| 한 건을 리스트에 추가 (②) | `access_list.append(entry)` |

</details>

---
