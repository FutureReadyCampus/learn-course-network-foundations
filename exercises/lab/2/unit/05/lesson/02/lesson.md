---
id: lab2-u05-l02
title: 실습 5-1 · 점수 파일 사실로 AI 요약 받기
render: markdown
source:
  repository: FutureReadyCampus/learn-missions
  path: network/114_day06_am_ai_summary_pipeline.md
  mission_id: GichanSource.m4-1109-am-ai-summary-pipeline
  commit: 61cf07917bdf13aa2571a551160363c425443504
---

# 실습 5-1 · 점수 파일 사실로 AI 요약 받기

## 목표: 대상별 AI 요약

> **이번 실습에 들어온 일**
>
> A사 보안 팀장이 보낸 메시지입니다:
> 「지난번에 대상별 점수 기록(사용자나 IP 마다 위험 점수와 등급을 적은 기록)을 5건 만들어 주셨습니다. 그런데 담당자 세 명이 「평소와 다른 IP」 같은 규칙 이름만 보고는 무슨 일인지 바로 알기 어렵다고 합니다. 내일 아침 회의에서 먼저 확인할 대상 3명이 왜 위험한지 대상마다 한두 문장으로 정리해 주세요.
>
> 다만 AI 가 파일에 없는 내용을 지어내면 안 됩니다. 없는 사고를 말하면 엉뚱한 사람을 조사하게 됩니다.」
> - **왜 중요한가**: <mark>점수만 있고 설명이 없으면 담당자가 로그를 처음부터 다시 읽어야 하고, AI 가 없는 내용을 지어내면 잘못된 대상을 조사하게 됩니다.</mark> 그래서 AI 에게는 파일에 있는 사실만 보내고, 그 사실만 쓰라고 지시합니다.

## 먼저 떠올리기 — 점수 기록

- **점수 기록이란**: <mark>사용자나 IP 하나마다 「얼마나 위험한지」를 점수와 등급으로 적은 기록</mark>입니다.
  - Unit 4 실습 4-1 에서 11/2 하루 동안 쌓인 로그 57개를 Unit 3 · 4의 탐지 규칙으로 검사했습니다.
  - 규칙에 걸린 대상(사용자 또는 IP)마다 점수를 더해 한 건씩 적었습니다.
  - 그 결과가 5건이고, 파일 이름은 `unit05_risk_scores.json` 입니다.
- **왜 만들었나**:
  - 규칙에 걸린 알림이 여러 개여서 어느 대상부터 확인해야 할지 알 수 없었습니다.
  - 점수를 매기면 높은 순서대로 확인할 순서가 정해집니다.
- **점수는 이렇게 정했습니다**:
  - 규칙마다 점수가 정해져 있습니다. 예를 들어 `퇴사한 계정` 60점, `대량 다운로드` 25점, `평소와 다른 IP` 20점입니다.
  - 같은 대상에게 걸린 규칙의 점수를 모두 더합니다. 예를 들어 seoyeon 은 `평소와 다른 IP` 20점 + `대량 다운로드` 25점 = <mark>45점</mark>입니다.
  - 합계로 등급을 정합니다. <mark>60점 이상이 `high`, 35점 이상이 `mid`, 그보다 낮으면 `low`</mark> 입니다.
- **한 건에 든 네 가지**는 다음과 같습니다.

| 키 | 뜻 | 예 (seoyeon) |
|---|---|---|
| `entity` | 점수를 매긴 대상(사용자 이름 또는 IP) | `seoyeon` |
| `score` | 합계 점수 | `45` |
| `grade` | 등급 | `mid` |
| `reasons` | 걸린 규칙 이름의 리스트 | `평소와 다른 IP` · `대량 다운로드` |

- **이번 실습에서 이 파일은**:
  - 시작하기 5번에서 내용을 붙여 넣어 만듭니다. Unit 4 실습 4-1 로 이미 저장한 사람도 같은 내용으로 덮어씁니다.
  - 이번 실습에서는 이 파일을 읽기만 합니다. 점수와 등급은 바꾸지 않습니다.

## 왜 AI 에게 사실만 보내는가

