---
id: lab1-u01-l09
title: 응용 1-4 · 설정 파일이 고장 나도 거부하기
render: markdown
source:
  repository: FutureReadyCampus/learn-missions
  path: network/080_day02_pm_tests.md
  mission_id: GichanSource.m3-1022-pm-tests
  commit: 61cf07917bdf13aa2571a551160363c425443504
---

# 응용 1-4 · 설정 파일이 고장 나도 거부하기

## 목표: 안전하게 읽는 load_json

> **여유가 되면 해 보세요.** 핵심 실습 1-1 ~ 1-3과 글쓰기를 먼저 마칩니다. 이 응용을 하지 않아도 다음 Unit을 따라가는 데 문제가 없습니다.

> **오늘 들어온 일**
> A사 보안 담당이 보낸 메시지: 「설정 파일을 고치다가 쉼표를 하나 빠뜨리면 판정 프로그램이 오류를 내고 멈춥니다. 판정이 멈추면 정산 포털을 쓰는 사람들이 급해져서, 담당자가 판정 기능을 아예 끄고 모든 요청을 허용할까 걱정입니다. 설정에 문제가 있어도 프로그램은 멈추지 않게 하고, 대신 모든 요청을 거부하게 해 주세요.」
> - 이 실습에서 하는 일: 설정 파일을 안전하게 읽는 함수 `load_json` 을 직접 쓰고, 파일이 없을 때와 깨졌을 때를 일부러 만들어 둘 다 멈추지 않고 빈 설정으로 이어지는지 확인합니다. 이 함수를 판정 프로그램에 연결하는 일은 오늘 하지 않습니다.
> - 끝나면: 어떤 문제가 있었고 어떻게 확인했는지 생각해 봅니다.

## 왜 설정이 고장 나면 모두 거부하는가

1. 지금 `rbac.py` 는 파일을 바로 열어서, 파일이 없으면 `FileNotFoundError`, JSON 이 깨지면 `JSONDecodeError` 로 프로그램이 멈춥니다. 오늘은 안전하게 읽는 함수를 새 파일에 만들어 시험합니다. 이 함수를 판정 프로그램에 연결하는 일은 오늘 하지 않고, 실습 1-1 ~ 1-3에서 만든 파일도 고치지 않습니다.
2. 판정 프로그램이 멈추면, 일이 급한 사람들이 판정을 건너뛰고 모두 통과시키는 일이 생깁니다. 고장 난 자동문을 아예 활짝 열어 두는 것과 같습니다. 이 상태를 **열림 기본 값**(fail-open · 페일 오픈)이라고 합니다.
3. 설정을 읽지 못했을 때 **빈 설정**을 쓰면 사용자가 한 명도 없습니다.
   - 그러면 실습 1-2의 판정 함수(`check_permission`)가 맨 처음 「사용자 파일에 있나?」 검사에서 모든 요청을 거부합니다.
   - 멈추지 않고 모두 막는 이 동작을 **닫힘 기본 값**(fail-closed · 페일 클로즈드)이라고 합니다. 고장 난 자동문을 잠가 두는 쪽이라, 잠깐 불편해도 아무나 들어오지는 못합니다.

## 1.1 안전하게 읽고, 실패하면 빈 설정

<figure class="page-figure"><img src="assets/f01.svg" alt="load_json 은 설정 파일이 없거나 깨지면 경고를 내고 빈 설정 {} 을 돌려줘 모든 요청을 막습니다"></figure>

**이 실습에 나오는 말** (먼저 짧게 봅니다)

| 쓰는 모양 | 뜻 |
|---|---|
| `try:` · `except 오류이름:` | `try:` 안에서 오류가 나면 그 종류에 맞는 `except 오류이름:` 으로 넘어감 |
| `with open(…) as input_file:` | `with open(path, encoding="utf-8") as input_file:` 로 파일을 열어 `input_file` 로 받음(실습 1-2의 `rbac.py` 와 같은 모양) |
| `FileNotFoundError` | 파일이 없을 때 나는 오류 |
| `json.JSONDecodeError` | JSON 규칙이 틀렸을 때 나는 오류 |
| 기본값 인자 `default` | 인자는 함수를 부를 때 괄호 안에 넘기는 값. 기본값을 인자로 받으면 호출하는 쪽이 빈 딕셔너리 `{}` 나 빈 리스트 `[]` 를 골라 넣을 수 있음 |

