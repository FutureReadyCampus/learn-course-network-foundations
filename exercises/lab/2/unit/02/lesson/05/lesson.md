---
id: lab2-u02-l05
title: 응용 2-1 · 평소 기준과 알림 기준 정하기
render: markdown
source:
  repository: FutureReadyCampus/learn-missions
  path: network/102_day03_am_baseline_login.md
  mission_id: GichanSource.m4-1104-am-baseline-login
  commit: 61cf07917bdf13aa2571a551160363c425443504
---

# 응용 2-1 · 평소 기준과 알림 기준 정하기

여유가 되면 해 보세요.

## 이번 의뢰: 평소 기준과 알림 기준

> **오늘 들어온 일**
>
> A사 보안 팀장이 보낸 메시지입니다:
> 「로그인 실패 알림을 만들려는데, 한 주소가 하루 동안 로그인에 몇 번 실패하면 알려야 할지 모르겠습니다. 너무 낮아도, 너무 높아도 곤란합니다.
>
> 지난 7일 동안 하루에 로그인에 가장 많이 실패한 주소가 몇 번 실패했는지 표를 드립니다. 하루 평균과 가장 많았던 날의 횟수를 구해서, 알림 기준 숫자를 하나 정해 주세요(정하는 방법은 아래 1.1 에서 설명합니다).」
> - **왜 중요한가**: <mark>「하루 로그인 실패가 몇 번 이상이면 평소보다 많다고 볼 것인가」는 평소를 모르면 정할 수 없습니다.</mark> 평소 기준(baseline, 베이스라인)을 먼저 구해 두면 기준 숫자에 근거가 생기고, 담당자가 바뀌어도 같은 이유로 설명할 수 있습니다.

**먼저 파일 만들기** — 이 응용에서만 쓰는 지난 7일 숫자 파일입니다.

1. **[VS Code]** `anomaly_detection` 폴더에 `baseline_logins.csv` 파일을 만들어 아래 내용을 그대로 붙여 넣습니다.

<h2><code>baseline_logins.csv</code></h2>

하루마다 **로그인에 가장 많이 실패한 주소 한 곳의 실패 횟수**를 적은 연습용 숫자 7개입니다. CSV 는 값을 쉼표로 구분해 적은 텍스트 파일입니다. 첫 줄은 **헤더(header)** 로, 열 이름이 적힌 줄입니다. 둘째 줄부터 한 줄이 하루입니다.

```
date,failed_logins
2026-10-26,2
2026-10-27,3
2026-10-28,1
2026-10-29,4
2026-10-30,2
2026-10-31,3
2026-11-01,2
```

<!-- checklist optional -->
- [ ] `anomaly_detection` 폴더에 `baseline_logins.csv` 를 만들고 코드 상자 내용을 붙여 넣은 뒤 저장했다
<!-- /checklist -->

2. **[터미널]** `anomaly_detection` 폴더에서 줄 수를 확인합니다.
   ```bash
   python - <<'PY'
   from pathlib import Path

   rows = Path("baseline_logins.csv").read_text(encoding="utf-8").splitlines()
   print(len(rows))
   PY
   ```
   - 파일 전체를 읽어(`read()`) 줄마다 나눈(`splitlines()`) 뒤, 그 줄이 몇 개인지 셉니다(`len`).
   - <mark>`8`(헤더 줄 포함)이 나와야</mark> 합니다. 다르면 줄이 빠졌거나 빈 줄이 들어간 것이니 다시 붙여 넣습니다.

<!-- checklist optional -->
- [ ] 2번의 확인 명령을 실행해 `8` 이 나왔다
<!-- /checklist -->

## 왜 평소 기준이 먼저 필요한가

1. 실습 2-3에서는 팀장이 정해 준 알림 기준 5번을 그대로 썼습니다. <mark>이번에는 그 5번이 어디서 나왔는지, 세어 낸 숫자가 「많은가?」를 판단할 기준을 직접 구합니다.</mark>
2. 판단하려면 비교할 **평소**가 있어야 합니다. <mark>평소를 모르고 정한 기준에는 두 가지 문제가 생깁니다.</mark>

   | 기준이 | 생기는 문제 |
   |---|---|
   | 너무 낮으면 | 평범한 날에도 알림이 발생해서, **담당자가 알림을 무시하게 됩니다.** |
   | 너무 높으면 | 누군가 비밀번호를 계속 바꿔 가며 로그인을 시도해도 **알림이 나지 않습니다.** |