1. 점수 파일에는 대상 · 점수 · 등급 · 규칙 이름이 있지만, 담당자가 읽기에는 규칙 이름만 나열돼 있습니다.
2. 이번 실습의 질문은 하나입니다. <mark>**AI 가 지어내지 않고 점수 파일의 사실만으로 요약하게 하려면, AI 에게 무엇을 보내야 하는가?**</mark>
3. 일을 둘로 나누고, 각각 맡는 쪽이 다릅니다.

| 일 | 맡는 쪽 | 이유 |
|---|---|---|
| 점수 · 등급 정하기 | 코드(`risk_scores.py`) | 같은 입력이면 항상 같은 결과가 나와야 확인할 순서가 흔들리지 않습니다 |
| 설명 문장 쓰기 | AI(`call_llm`) | 문장은 실행마다 조금 달라도 순서가 바뀌지 않습니다 |

- <mark>AI 는 점수와 등급을 바꾸지 않고, 코드가 정한 값을 문장으로 풀어 쓰기만 합니다.</mark>

## 1.1 AI 에게 보내는 글과 요약할 대상

`unit05_risk_scores.json` 의 기록 5건입니다. 점수가 높은 순서로 저장돼 있습니다.

| 대상 | 점수 | 등급 | 탐지된 규칙 |
|---|---|---|---|
| dami | 60 | high | 퇴사한 계정 |
| seoyeon | 45 | mid | 평소와 다른 IP · 대량 다운로드 |
| gaeun | 40 | mid | 규칙은 허용인데 서버가 거절 · 여러 로그 연결 |
| jiwoo | 35 | mid | 업무 시간 밖 로그인 · 평소와 다른 IP |
| 198.51.100.90 | 30 | low | 경로 스캔 |

- 요약할 대상은 <mark>`low` 가 아닌 대상 중 앞에서부터 3명</mark>입니다. 위 표에서는 dami · seoyeon · gaeun 입니다. 기록이 점수 순서로 저장돼 있어서, 앞에서부터 고르면 먼저 확인할 대상부터 요약됩니다.
- AI 에게 보내는 글을 프롬프트(prompt · 프롬프트)라고 부릅니다. 코드의 `PROMPT_RULES` · `build_prompt` 에 든 `prompt` 가 이 말입니다.
- AI 에게 보내는 글은 두 덩어리입니다.

| 덩어리 | 뜻 | 적는 것 |
|---|---|---|
| **지시문** | AI 가 지킬 규칙 | 「아래 [사실]만 사용하세요 · 없는 내용을 지어내지 마세요 · 공격이라고 단정하지 마세요」 |
| **[사실]** | 점수 파일에서 꺼낸 값 | 대상 · 등급 · 점수와 탐지된 내용을 한 줄로 |

- 규칙 이름(`평소와 다른 IP`)만 보내면 AI 가 그 이름의 뜻을 짐작해서 쓰게 됩니다. 그래서 규칙 이름마다 <mark>사실 한 문장</mark>을 미리 정해 두고(`RULE_MEANING`) 그 문장을 보냅니다.

| 규칙 이름 | AI 에게 보내는 사실 한 문장 |
|---|---|
| 퇴사한 계정 | 퇴사한 사람의 계정으로 서버에 요청함 |
| 권한 없음 | 역할에 없는 권한을 서버에 요청함 |
| 규칙은 허용인데 서버가 거절 | 규칙으로는 허용되는 요청을 서버가 거절함 |
| 업무 시간 밖 로그인 | 업무 시간 밖에 SaaS 에 로그인함 |
| 평소와 다른 IP | 평소와 다른 IP 에서 SaaS 에 접속함 |
| 대량 다운로드 | SaaS 에서 파일을 한꺼번에 많이 내려받음 |
| 경로 스캔 | 없는 주소를 연달아 요청해 서버에 무엇이 있는지 확인함 |
| 여러 로그 연결 | 서로 다른 로그에서 한 사용자의 이벤트가 짧은 시간 안에 확인됨 |

- 한 대상에 규칙이 여러 개이면 사실 문장도 여러 개입니다. 이 문장들을 한 줄로 이어 붙이는 데 아래 문법 상자의 `join` 을 씁니다.
- AI 호출이 실패하면 빈 문자열이 돌아옵니다. 그대로 두면 요약 칸이 비므로, <mark>실패했다는 문장(`FAIL_TEXT`)으로 대신 채워</mark> 담당자가 그 대상은 점수와 이유를 직접 읽게 합니다.

