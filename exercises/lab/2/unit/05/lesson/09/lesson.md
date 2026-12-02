---
id: lab2-u05-l09
title: 고민하고 공유하기
render: markdown
---

# 고민하고 공유하기

## 고민하고 공유하기

`_posts`에서 실습 전에 만든 Lab 2 Unit 5 초안을 엽니다. 아직 글이 없으면 [블로그 초안 준비](__SITE__/exercises/lab/2/unit/5/lesson/8/page/1)에서 시작합니다.

**AI 요약을 받지 못해도 무엇으로 먼저 조사할 대상을 정할 수 있나요?**

초안 제목에 이 질문을 적습니다. 처음 읽는 사람도 알 수 있게 실습에서 무엇을 확인하려 했는지 설명하세요.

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

교재가 정한 조건은 ‘실습에서는 …로 정했다’고 밝힙니다. 내가 선택한 입력이나 비교 방법이 있다면 왜 그렇게 확인했는지 씁니다. 마지막으로 모아 둔 출력에서 한두 줄을 골라 그 값이 무엇을 보여 주는지 설명하세요. 예상과 달랐다면 마지막으로 확인한 값과 다음에 볼 곳까지 쓰면 됩니다.

<h2>근거를 찾는 힌트</h2>

단계 2에서 먼저 볼 대상의 순서와 점수를 확인하고, 단계 3에서 각 대상의 탐지 이유를 찾습니다. 단계 4에서 내 실행이 AI 요약을 받았는지, 대체 문장이 나왔는지도 확인하세요.

요약을 받지 못한 경우에는 대체 문구가 나왔다는 사실과 직접 확인한 조사 근거를 각각 한 줄로 남겨 보세요.

## 코드에서 근거 찾기

판단에 사용한 `event_summary.py`를 글에서 열 수 있게 연결합니다. 본문에는 내가 확인한 코드나 출력이 왜 이 질문의 근거인지 설명합니다.

<pre class="copyable"><code>[event_summary.py에서 확인한 처리 과정]({{ "/anomaly_detection/event_summary.py" | relative_url }})</code></pre>

## 공개 전 확인하고 올리기

글과 코드에서 비밀키, 개인정보, 실제 서비스 로그를 확인합니다. 초안의 `published: false` 줄을 지우고 저장하세요. 이미 공개한 글의 파일명과 날짜는 유지합니다.

**Lab 2 대표 글 고르기.** 다섯 편 가운데 질문과 근거가 가장 잘 연결된 글 하나를 엽니다. 머리말의 두 `---` 사이에 아래 두 줄을 넣고 요약을 내 결과로 바꿉니다. 이 Lab에서 이미 다른 대표 글을 골랐다면 그 글의 `featured: true`를 지웁니다.

<pre class="copyable"><code>featured: true
summary: "어떤 문제를 살펴봤고 무엇을 확인했는지 한 문장으로 씁니다."</code></pre>

저장소 루트(`network-study-notes`)에서 다음 명령을 차례로 실행합니다. `pwd`가 `anomaly_detection`로 끝나면 먼저 `cd ..`로 올라갑니다. 점검 오류가 나오면 고친 뒤 다시 실행하세요. 커밋하기 전에 목록에서 글과 공개할 실습 코드만 포함됐는지 확인합니다.

```bash
python check_publish.py
git status --short
git add _posts/ anomaly_detection/
git diff --cached --stat
git commit -m "Publish Lab 2 Unit 5 practice post"
git push
```

GitHub Pages의 **전체 글**에서 제목을 누르고 본문과 코드 링크를 열어 봅니다. 글이 보이지 않으면 [첫 화면 점검 안내](__SITE__/exercises/lab/1/unit/1/lesson/1/page/9)를 확인하세요.

<!-- checklist -->
- [ ] 독자가 제목에서 질문을, 본문에서 직접 확인한 근거를 찾을 수 있다
- [ ] 공개한 글을 열어 본문과 근거를 확인했다
- [ ] 블로그 홈의 대표 글에서 이번 Lab의 한 편과 요약을 확인했다
<!-- /checklist -->
