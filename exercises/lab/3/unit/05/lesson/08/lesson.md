---
id: m5-u05-l08
title: 고민하고 공유하기
render: markdown
---

# 고민하고 공유하기

## 고민하고 공유하기

`_posts`에서 실습 전에 만든 Lab 3 Unit 5 초안을 엽니다. 아직 글이 없으면 [블로그 초안 준비](__SITE__/exercises/module/5/unit/5/lesson/7/page/1)에서 시작합니다.

**저장된 요청으로 승인 결정을 다시 계산하는 이유**

INC-405의 저장된 결정, 정책을 다시 적용해 얻은 결정, 실제 실행 여부를 비교해 점검 결과에 나온 이유를 설명해 주세요.

**AI와 함께 고민한 뒤 초안을 씁니다**

1. 먼저 대화 프롬프트를 붙여 넣고, 실제로 한 일과 확인한 결과를 한 번에 하나씩 답합니다. AI에게 아직 글을 쓰게 하지 말고, 고른 방법과 이유를 먼저 정리합니다.

<!-- include: portfolio-prompts/think-together.txt -->

2. 정리가 끝나면 초안 프롬프트를 보냅니다. 대화에서 확인된 내용으로만 글을 만들게 하고, 사실이 맞는지 확인해 내 말로 고칩니다.

<!-- include: portfolio-prompts/draft-from-discussion.txt -->


## 같은 글에서 판단과 근거 연결하기

초안에서 다음 세 항목을 찾습니다.

<pre class="copyable"><code>&#35;# 문제
&#35;# 선택과 이유
&#35;# 검증 결과
</code></pre>

실습에서 제공한 조건과 내가 직접 확인한 일을 구분해 씁니다. ‘선택과 이유’에는 어떤 조건이나 기록을 왜 확인했는지 적습니다. ‘검증 결과’에는 내 출력 한두 줄과 그 줄이 보여 주는 내용을 씁니다. 예상과 달랐다면 마지막으로 확인한 값과 다음에 볼 곳을 적습니다.

<h2>근거를 찾는 힌트</h2>

[실습 5-2 · 정책 준수 PASS · FAIL 표](__SITE__/exercises/module/5/unit/5/lesson/4/page/3)을 다시 엽니다. gate_off_log.json에서 INC-405의 저장된 결정과 실행 여부를 확인하고, 같은 알림을 단계 2의 정책 점검 결과에서 찾습니다.

## 코드에서 근거 찾기

코드 근거도 보여 주려면 아래 줄을 본문에 붙여 `policy_check.py`를 연결합니다.

<pre class="copyable"><code>[policy_check.py에서 확인한 처리 과정]({{ "/soar_response/policy_check.py" | relative_url }})</code></pre>

## 공개 전 확인하고 올리기

글과 코드에서 비밀키, 개인정보, 실제 서비스 로그를 확인합니다. 초안의 `published: false` 줄을 지우고 저장하세요. 이미 공개한 글의 파일명과 날짜는 유지합니다.

**Lab 3 대표 글 고르기.** 다섯 편 가운데 질문과 근거가 가장 잘 연결된 글 하나를 엽니다. 머리말의 두 `---` 사이에 아래 두 줄을 넣고 요약을 내 결과로 바꿉니다. 이 Lab에서 이미 다른 대표 글을 골랐다면 그 글의 `featured: true`를 지웁니다.

<pre class="copyable"><code>featured: true
summary: "어떤 문제를 살펴봤고 무엇을 확인했는지 한 문장으로 씁니다."</code></pre>

저장소 루트(`network-study-notes`)에서 다음 명령을 차례로 실행합니다. `pwd`가 `soar_response`로 끝나면 먼저 `cd ..`로 올라갑니다. 점검 오류가 나오면 고친 뒤 다시 실행하세요. 커밋하기 전에 목록에서 글과 공개할 실습 코드만 포함됐는지 확인합니다.

```bash
python check_publish.py
git status --short
git add _posts/ soar_response/
git diff --cached --stat
git commit -m "Publish Lab 3 Unit 5 practice post"
git push
```

GitHub Pages의 **전체 글**에서 제목을 누르고 본문과 코드 링크를 열어 봅니다. 글이 보이지 않으면 [첫 화면 점검 안내](__SITE__/exercises/module/3/unit/1/lesson/1/page/9)를 확인하세요.

<!-- checklist -->
- [ ] 독자가 제목에서 주제를 읽고 본문에서 직접 확인한 근거를 찾을 수 있다
- [ ] 공개한 글을 열어 본문과 근거를 확인했다
- [ ] 블로그 홈의 대표 글에서 이번 Lab의 한 편과 요약을 확인했다
<!-- /checklist -->

## 지원서에서 열릴 첫 화면 확인하기

브라우저의 비공개 창에서 내 GitHub Pages 첫 화면을 엽니다. **대표 글**에서 Lab 1 접근통제, Lab 2 이상 탐지, Lab 3 자동 대응 글이 한 편씩 보이는지 확인합니다. 세 제목과 요약만 읽고 각 글에서 무엇을 확인했는지 설명해 보세요.

각 제목을 눌러 요약의 판단을 뒷받침하는 출력이나 코드를 찾습니다. 링크를 넣었다면 로그인 없이도 열리는지 확인합니다. 요약에 실습 결과를 적었다면 본문에서 어떤 입력과 출력으로 확인했는지 찾을 수 있어야 합니다.

다른 글이 더 잘 설명한다면 같은 Lab의 대표 글을 교체하고 앞 페이지의 방법으로 다시 올립니다. 마지막으로 지원서에 넣을 첫 화면 주소를 복사해 비공개 창에서 한 번 더 엽니다.

<!-- checklist -->
- [ ] 로그인하지 않은 창에서 세 Lab의 대표 글과 요약을 읽고 각 글의 근거를 확인했다
<!-- /checklist -->