<h2>문법 상자 — 리스트를 한 문자열로 이어 붙이기 <code>&quot;구분 글자&quot;.join(리스트)</code></h2>

**<mark>`"구분 글자".join(리스트)`</mark> 는 리스트에 든 글자들을 구분 글자로 이어 붙여 글자 하나로 만듭니다**

과일 이름 세 개가 든 리스트로 익힙니다.

```python
words = ["사과", "배", "귤"]   # 과일 이름 세 개의 리스트
fruit_text = ", ".join(words)  # 이름들을 ", " 로 이어 붙여 글자 하나로 만든다
print(fruit_text)              # 이어 붙인 글자를 출력한다
```

실행 결과:

```
사과, 배, 귤
```

위 코드에 이어서 실행하는 다음 코드입니다.

```python
slash_text = " / ".join(words)  # 구분 글자를 " / " 로 바꿔 이어 붙인다
print(slash_text)               # 이어 붙인 글자를 출력한다
```

실행 결과:

```
사과 / 배 / 귤
```

- **읽는 법**:
  - <mark style="background:#bde3ff">점 앞의 `", "` 가 구분 글자</mark>이고, 괄호 안의 `words` 가 이어 붙일 리스트입니다.
  - 구분 글자는 이름과 이름 사이에만 들어가고, 맨 앞과 맨 뒤에는 붙지 않습니다.
- **이번 실습에서는**:
  - 과일 이름 대신 「사실 문장」을 이어 붙입니다.
  - 구분 글자는 `"; "`(세미콜론과 공백 한 칸)입니다.
- **주의**:
  - <mark style="background:#ffc4d6">`join` 을 쓰지 않고 리스트를 그대로 출력하면 대괄호와 따옴표가 그대로 나옵니다.</mark> 예를 들어 `['사과', '배', '귤']` 처럼 보입니다.

<h2>한 장 정리</h2>

| 함수 | 받는 것 | 리턴하는 것 |
|---|---|---|
| `load_records` | 점수 파일 경로 | 기록 리스트(미리 채움) |
| `pick_records_to_summarize` | 기록 리스트 | 요약할 기록 리스트 |
| `describe_reasons` | 규칙 이름 리스트 | 사실 문장을 이어 붙인 문자열 |
| `build_prompt` | 기록 하나 | AI 에게 보낼 글 |
| `summarize_record` | 기록 하나 | 요약 문장(실패하면 `FAIL_TEXT`) |

**직접 쓰는 곳은 세 군데**(① · ② · ③)입니다. 3명 고르기, [사실] 한 줄 만들기, Gemini API 호출은 미리 채워 두었습니다.

| 함수 | 번호 | 직접 쓰는 것 |
|---|---|---|
| `describe_reasons` | ① | 사실 문장들을 `join` 으로 이어 붙임 |
| `summarize_record` | ② · ③ | 요약이 비었으면 대체 문장을 씀 |

## 실습 5-1 · 점수 파일 사실로 AI 요약 받기

<h2>이런 상황이 있습니다</h2>

- **지금은**: <mark>점수 기록 5건에 규칙 이름만 있어서 담당자가 왜 위험한지 바로 알 수 없습니다</mark>.
- **그래서 만드는 것**: `event_summary.py` 입니다.
  - 점수 파일에서 low 가 아닌 대상을 앞에서부터 3명 고릅니다.
  - 대상마다 지시문과 [사실]을 합쳐 AI 에게 보낼 글을 만듭니다.
  - Gemini API 를 호출해 요약을 받고, 실패하면 대체 문장을 씁니다.
- **실행하면**: <mark>단계 1: 불러온 기록 수, 단계 2: 요약할 대상, 단계 3: AI 에게 보내는 글(seoyeon), 단계 4: 대상별로 Gemini API 를 활용한 AI 요약이 나옵니다.</mark>
- **현업에서는**: AI 에게 값만 보내고 판단은 코드가 하면, AI 가 틀린 말을 해도 점수와 등급은 그대로여서 담당자가 사실과 요약을 나란히 보고 확인할 수 있습니다.

<h2>할 일</h2>