3. 그래서 **지난 며칠의 숫자(평소 기준)** 를 먼저 구하고, <mark>거기서 알림 기준 숫자를 정합니다.</mark>

## 1.1 평소 기준과 알림 기준

| 말 | 뜻 | 이 응용의 예 |
|---|---|---|
| 평소 기준(baseline, 베이스라인) | 지난 7일에 실제로 나온 숫자들 | 지난 7일 표의 숫자 7개(하루마다 주소 하나가 가장 많이 실패한 횟수) |
| 임계값(threshold, 쓰레숄드) | 한 주소의 하루 로그인 실패 횟수가 이 숫자 이상이면 알리기로 정한 숫자 | 5번(평소 기준의 최댓값 4 에 1 을 더함) |
| 알림(alert, 얼럿) | 한 주소의 하루 로그인 실패 횟수가 임계값 이상일 때 담당자에게 먼저 확인해 달라고 보내는 통지 | 한 주소가 하루에 로그인에 5번 이상 실패함 |

지난 7일의 숫자는 이렇게 생겼습니다(연습용 숫자입니다).

| 날짜 | 하루 최다 로그인 실패 횟수 |
|---|---|
| 10/26 | 2 |
| 10/27 | 3 |
| 10/28 | 1 |
| 10/29 | 4 |
| 10/30 | 2 |
| 10/31 | 3 |
| 11/1 | 2 |

| 값 | 구하는 법 | 알려 주는 것 |
|---|---|---|
| **평균** | 7개 숫자를 모두 더해 7로 나눕니다 | 하루에 보통 몇 번인지 |
| **최댓값** | 7개 중 가장 큰 숫자입니다 | 가장 많았던 날이 몇 번인지 |

- 이 수업에서는 **최댓값보다 1 큰 숫자**를 알림 기준으로 삼습니다. <mark>지난 7일의 최댓값은 4번이므로 알림 기준은 5번입니다.</mark> 5번은 지난 7일에 한 번도 없었던 횟수라서, 평소에는 알림이 발생하지 않습니다.
- 「5번 이상」은 <mark>5번 · 6번 · 7번 …을 모두 포함합니다.</mark>
- 이번에 정한 기준은 이 규칙에서 나온 값 하나로 **고정**하고, 값을 바꿔 가며 비교하지 않습니다.

<h2>판다스 문법 상자 — CSV 파일을 표로 읽기</h2>

**<mark>`pd.read_csv(파일 이름)`</mark> 은 쉼표로 나뉜 CSV 파일을 열어 표로 만듭니다. 첫 줄은 헤더(열 이름)가 되고, 둘째 줄부터 한 줄이 한 행이 됩니다**

CSV 파일 안은 이렇게 생겼고(왼쪽), 읽으면 표가 됩니다(오른쪽). 실습 2-1에서 `pd.read_json` 으로 JSON 파일을 표로 읽은 것과 같은 일을 CSV 로 합니다.

| CSV 파일의 줄 | 표에서의 모양 |
|---|---|
| `date,failed_logins` | 헤더(열 이름 두 개): `date` · `failed_logins` |
| `2026-10-26,2` | 0번 행: `date` 가 2026-10-26, `failed_logins` 가 2 |
| `2026-10-27,3` | 1번 행: `date` 가 2026-10-27, `failed_logins` 가 3 |

```python
import pandas as pd                         # 판다스를 pd 라는 짧은 이름으로 불러온다
daily = pd.read_csv("baseline_logins.csv")  # CSV 파일을 읽어 표로 만든다 — 한 행이 하루

shape = daily.shape                         # 표의 크기를 (행 수, 열 수) 로 구한다
print(shape)                                # (7, 2) — 하루 7개(행), 열 2개
```

실행 결과:

```
(7, 2)
```

위 코드에 이어서 실행하는 다음 코드입니다.