## 1.2 고장을 일부러 만들어 시험하기

- 고장이 났을 때 어떻게 되는지는 **일부러 고장을 만들어 봐야** 압니다. 오늘 시험할 경로는 세 개입니다.

| 경로 | 상태 | 나는 오류 | 기대하는 일 |
|---|---|---|---|
| `config/users.json` | 정상 파일 | 없음 | 사용자 여섯 명을 읽고 판정을 계속한다 |
| `config/users_typo.json` | 이름을 잘못 적은 경로(파일이 없음) | `FileNotFoundError` | 경고, 빈 설정(사용자 0명). 이 설정으로 판정하면 모두 거부 |
| `config/users_broken.json` | 마지막 항목 뒤에 쉼표가 남은 깨진 파일 | `JSONDecodeError` | 경고, 빈 설정(사용자 0명). 같은 결과 |

- 기본값은 원래 자료와 **같은 모양**이어야 합니다. 모양이 다르면 뒤의 `for` 나 `in` 에서 또 오류가 납니다.

| 설정 파일 | 자료 모양 | 기본값 |
|---|---|---|
| 사용자 파일 | 딕셔너리 | 빈 딕셔너리 `{}` |
| 예외 파일 | 딕셔너리들의 리스트 | 빈 리스트 `[]` |

- 실제 회사에서는 이렇게 일부러 고장을 넣어 보는 시험(fault injection · 폴트 인젝션)을 미리 해 둡니다. 소방 훈련처럼, 미리 해 봐야 진짜 고장 때 당황하지 않습니다.

## 응용 1-4 · load_json 만들고 고장 두 가지 시험

<h2>이런 상황이 있습니다</h2>

- 지금 `rbac.py` 는 설정 파일을 바로 열어서, 파일이 없거나 쉼표 하나가 틀리면 오류가 나고 프로그램이 멈춥니다. 보안 담당은 설정 파일을 읽는 함수 하나를 원합니다. 읽기에 실패해도 프로그램은 멈추지 않고, 무엇이 문제인지 경고를 출력해야 합니다.
- 그 함수가 정말 그렇게 동작하는지 고장을 일부러 두 가지 만들어 확인합니다. ① 파일 이름을 잘못 쓴 경우(파일이 없음) ② 쉼표가 하나 남은 파일(JSON 규칙이 틀림). 두 경우 모두 경고가 나오고, 프로그램은 계속 실행되며, 아무것도 들어 있지 않은 빈 설정 `{}` 을 얻어야 합니다.
- 빈 설정은 사용자가 한 명도 없는 상태입니다. 이 상태로 판정하면 모든 요청이 「등록되지 않은 사용자」로 거부됩니다. 이 연결은 읽고 이해만 합니다. 응용 1-5의 4번 테스트는 빈 설정에 `seoyeon` 이 들어 있지 않은 것까지만 확인합니다.
- 실제 회사의 보안 장비도 설정을 읽지 못하면 「기본 거부」 상태로 켜지고 경고를 남깁니다.

<h2>할 일</h2>

1. `config_loader.py` 를 만들고 `load_json` 본문을 직접 씁니다.
2. 깨진 파일 `config/users_broken.json` 과 시험 파일 `apply1-4_broken.py` 를 만듭니다.
3. 실행해서 <mark>세 경로의 결과</mark>를 읽습니다.

**예외 판정 준비와의 관계** — `config_loader.py` 는 「예외 판정 준비」 레슨에서 이미 완성본으로 만들었습니다. 이 응용에서는 그 내용을 아래 골격으로 **바꿔서(덮어써서)** 직접 써 봅니다. 다음 Unit부터 이 파일을 쓰므로, 막히면 「예외 판정 준비」의 완성본을 다시 붙여 넣습니다.

<h3><code>config_loader.py</code></h3>