1. `event_summary.py` · `exercise5-1_run.py` 두 파일을 만들고, `event_summary.py` 의 `# ←` 가 있는 <mark>세 곳</mark>(① · ② · ③)을 한 줄씩 채웁니다.
2. 실행해서 <mark>요약할 대상</mark>(단계 2), <mark>AI 에게 보내는 글</mark>(단계 3), <mark>Gemini API 를 활용한 AI 요약</mark>(단계 4)을 읽습니다. 단계 4 에서 Gemini API 를 3번 호출합니다. <mark>키가 없으면 호출하지 않고 대체 문장으로 끝까지 실행됩니다</mark>(시작하기 「API 키가 없어도 끝까지 할 수 있습니다」).

<h3><code>event_summary.py</code></h3>

```python exercise
import json                                             # JSON 파일을 읽기 위해 json 을 불러온다
from llm_client import call_llm                         # LLM 호출 함수를 불러온다

RISK_PATH = "unit05_risk_scores.json"                    # 읽을 점수 파일 이름(Unit 4 실습 4-1 이 저장한 파일)
SUMMARY_LIMIT = 3                                       # AI 에게 요약을 시킬 대상의 최대 수
FAIL_TEXT = "(요약 실패 — 점수와 이유를 직접 확인)"     # AI 호출이 실패했을 때 대신 쓰는 문장
RULE_MEANING = {                                        # 탐지된 규칙 이름마다 사실 한 문장
    "퇴사한 계정": "퇴사한 사람의 계정으로 서버에 요청함",
    "권한 없음": "역할에 없는 권한을 서버에 요청함",
    "규칙은 허용인데 서버가 거절": "규칙으로는 허용되는 요청을 서버가 거절함",
    "업무 시간 밖 로그인": "업무 시간 밖에 SaaS 에 로그인함",
    "평소와 다른 IP": "평소와 다른 IP 에서 SaaS 에 접속함",
    "대량 다운로드": "SaaS 에서 파일을 한꺼번에 많이 내려받음",
    "경로 스캔": "없는 주소를 연달아 요청해 서버에 무엇이 있는지 확인함",
    "여러 로그 연결": "서로 다른 로그에서 한 사용자의 이벤트가 짧은 시간 안에 확인됨",
}
PROMPT_RULES = (                                        # AI 에게 주는 지시문 : 사실만 쓰게 하는 규칙
    "당신은 보안 관제 담당자를 돕는 도우미입니다. 아래 [사실]만 사용해 한국어 두 문장 이하로 요약하세요. "
    "[사실]에 없는 내용은 지어내지 말고, 공격이라고 단정하지 마세요. 먼저 확인할 것을 한 가지 제안하세요.\n"
)


def load_records(path):                                 # 점수 파일 경로를 받는 함수
    """점수 파일(JSON)을 읽어 기록 리스트로 리턴한다.
    Unit 4 실습 4-1 이 저장한 대상별 점수 · 등급 · 이유를 다시 쓸 때 쓴다.
    """
    with open(path, encoding="utf-8") as file:          # 파일을 읽기 모드로 연다
        records = json.load(file)                       # JSON 글자를 리스트로 바꾼다
    return records                                      # 기록 리스트를 리턴한다


def pick_records_to_summarize(records):                 # 기록 리스트를 받는 함수
    """low 가 아닌 대상 중 앞에서부터 SUMMARY_LIMIT 명만 고른다.
    기록은 점수가 높은 순으로 저장돼 있어서, 먼저 확인할 대상부터 요약할 때 쓴다.
    """
    picked = []                                         # 고른 기록을 담을 빈 리스트
    for record in records:                              # 기록을 하나씩 꺼낸다
        if record["grade"] != "low" and len(picked) < SUMMARY_LIMIT:  # low 가 아니고 아직 3명이 안 찼으면
            picked.append(record)                       # 고른 목록에 추가한다
    return picked                                       # 고른 기록을 리턴한다


def describe_reasons(reasons):                          # 탐지된 규칙 이름 리스트를 받는 함수
    """규칙 이름마다 사실 한 문장을 찾아 세미콜론으로 이어 붙인 문자열을 리턴한다.
    AI 에게 보낼 [사실]에 탐지된 내용을 넣을 때 쓴다.
    """
    meanings = []                                       # 사실 문장을 담을 빈 리스트
    for rule in reasons:                                # 규칙 이름을 하나씩 꺼낸다
        meanings.append(RULE_MEANING[rule])             # 그 규칙의 사실 문장을 추가한다
    # ① "; " 에 .join(meanings) 를 붙여, 사실 문장을 이어 붙인 결과를 meaning_text 에 담는다   # ← 이 주석 바로 아래 줄에 씁니다 (4칸)
#|     meaning_text = "; ".join(meanings)

    return meaning_text                                 # 이어 붙인 문자열을 리턴한다


def build_prompt(record):                               # 기록 하나를 받는 함수
    """AI 에게 보낼 글(지시문 + 사실)을 만든다.
    점수 파일의 값만 넣어서 AI 가 다른 내용을 지어내지 못하게 할 때 쓴다.
    """
    entity = record["entity"]                           # 대상(사용자 또는 IP)
    grade = record["grade"]                             # 등급
    score = record["score"]                             # 점수
    meaning_text = describe_reasons(record["reasons"])  # 탐지된 내용을 사실 문장으로 바꾼다
    facts = f"[사실] 대상: {entity} / 등급: {grade} / 점수: {score}점 / 탐지된 내용: {meaning_text}"  # 점수 파일의 값을 [사실] 한 줄에 넣는다
    prompt = PROMPT_RULES + facts                       # 지시문과 사실을 이어 붙인다
    return prompt                                       # AI 에게 보낼 글을 리턴한다


def summarize_record(record):                           # 기록 하나를 받는 함수
    """AI 에게 기록 하나의 요약을 시키고, 호출이 실패하면 FAIL_TEXT 를 리턴한다.
    AI 호출이 실패해도 나머지 작업이 멈추지 않게 할 때 쓴다.
    """
    prompt = build_prompt(record)                       # AI 에게 보낼 글을 만든다
    summary = call_llm(prompt)                          # AI 에게 보낼 글을 전달해 요약을 받는다(실패하면 빈 문자열 "")
    # ② summary 가 빈 문자열("")이면   # ← 이 주석 바로 아래 줄에 씁니다 (4칸)
#|     if summary == "":
    # ③ FAIL_TEXT 를 summary 에 담는다   # ← 이 주석 바로 아래 줄에 씁니다 (8칸)
#|         summary = FAIL_TEXT

    return summary                                      # 요약 문장을 리턴한다
```

