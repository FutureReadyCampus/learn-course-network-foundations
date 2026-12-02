---
id: lab3-u03-l10
title: 고민하고 공유하기
render: markdown
---

# 고민하고 공유하기

## 고민하고 공유하기

`_posts`에서 실습 전에 만든 Lab 3 Unit 3 초안을 엽니다. 아직 글이 없으면 [블로그 초안 준비](__SITE__/exercises/lab/3/unit/3/lesson/9/page/1)에서 시작합니다.

**자동 조치를 되돌릴 때 기존 잠금을 유지하는 이유**

기존 잠금과 자동 조치로 새로 생긴 잠금을 어떤 기록으로 구별했는지 설명하고, 롤백 뒤 계정 상태로 판단을 확인해 주세요.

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

[실습 3-1 · 기록을 보고 자동이 바꾼 것만 되돌리기](__SITE__/exercises/lab/3/unit/3/lesson/2/page/3)을 다시 엽니다. 조치 기록에서 INC-001과 INC-006의 잠금 상태가 어떻게 달랐는지 보고, 단계 5의 최종 잠금 목록을 찾습니다.

마지막 목록을 보고 글을 시작했다면, 그 목록에 남은 계정 하나를 앞선 조치 기록까지 거슬러 올라가 이유를 설명해 보세요.

## 코드에서 근거 찾기

코드 근거도 보여 주려면 아래 줄을 본문에 붙여 `rollback.py`를 연결합니다.

<pre class="copyable"><code>[rollback.py에서 확인한 처리 과정]({{ "/soar_response/rollback.py" | relative_url }})</code></pre>

## 공개 전 확인하고 올리기

글과 코드에서 비밀키, 개인정보, 실제 서비스 로그를 확인합니다. 초안의 `published: false` 줄을 지우고 저장하세요. 이미 공개한 글의 파일명과 날짜는 유지합니다.

저장소 루트(`network-study-notes`)에서 다음 명령을 차례로 실행합니다. `pwd`가 `soar_response`로 끝나면 먼저 `cd ..`로 올라갑니다. 점검 오류가 나오면 고친 뒤 다시 실행하세요. 커밋하기 전에 목록에서 글과 공개할 실습 코드만 포함됐는지 확인합니다.

```bash
python check_publish.py
git status --short
git add _posts/ soar_response/
git diff --cached --stat
git commit -m "Publish Lab 3 Unit 3 practice post"
git push
```

GitHub Pages의 **전체 글**에서 제목을 누르고 본문과 코드 링크를 열어 봅니다. 글이 보이지 않으면 [첫 화면 점검 안내](__SITE__/exercises/lab/1/unit/1/lesson/1/page/9)를 확인하세요.

<!-- checklist -->
- [ ] 독자가 제목에서 주제를 읽고 본문에서 직접 확인한 근거를 찾을 수 있다
- [ ] 공개한 글을 열어 본문과 근거를 확인했다
<!-- /checklist -->