```python exercise
import json                                                      # JSON 파일을 읽는 모듈을 불러온다


def load_json(path, default):                                    # 파일 경로와 실패했을 때 쓸 기본값을 받는 함수
    """JSON 파일을 읽어 리턴하고, 파일이 없거나 깨졌으면 경고를 출력하고 default 를 리턴한다.
    설정 파일을 읽을 때마다 쓴다.
    """
    # ← 아래를 직접 씁니다 (주석은 두고 각 주석 바로 아래 줄에 씁니다)
    # 1. try: 로 시작한다
#|     try:
    # 2.   with open(path, encoding="utf-8") as input_file: 로 path 를 열어
#|         with open(path, encoding="utf-8") as input_file:
    # 3.     json.load 로 읽은 내용을 바로 리턴한다
#|             return json.load(input_file)
    # 4. except FileNotFoundError: 로 파일이 없을 때를 받는다
#|     except FileNotFoundError:
    # 5.   "[경고] 설정 파일 없음:" 과 path 를 출력하고
#|         print("[경고] 설정 파일 없음:", path)
    # 6.   default 를 리턴한다
#|         return default
    # 7. except json.JSONDecodeError: 로 JSON 이 깨졌을 때를 받는다
#|     except json.JSONDecodeError:
    # 8.   "[경고] 설정 파일 깨짐:" 과 path 를 출력하고
#|         print("[경고] 설정 파일 깨짐:", path)
    # 9.   default 를 리턴한다
#|         return default
```

- 골격의 주석은 모두 같은 위치에 적혀 있지만, 코드는 아래 칸 수만큼 들여 써야 합니다. 각 주석 바로 아래 줄에 씁니다.
- `load_json` 의 들여쓰기: 1번 `try:` 는 4칸, 2번 `with` 는 8칸, 3번 `return` 은 12칸, 4 · 7번 `except` 는 4칸, 5 · 6 · 8 · 9번은 8칸입니다.

<h3><code>config/users_broken.json</code></h3>

그대로 붙여 넣습니다. 마지막 항목 뒤에 쉼표가 남은 **일부러 깨진** 파일입니다. VS Code 가 이 파일에 빨간 줄을 긋는 것이 정상이니 쉼표를 지우지 않습니다. (`config/users_typo.json` 은 없는 파일이 목적이라 만들지 않습니다.)

<pre class="copyable"><code>{
  "seoyeon": {"role": "sales", "employed": true},
}</code></pre>

<h3><code>apply1-4_broken.py</code></h3>

그대로 붙여 넣습니다. 학생이 쓰는 줄은 없습니다. 1.2 의 세 경로를 `load_json` 으로 읽어 결과를 출력합니다.

```python
from config_loader import load_json                              # 방금 만든 안전한 읽기 함수를 불러온다

PATHS = [                                                        # 시험할 경로 세 개
    "config/users.json",                                         # 정상 파일
    "config/users_typo.json",                                    # 이름을 잘못 적은 경로(파일이 없음)
    "config/users_broken.json",                                  # 일부러 깨진 파일
]

for path in PATHS:                                               # 경로를 하나씩 꺼낸다
    users = load_json(path, {})                                  # 안전하게 읽고, 실패하면 빈 딕셔너리
    if "seoyeon" in users:                                       # seoyeon 이 있으면
        print(path, "-> 사용자", len(users), "명을 읽음, 판정을 계속한다")   # 읽은 사용자 수를 알린다
    else:                                                        # 없으면
        print(path, "-> 사용자 0 명, 등록된 사용자가 없다")   # 빈 설정이라는 것을 알린다
```

- `len(users)` 는 딕셔너리에 든 항목 수, 여기서는 읽은 사용자 수를 돌려줍니다.
- `load_json` 을 채우기 전에 실행하면 `TypeError: argument of type 'NoneType' is not iterable` 오류가 납니다. 함수가 아무것도 리턴하지 않아 `users` 가 `None` 이기 때문입니다. 본문을 채운 뒤에 실행합니다.

<h2>순서</h2>

1. **[VS Code]** `config_loader.py` 를 만들고(이미 있으면 열고) 내용을 지운 뒤 붙여 넣습니다.
   - **VS Code 에서 만들기**
     1. VS Code 왼쪽 목록에서 `access_control` 폴더를 클릭해 선택합니다(선택하지 않으면 다른 폴더에 만들어집니다).
     2. 목록 위쪽의 **새 파일**(New File, 파일 모양에 `+`) 아이콘을 누릅니다.
     3. 이름 칸에 `config_loader.py` 라고 입력하고 Enter 를 누릅니다.
     4. 열린 파일에 내용을 복사해 붙여 넣고 저장합니다.
2. **[VS Code]** `load_json` 본문을 직접 씁니다. 위 골격의 주석과 칸 수 안내를 보고 씁니다. `try` · `except` 는 함수 본문과 같은 깊이(4칸)이고, 그 안쪽은 4칸씩 더 들어갑니다.