- 주석 줄은 그대로 두고, **각 주석 바로 아래 줄**에 씁니다. ① · ② 는 함수 안의 줄이라 4칸, ③ 은 ② 의 `if` 안쪽 줄이라 8칸에서 시작합니다.
- `PROMPT_RULES` 는 괄호 안에 문자열 두 개를 나란히 적었습니다. 이렇게 적으면 파이썬이 두 문자열을 하나로 이어 붙입니다. 한 줄이 너무 길어서 나눠 적은 것입니다.
- `PROMPT_RULES` 끝의 `\n` 은 줄을 바꾸는 글자입니다. 그래서 지시문 다음 줄에 [사실]이 이어지고, 단계 3 의 출력이 2줄이 됩니다.
- 미리 채운 `facts` 줄은 따옴표 앞에 `f` 가 있어서 `{entity}` 같은 부분이 점수 파일의 값으로 바뀝니다.

<h3>직접 쓰는 곳</h3>

| 빈칸 | 쓰는 줄 | 들여쓰기 |
|---|---|---|
| ① | 사실 문장들을 `"; "` 로 이어 `meaning_text` 에 담기 | 4칸 |
| ② | `summary` 가 빈 문자열이면 (`if`) | 4칸 |
| ③ | `FAIL_TEXT` 를 `summary` 에 담기 | 8칸 |