```python
print(daily)  # 표 전체를 출력한다 — 왼쪽 숫자는 판다스가 붙인 행 번호
```

실행 결과:

```
         date  failed_logins
0  2026-10-26              2
1  2026-10-27              3
2  2026-10-28              1
3  2026-10-29              4
4  2026-10-30              2
5  2026-10-31              3
6  2026-11-01              2
```

- 읽는 법: `(7, 2)` 는 **7행 2열**입니다. <mark>하루가 7개(행), 열이 `date` · `failed_logins` 2개라는 뜻입니다.</mark> 왼쪽 숫자 0 ~ 6 은 판다스가 붙인 행 번호입니다.
- 실습 2-1에서 쓴 `pd.read_json` 과 이름만 다르고 쓰는 모양은 같습니다. <mark>파일이 JSON 이면 `read_json`, CSV 면 `read_csv` 를 씁니다.</mark>

<h2>판다스 문법 상자 — 열의 평균 구하기</h2>

**<mark>`열.mean()`</mark> 은 열에 있는 숫자들의 평균을 구합니다**

`daily["failed_logins"]` 는 숫자 7개로 이루어진 열(시리즈)입니다. 여기에 `.mean()` 을 쓰면 평균 숫자 하나를 리턴합니다.

- `mean`(민)은 줄임말이 아니라 영어 단어이고, 통계에서 「평균」을 뜻합니다. 모든 값을 더해 개수로 나눈 값입니다.

| 행 번호 | `daily["failed_logins"]` |
|---|---|
| 0 | 2 |
| 1 | 3 |
| 2 | 1 |
| 3 | 4 |
| 4 | 2 |
| 5 | 3 |
| 6 | 2 |

합은 2 + 3 + 1 + 4 + 2 + 3 + 2 = 17 이고, 17 ÷ 7 = 2.428… 입니다. 이 값을 아래에서 `round` 로 소수 첫째 자리인 2.4 까지만 남깁니다.

```python
import pandas as pd                           # 판다스를 pd 라는 짧은 이름으로 불러온다
daily = pd.read_csv("baseline_logins.csv")    # CSV 파일을 읽어 표로 만든다 — 한 행이 하루

daily_failed_logins = daily["failed_logins"]  # failed_logins 열만 꺼낸다 — 하루 실패 횟수 7개가 나열된 열
average = daily_failed_logins.mean()          # 7개의 평균을 구한다
rounded_average = round(average, 1)           # 소수 첫째 자리까지 반올림한다 (2.428571… → 2.4)
print(rounded_average)                        # 2.4 — 하루 평균 약 2.4번
```

실행 결과:

```
2.4
```

- 읽는 법: `2.4` 는 하루마다 가장 많이 실패한 주소의 실패 횟수 7개를 평균한 값입니다. <mark>하루에 가장 많이 실패한 주소가 보통 약 2.4번 실패했다는 뜻입니다.</mark>
- `round`(라운드)는 판다스가 아니라 파이썬 기본 함수입니다. 영어로 「둥글게 만들다」라는 뜻이고, 숫자를 **반올림**합니다.
- `round(숫자, 1)` 의 `1` 은 소수 몇째 자리까지 남길지입니다. 평균 2.428571… 에서 소수 첫째 자리(4)까지 남기고, 그 아래 자리(2)가 5 보다 작아서 버리면 2.4 가 됩니다.
- 열을 꺼내는 `daily["failed_logins"]` 는 실습 2-1에서 배운 `표["열 이름"]` 과 같습니다.

<h2>판다스 문법 상자 — 열의 최댓값 구하기</h2>

**<mark>`열.max()`</mark> 는 열에 있는 숫자 중 가장 큰 숫자를 구합니다**

- `max`(맥스)는 maximum(맥시멈, 최댓값)의 줄임말입니다.

```python
import pandas as pd                           # 판다스를 pd 라는 짧은 이름으로 불러온다
daily = pd.read_csv("baseline_logins.csv")    # CSV 파일을 읽어 표로 만든다 — 한 행이 하루

daily_failed_logins = daily["failed_logins"]  # failed_logins 열만 꺼낸다 — 하루 실패 횟수 7개가 나열된 열
maximum = daily_failed_logins.max()           # 7개 중 가장 큰 값을 구한다
print(maximum)                                # 4 — 가장 많았던 날이 4번
```