<!-- checklist optional -->
- [ ] `config_loader.py` 의 `load_json` 본문을 직접 써서 저장했다
<!-- /checklist -->

3. **[VS Code]** 나머지 두 파일을 만들고 각각 붙여 넣습니다.
   - **VS Code 에서 만들기**: 파일마다 아래 네 가지를 반복합니다.
     1. VS Code 왼쪽 목록에서 `access_control` 폴더를 클릭해 선택합니다(선택하지 않으면 다른 폴더에 만들어집니다).
     2. 목록 위쪽의 **새 파일**(New File, 파일 모양에 `+`) 아이콘을 누릅니다.
     3. 이름 칸에 파일 이름을 입력하고 Enter 를 누릅니다. 이름은 차례로 `config/users_broken.json` · `apply1-4_broken.py` 입니다. `access_control` 을 선택한 채 `config/users_broken.json` 처럼 앞에 폴더를 붙여 적으면 `access_control` 안의 `config` 폴더에 만들어집니다.
     4. 열린 파일에 위 코드 상자의 내용을 복사해 붙여 넣고 저장합니다.

<!-- checklist optional -->
- [ ] `config/users_broken.json` 과 `apply1-4_broken.py` 를 만들어 붙여 넣고 저장했다
<!-- /checklist -->

4. **[터미널]** 위치가 `…/access_control` 인지 확인하고 실행합니다.
   ```bash
   pwd
   python apply1-4_broken.py
   ```
   - 명령 풀이: `python` 파이썬으로 파일을 실행 · `apply1-4_broken.py` 실행할 파일
5. 세 경로의 결과 세 줄과 경고 두 줄, 모두 다섯 줄이 나옵니다. 경고 두 줄이 어느 경로에서 나왔는지 봅니다.

<!-- checklist optional -->
- [ ] `python apply1-4_broken.py` 를 실행해 결과 세 줄과 경고 두 줄이 나왔다
<!-- /checklist -->

6. **[생각해 보기]** 아래 질문을 살펴보고, 남기고 싶은 고민과 확인한 결과는 블로그 글에 적어도 좋습니다.
   - (가) 실행한 출력을 보고, 경고 두 줄이 각각 어떤 오류 때문에 나왔는지 적어 주세요.
   - (나) [핵심 질문] 실패했을 때 프로그램을 멈추지 않고 빈 설정을 리턴하는 것이, 오류로 멈추는 것보다 왜 안전한가요? 「멈춘 뒤 현장에서 생기는 일」을 넣어 적어 주세요.
   - (다) [핵심 질문] 설정 파일이 깨져서 모두 거부되면 정산 업무가 멈춥니다. 운영자가 이 상황을 빨리 알고 복구하려면 판정 프로그램에 무엇을 추가하겠습니까? 두 가지 이상 적고, 그중 가장 먼저 할 것을 고른 이유를 적어 주세요.

<!-- checklist optional -->
- [ ] 위 질문에 대한 생각을 정리했다
<!-- /checklist -->

<!-- answer: 11|응용 1-4 정답 -->

## 응용 1-4 정리

<section class="practice-debrief">

권한 파일이 없어졌거나 JSON이 깨졌을 때, 서버가 읽을 수 없는 설정으로 요청을 허용하면 문제가 커집니다.

두 오류를 구분해 경고를 남기고 빈 설정으로 판정하도록 했습니다. 없는 경로와 깨진 파일을 각각 넣었을 때 사용자 수가 0으로 나오고 요청은 거부되는지 확인합니다. 경고를 읽으면 어느 파일부터 복구할지도 알 수 있습니다.

**더 생각해 보기**

정말로 사용자가 0명인 날과 설정을 읽지 못한 날을 운영자는 무엇으로 구별할 수 있을까요?

</section>

<details>
<summary>사용한 코드와 용어 찾아보기</summary>

<!-- page-figure -->

| 하려는 일 | 코드 · 말 |
|---|---|
| 오류가 나도 멈추지 않기 | `try:` … `except 오류이름:` |
| 파일이 없을 때 | `FileNotFoundError` |
| JSON 이 깨졌을 때 | `json.JSONDecodeError` |
| 실패하면 모두 막는 쪽으로 | 빈 설정 `{}` → 모든 사용자가 「등록되지 않은 사용자」로 거부 |
| 고장을 미리 시험 | 없는 경로 · 깨진 파일로 `load_json` 을 불러 경고와 빈 설정(사용자 0명)을 확인 |

</details>

---