- ① 확인: ① 만 쓰고 실행하면 단계 3 의 [사실] 줄 끝이 `탐지된 내용: 평소와 다른 IP 에서 SaaS 에 접속함; SaaS 에서 파일을 한꺼번에 많이 내려받음` 으로 나와야 합니다. 키가 없으면 단계 4 는 `dami :` 뒤가 비어 있는 것처럼 요약 자리가 비어 나옵니다. ② · ③ 을 아직 안 써서 그런 것이니 정상입니다. 막히면: 위 문법 상자의 `", ".join(words)` 에서 구분 글자를 `"; "` 로, 리스트를 `meanings` 로 바꿉니다. `"; "` 는 세미콜론과 공백 한 칸이고, <mark>공백까지 같아야 출력이 같습니다.</mark>
- ② 확인: ② 만 쓰고 실행하면 `IndentationError: expected an indented block after 'if' statement on line 76` 처럼 끝에 줄 번호가 붙은 오류가 나옵니다(숫자는 달라도 됩니다). 파일을 불러오는 단계에서 멈추므로 단계 1 도 나오지 않습니다. ③ 을 아직 안 써서 나는 오류이니 정상입니다. 막히면: 같다는 비교는 `==` 이고, 빈 문자열은 따옴표 두 개 `""` 입니다. 끝에 `:` 를 붙입니다.
- ③ 확인: ③ 까지 쓰고 실행하면 키가 없을 때 `dami : (요약 실패 — 점수와 이유를 직접 확인)` 이 나오면 성공입니다. 키가 있으면 AI 가 쓴 요약 문장이 나옵니다. 막히면: 미리 채운 `summary = call_llm(prompt)` 와 같은 모양이고, 오른쪽만 `FAIL_TEXT` 입니다.
- 채우기 전에 실행하면 단계 1 · 2 는 나오고, 단계 3 에서 `NameError: name 'meaning_text' is not defined` 오류가 나며 멈춥니다. `meaning_text` 를 만드는 ① 을 아직 안 썼기 때문입니다.

<h3><code>exercise5-1_run.py</code></h3>

그대로 붙여 넣습니다. 직접 쓰는 줄은 없습니다. `len(리스트)` 는 리스트의 개수입니다.

```python
from event_summary import load_records, pick_records_to_summarize, summarize_record, build_prompt, RISK_PATH, SUMMARY_LIMIT  # 방금 만든 함수를 불러온다

records = load_records(RISK_PATH)                                                 # 점수 파일을 기록 리스트로 읽는다
record_count = len(records)                                                       # 기록이 모두 몇 건인지 센다
print("--- 단계 1: 불러온 점수 기록", record_count, "건")                         # 단계 1 시작을 알리는 줄과 건수

picked = pick_records_to_summarize(records)                                       # 요약할 기록을 고른다
picked_count = len(picked)                                                        # 고른 기록이 몇 건인지 센다
print("--- 단계 2: 요약할 대상", picked_count, "명 (최대", SUMMARY_LIMIT, "명)")  # 단계 2 시작을 알리는 줄과 인원
for record in picked:                                                             # 고른 기록을 하나씩 꺼낸다
    print(record["grade"], record["entity"], record["score"])                     # 등급 · 대상 · 점수를 출력한다

print("--- 단계 3: AI 에게 보내는 글 (seoyeon)")                                  # 단계 3 시작을 알리는 줄
seoyeon_record = picked[1]                                                        # 두 번째 기록(seoyeon)을 꺼낸다
prompt = build_prompt(seoyeon_record)                                             # seoyeon 에게 보낼 글을 만든다
print(prompt)                                                                     # AI 에게 보내는 글을 출력한다

print("--- 단계 4: Gemini API 를 활용한 AI 요약")                                 # 단계 4 시작을 알리는 줄
for record in picked:                                                             # 고른 기록을 하나씩 꺼낸다
    summary = summarize_record(record)                                            # AI 에게 요약을 시킨다
    print(record["entity"], ":", summary)                                         # 대상과 요약 문장을 출력한다
```

<h2>순서</h2>

1. **[VS Code]** `anomaly_detection` 폴더 바로 아래에 `event_summary.py` · `exercise5-1_run.py` 두 파일을 만들어, 각 파일에 위의 같은 이름 코드 상자(**`event_summary.py`** · **`exercise5-1_run.py`**)를 붙여 넣습니다. `anomaly_detection` 폴더를 오른쪽 클릭 › **New File** 로 만듭니다.
2. **[VS Code]** `event_summary.py` 의 `# ←` 세 곳(① · ② · ③)을 채웁니다. 위 문법 상자와 「직접 쓰는 곳」의 확인을 보며 씁니다. 막히면 아래 「실습 5-1 정리」를 봅니다.

<!-- checklist -->
- [ ] `anomaly_detection` 폴더에 `event_summary.py` 를 만들어 코드 상자 내용을 붙여 넣고 빈칸 ① · ② · ③ 을 채워 저장했다
- [ ] `anomaly_detection` 폴더에 `exercise5-1_run.py` 를 만들어 코드 상자 내용을 붙여 넣고 저장했다
<!-- /checklist -->