실행 결과:

```
4
```

- 읽는 법: <mark>`4` 는 지난 7일 중 가장 많았던 날이 4번이라는 뜻입니다.</mark> 위 표의 3번 행입니다.

<h2>알아 둘 것 — 열 꺼내기와 평균은 실무에서 한 줄로 씁니다</h2>

위의 두 줄(`daily_failed_logins = daily["failed_logins"]` → `average = daily_failed_logins.mean()`)은 실무에서 아래 한 줄로 자주 씁니다. 같은 일입니다. 이 응용에서는 두 줄로 나눠 쓰고, 이 모양은 읽기만 합니다. Unit 3 실습 3-1에 미리 채운 줄이 이 모양입니다.

```python
import pandas as pd                         # 판다스를 pd 라는 짧은 이름으로 불러온다
daily = pd.read_csv("baseline_logins.csv")  # CSV 파일을 읽어 표로 만든다 — 한 행이 하루

average = daily["failed_logins"].mean()     # 열 꺼내기와 평균을 한 줄로 쓴 모양 — 위 두 줄과 같은 결과
print(average)                              # 2.4285714285714284 — 소수점 아래가 길게 나오는 것은 round 를 쓰지 않았기 때문이다
```

실행 결과:

```
2.4285714285714284
```

<h2>한 장 정리</h2>

| 함수 | 받는 것 | 리턴하는 것 | 직접 쓰는 곳 |
|---|---|---|---|
| `load_daily_failures` | 파일 경로 | 하루가 한 행인 표 | 1번: 파일을 표로 읽기 |
| `average_failures` | 그 표 | 하루 평균 실패 횟수 | 2 · 3번: 열을 꺼내 평균 구하기 |
| `maximum_failures` | 그 표 | 하루 최대 실패 횟수 | 4 · 5번: 열을 꺼내 최댓값 구하기 |
| `make_limit` | 평소 최댓값 | 알림 기준(최댓값 + 1) | 6번: 최댓값에 1을 더해 알림 기준 정하기 |

- **직접 쓰는 곳은 여섯 군데**(번호 1 ~ 6)이고, 함수 네 개 안에 나뉘어 있습니다. 함수마다 1 ~ 2줄만 쓰고, `import` 와 실행 파일은 미리 채웠습니다.

## 응용 2-1 · 평소 기준과 알림 기준 정하기

<h2>이런 상황이 있습니다</h2>

- **지금은**: 로그인 실패가 몇 번이면 알려야 하는지 정해진 숫자가 없습니다.
- **그래서 만드는 것**: `baseline.py` 입니다.
  - 지난 7일 파일을 표로 읽습니다.
  - 하루 평균과 하루 최대를 구합니다.
  - 최대보다 1 큰 숫자를 알림 기준으로 정합니다.
- **실행하면**: 단계 1: 지난 7일 표, 단계 2: 평균, 단계 3: 최대, 단계 4: 알림 기준이 나옵니다.
- **현업에서는**: 알림 규칙을 만들 때는 며칠 치 평소 숫자부터 모아 기준을 정합니다. 근거가 남아 있으면 「왜 5번인가」에 답할 수 있습니다.

<h2>할 일</h2>

1. `anomaly_detection` 폴더에 `baseline.py` · `apply2-1_run.py` **두 파일**을 만들고, `baseline.py` 의 네 함수에서 직접 쓰는 곳을 씁니다.
2. 실행해서 <mark>지난 7일 표</mark>(단계 1), <mark>하루 평균</mark>(단계 2), <mark>하루 최대</mark>(단계 3), <mark>알림 기준</mark>(단계 4)를 읽습니다.

<h3><code>baseline.py</code></h3>

