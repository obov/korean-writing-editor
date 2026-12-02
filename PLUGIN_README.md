# Korean Writing Editor

한국어 글을 **쓰고, 진단하고, 고치고, 평가하는** 스킬입니다. 내용을 이해한 편집자처럼 사실과 의미를 지키면서, 독자에게 문제가 되는 부분만 원인에 맞는 범위로 고칩니다. 이미 자연스러운 문장은 그대로 둡니다. AI 문체를 숨기거나 탐지기를 피하는 도구가 아닙니다.

## 설치

Claude Code:

```bash
/plugin install korean-writing-editor --marketplace obov/korean-writing-editor#dist
```

ChatGPT: [Releases](https://github.com/obov/korean-writing-editor/releases/latest)의 `-chatgpt.zip`을 Plugins > Upload plugin에 올립니다.

## 이렇게 요청하세요

- "이 문단 자연스럽게 다듬어줘" → 수정본, 변경 내역, 보존 확인
- "고치지 말고 뭐가 어색한지만 알려줘" → 원인·심각도별 진단
- "이 원고 발행해도 될지 평가해줘" → 실패 조건, 항목별 점수, 판정
- "이 자료로 해요체 500자 글 써줘" → 자료의 사실만으로 쓴 글

원 자료(기사, 대본 요약, 사실 목록)를 함께 주면 사실 오류를 확인하고 모호한 표현을 구체적으로 바꿉니다. 자료가 없으면 원문 밖의 사실을 더하지 않습니다.

## 다루는 문제

주어·서술어 호응, 어휘 결합, 번역투, 의미 중복, 과잉 설명, 정보 나열과 과잉 압축, 인위적 해석, 글 구성, 문맥 부족. 블로그, 뉴스 정리, 줄거리 요약, 제품 소개, 기술 문서, 튜토리얼, 해설, 에세이, 마케팅 글의 기준이 따로 있습니다.

---

A Korean writing and editing skill (write, diagnose, edit, evaluate) that preserves facts and meaning and fixes only what readers would stumble on.

- 소스·평가 결과: https://github.com/obov/korean-writing-editor
- 문의: https://github.com/obov/korean-writing-editor/issues
- 개인정보 처리방침: https://github.com/obov/korean-writing-editor/blob/main/PRIVACY.md
- 라이선스: MIT