3. **[터미널]** <mark>`pwd` 의 결과가 `anomaly_detection` 으로 끝나는지</mark> 확인하고 실행합니다.
   ```bash
   pwd
   python exercise5-1_run.py
   ```
   - 명령 풀이: `pwd` 지금 있는 폴더의 위치 확인 · `python exercise5-1_run.py` 파이썬으로 실행 파일 실행
4. 출력은 **네 단계**입니다. 제목 줄(`--- 단계 …`)은 줄 수에 넣지 않습니다.

   | 단계 | 제목 줄 아래에 나오는 것 | 줄 수 |
   |---|---|---|
   | 1 | 없음(숫자가 제목 줄에 함께 나옴) | 0 |
   | 2 | 대상마다 등급 · 대상 · 점수(숫자는 제목 줄에) | 3 |
   | 3 | 지시문 1줄, [사실] 1줄 | 2 |
   | 4 | 대상마다 요약 1줄 | 3 |

   <mark>단계 4 의 문장은 사람마다, 실행할 때마다 다릅니다.</mark>
   - 키가 없거나 호출이 실패하면 단계 4 의 대상 줄마다 바로 위에 `[LLM 호출 실패] …` 한 줄이 붙어 6줄이 되고, 대상 줄은 `dami : (요약 실패 — 점수와 이유를 직접 확인)` 처럼 나옵니다. 해당 실습의 하단 바의 ‘정답 보기’의 「키가 없을 때」 출력과 같으면 맞습니다.

<!-- checklist -->
- [ ] `python exercise5-1_run.py` 를 실행해 단계 2 에 dami · seoyeon · gaeun 세 줄, 단계 4 에 대상 세 줄이 나왔다
<!-- /checklist -->

5. 단계 2~4에서 각 대상의 점수, 탐지 이유, 요약 결과를 블로그 초안의 ‘검증 결과’에 메모합니다. 아래 질문으로 실습 결과를 점검합니다.
   - (가) 실행한 출력을 보고, 요약한 대상 수와 `(요약 실패 …)` 가 나온 대상 수를 적어 주세요.
   - (나) [핵심 질문] 단계 3 의 지시문이 AI 에게 하지 말라고 한 것 두 가지를 찾고, 각각 하면 왜 위험한지 적어 주세요.
**확인** — 단계 2 에 `high dami 60` · `mid seoyeon 45` · `mid gaeun 40` 세 줄이 나오고, 단계 4 에 대상 세 명의 줄이 모두 나오면 성공입니다(키가 없으면 세 줄 모두 대체 문장). 안 나오면 해당 실습의 하단 바의 ‘정답 보기’의 실습 5-1 출력과 한 줄씩 맞춰 보고, 다른 줄이 있으면 위 「직접 쓰는 곳」의 확인을 다시 봅니다.

## 실습 5-1 정리

<section class="practice-debrief">

탐지 결과를 사람이 읽을 문장으로 바꾸더라도 요약 도구가 위험의 근거나 점수를 새로 만들어서는 곤란합니다.

원본에서 대상·등급·점수·이유를 골라 요약에 전달했습니다. dami를 다룬 문장의 근거가 원본의 60점과 맞는지 대조합니다. 호출 결과가 비어 있으면 대체 문장이 표시되어 요약을 받지 못했다는 사실도 확인할 수 있습니다.

**더 생각해 보기**

문장은 자연스럽지만 원본에 없는 행동을 제안한다면 어디까지를 검증된 사실로 남길까요?

</section>

<details>
<summary>사용한 코드와 용어 찾아보기</summary>

<!-- page-figure -->

| 하려는 일 | 코드 · 말 |
|---|---|
| 문장들을 한 문자열로 (①) | `meaning_text = "; ".join(meanings)` |
| 실패하면 대체 문장 (② · ③) | `if summary == "":` → `summary = FAIL_TEXT` |
| 조건 두 개가 모두 참 (미리 채움) | `if record["grade"] != "low" and len(picked) < SUMMARY_LIMIT:` |
| 변수 값을 문장에 넣기 (미리 채움) | `facts = f"… {entity} … {score}점 …"` |
| AI 호출 (미리 채움) | `summary = call_llm(prompt)` |

</details>

---
<!-- answer: 07|실습 5-1 정답 -->
