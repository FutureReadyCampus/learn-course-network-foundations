---
id: m5-u05-l07
title: 블로그 초안 준비
render: markdown
---

# 블로그 초안 준비

## 실습 전에 글 파일 열기

VS Code에서 저장소 `network-study-notes`를 엽니다. 블로그를 처음 설정한다면 [GitHub Pages 설정 안내](__SITE__/exercises/module/3/unit/1/lesson/1/page/4)를 먼저 따라 하세요.

1. 저장소 바로 아래에 `_posts` 폴더를 만듭니다. 이미 있으면 그 폴더를 엽니다.
2. **New File**을 누르고 `YYYY-MM-DD-recheck-policy.md`처럼 이름을 짓습니다. `YYYY-MM-DD`는 작성일로 바꿉니다. 이번 Unit에 쓴 글이 이미 있으면 파일명과 날짜를 그대로 두고 그 글을 이어 씁니다.
3. 새 파일에만 아래 틀을 복사하고 `date`를 파일명의 날짜와 맞춥니다. `published: false`는 초안을 블로그 목록에서 숨깁니다. GitHub에 올린 원본은 저장소에서 읽을 수 있으니 실습 데이터만 씁니다.

<pre class="copyable"><code>---
layout: post
title: "저장된 요청으로 승인 결정을 다시 계산하는 이유"
date: 2026-11-20
module: 5
unit: 5
published: false
---

&#35;# 문제

&#35;# 선택과 이유

&#35;# 검증 결과
</code></pre>

<h2>이번 Unit의 글 주제</h2>

**저장된 요청으로 승인 결정을 다시 계산하는 이유**

실습 5-2의 `gate_off_log.json`에서 INC-405의 저장된 결정과 실행 여부를 확인하고, 같은 알림을 단계 2의 정책 점검 결과에서 찾습니다. 직접 확인한 출력이나 상태 한두 줄을 위 파일의 ‘검증 결과’에 메모해 두세요.

<!-- checklist -->
- [ ] 이번 Unit의 초안을 열고 실습에서 확인할 근거를 찾을 위치를 확인했다
<!-- /checklist -->