```python exercise
import pandas as pd                 # 판다스를 pd 라는 짧은 이름으로 불러온다

LOGIN_PATH = "baseline_logins.csv"  # 지난 7일의 하루 로그인 실패 횟수 파일 이름


def load_daily_failures(path):      # 파일 경로를 받는 함수
    """지난 7일의 하루 로그인 실패 횟수 파일을 표로 읽는다.
    평소 기준을 만들기 전에 맨 먼저 쓴다.
    """
    # ← 아래를 직접 씁니다 (주석은 두고 각 주석 바로 아래 줄에 씁니다)
    # 1. pd.read_csv 로 path 의 파일을 읽어 daily 에 담는다 (path 는 따옴표 없이 그대로 쓴다)
#|     daily = pd.read_csv(path)
    return daily                    # 하루가 한 행인 표를 리턴한다


def average_failures(daily):        # 표를 받는 함수
    """지난 7일 표 숫자 7개의 평균을 구한다.
    「평소 하루에 몇 번쯤 실패하는가」를 알고 싶을 때 쓴다.
    """
    # ← 아래를 직접 씁니다 (주석은 두고 각 주석 바로 아래 줄에 씁니다)
    # 2. daily 의 "failed_logins" 열을 꺼내 daily_failed_logins 에 담는다
#|     daily_failed_logins = daily["failed_logins"]
    # 3. daily_failed_logins 의 평균을 .mean() 으로 구해 average 에 담는다
#|     average = daily_failed_logins.mean()
    return average                  # 평균을 리턴한다


def maximum_failures(daily):        # 표를 받는 함수
    """하루 최대 로그인 실패 횟수를 구한다.
    「평소 가장 많았던 날」이 얼마나 많았는지 알고 싶을 때 쓴다.
    """
    # ← 아래를 직접 씁니다 (주석은 두고 각 주석 바로 아래 줄에 씁니다)
    # 4. daily 의 "failed_logins" 열을 꺼내 daily_failed_logins 에 담는다
#|     daily_failed_logins = daily["failed_logins"]
    # 5. daily_failed_logins 의 최댓값을 .max() 로 구해 maximum 에 담는다
#|     maximum = daily_failed_logins.max()
    return maximum                  # 최댓값을 리턴한다


def make_limit(maximum):            # 평소 최댓값을 받는 함수
    """평소 최댓값보다 1 큰 숫자를 알림 기준(임계값)으로 정한다.
    이 숫자 이상이면 평소보다 많다고 보고 알릴 때 쓴다.
    """
    # ← 아래를 직접 씁니다 (주석은 두고 각 주석 바로 아래 줄에 씁니다)
    # 6. maximum 에 1 을 더해 limit 에 담는다
#|     limit = maximum + 1
    return limit                    # 알림 기준을 리턴한다
```

- 들여쓰기는 **미리 채운 줄에 맞춥니다.** 1 ~ 6번은 모두 함수 안이라 앞에 공백 4개입니다.
- 각 번호 주석 바로 아래에 새 줄을 만들어 그 번호의 코드를 한 줄 씁니다. **주석은 지우지 않습니다.**
- 채우기 전에 실행하면 `NameError: name 'daily' is not defined` 오류가 납니다. 1번을 아직 안 썼기 때문입니다.

<h3><code>apply2-1_run.py</code></h3>

<mark>그대로 붙여 넣습니다.</mark> 직접 쓰는 줄은 없습니다. 네 단계로 출력합니다.

```python
from baseline import load_daily_failures, average_failures, maximum_failures, make_limit, LOGIN_PATH  # 방금 만든 함수를 불러온다

daily = load_daily_failures(LOGIN_PATH)                                                               # 지난 7일 파일을 표로 읽는다
print("--- 단계 1: 지난 7일 하루 로그인 실패 횟수")                                                   # 단계 1 시작을 알리는 줄
print(daily)                                                                                          # 표를 출력한다

average = average_failures(daily)                                                                     # 하루 평균을 구한다
rounded_average = round(average, 1)                                                                   # 소수 첫째 자리까지 반올림한다
print("--- 단계 2: 하루 평균", rounded_average, "번")                                                 # 단계 2 시작을 알리는 줄과 평균

maximum = maximum_failures(daily)                                                                     # 하루 최대를 구한다
print("--- 단계 3: 하루 최대", maximum, "번")                                                         # 단계 3 시작을 알리는 줄과 최댓값

limit = make_limit(maximum)                                                                           # 알림 기준을 정한다
print("--- 단계 4: 알림 기준(임계값)", limit, "번 이상")                                              # 단계 4 시작을 알리는 줄과 알림 기준
```

<h2>순서</h2>

1. **[VS Code]** `anomaly_detection` 폴더를 오른쪽 클릭 › **New File** 로 `baseline.py` · `apply2-1_run.py` 를 만들고, 위의 같은 이름 코드 상자 내용을 각각 붙여 넣어 저장합니다.
2. **[VS Code]** `baseline.py` 에서 직접 쓰는 곳 **여섯 군데**를 씁니다. 위 판다스 문법 상자를 보고 씁니다.

<!-- checklist optional -->
- [ ] `baseline.py` 를 만들어 붙여 넣고 직접 쓰는 곳 1 ~ 6 을 채워 저장했다
- [ ] `apply2-1_run.py` 를 만들어 붙여 넣고 저장했다
<!-- /checklist -->

3. **[터미널]** <mark>`pwd` 의 결과가 `anomaly_detection` 으로 끝나는지</mark> 확인하고 실행합니다.
   ```bash
   pwd
   python apply2-1_run.py
   ```
   - 명령 풀이: `pwd` 지금 있는 폴더의 위치 확인 · `python apply2-1_run.py` 파이썬으로 실행 파일 실행
4. 출력은 **네 단계**입니다. 제목 줄(`--- 단계 …`)은 줄 수에 넣지 않습니다. 단계 1은 표 8줄이고, 단계 2 · 3 · 4는 숫자가 제목 줄에 함께 나오므로 그 아래 줄이 없습니다.

<!-- checklist optional -->
- [ ] `python apply2-1_run.py` 를 실행해 단계 1 ~ 4 가 나왔다
<!-- /checklist -->

5. 원하면 응용 2-1에서 확인한 평균·최댓값·알림 기준과 이유를 개인 메모에 남깁니다. 핵심 실습 결과 기록은 응용을 하지 않아도 완성됩니다.
   - (가) 실행한 출력을 보고, 하루 평균과 최댓값, 알림 기준을 적어 주세요.
   - (나) ① 지난 7일 중 평균(2.4번) 이상인 날은 며칠인가요? ② 평균(2.4번)을 알림 기준으로 했다면 지난 7일 중 알림이 발생했을 날은 며칠이고, 그 날들은 평소와 다른 날이었나요? ③ 그래서 알림 기준을 평균이 아니라 최댓값보다 1 큰 숫자(5번)로 정한 이유를 적어 주세요.
   - (다) 지난 7일 중 하루가 평소와 달랐다고 가정합니다(예: 어느 하루에 실패가 12번). 그러면 최댓값과 알림 기준(최댓값 + 1)이 어떻게 바뀌는지 적고, 바뀐 알림 기준을 쓰면 어떤 문제가 생기는지 적어 주세요.

<!-- checklist optional -->
- [ ] (선택) 평균·최댓값·알림 기준을 메모했다
<!-- /checklist -->

<!-- answer: 07|응용 2-1 정답 -->

## 응용 2-1 정리

<section class="practice-debrief">

몇 건부터 알림을 보낼지는 평소 로그인 실패가 어느 정도인지 살펴봐야 정할 수 있습니다.

일별 실패 기록의 평균과 최댓값을 구하고 실습에서는 관찰한 최댓값보다 한 건 많은 수를 기준으로 삼았습니다. 과거 최댓값과 새 기준을 나란히 두면 어느 날부터 알림이 생길지 설명할 수 있습니다.

**더 생각해 보기**

기준을 만드는 기간에 장애가 있었던 하루가 섞였다면 이후 알림은 얼마나 민감해질까요?

</section>

<details>
<summary>사용한 코드와 용어 찾아보기</summary>

<!-- page-figure -->

| 하려는 일 | 코드 · 말 |
|---|---|
| CSV 파일을 표로 읽기 | `daily = pd.read_csv(path)` (`load_daily_failures`) |
| 열 꺼내기 | `daily_failed_logins = daily["failed_logins"]` |
| 평균 | `average = daily_failed_logins.mean()` |
| 최댓값 | `maximum = daily_failed_logins.max()` |
| 알림 기준 | `limit = maximum + 1` (`make_limit`) |

</details>

---
