# 출처와 라이선스

korean-writing-editor는 아래 공개 스킬을 조사하고 그 개념, 분류, 절차를 참고해 새로 쓴 스킬이다. 원문 문장이나 예문을 그대로 복사하지 않았다. 언어 현상 자체를 가리키는 짧은 패턴 이름(예: "~에 있어서", "not X but Y")만 공유한다. 참고한 모든 저장소는 MIT 라이선스다. MIT 조건에 따라 각 저작권 표시를 아래에 남긴다.

## 참고한 저장소

| 저장소 | 커밋 | 저작권 | 라이선스 | 참고한 것 |
|---|---|---|---|---|
| [DaleSeo/korean-skills](https://github.com/DaleSeo/korean-skills) | ae12ba2 | Copyright (c) 2026 Dale Seo | MIT | 한국어 번역투 패턴 분류와 "자연스러운 경우" 형식, 의미 보존 자체검증 항목, style-guide의 일관성 범주, grammar-checker의 확신도 구분 |
| [NomaDamas/k-skill](https://github.com/NomaDamas/k-skill) (korean-humanizer) | c41a117 | Copyright (c) 2026 (NomaDamas, 기여자 happy-nut 외) | MIT | 4대 철칙, 트리아지, 오탐 방지 목록과 사람 글의 신호, 감사 루프 상한 |
| [epoko77-ai/im-not-ai](https://github.com/epoko77-ai/im-not-ai) | e9793d7 | Copyright (c) 2026 epoko77-ai | MIT | 한국어 AI 티 분류 체계(간접 참고), 서법(양태) 보존 게이트 개념, 문자 변경률의 한계 관찰 |
| [blader/humanizer](https://github.com/blader/humanizer) | a32f244 | Copyright (c) 2025 Siqi Chen | MIT | 무대 연출·부풀리기·잘못된 독자 패턴군, 재작성 후 남기 쉬운 신호 점검, 입력 내 지시문 무시, "When not to act" |
| [petergyang/no-ai-slop](https://github.com/petergyang/no-ai-slop) | 000650b | Copyright (c) 2026 Peter Yang | MIT | Edit/Detect 분리, 최소 유효 수정, 이식성 테스트, 해석적 메타담화, pass/fail 자가 점검 |
| [madebybeings/human-copywriting-skill](https://github.com/madebybeings/human-copywriting-skill) | 2feda9c | Copyright (c) 2026 Made By Beings | MIT | "편집 문제이지 어휘 문제가 아니다", 구조→어휘 순서, 선별, 암시와 독자 신뢰, 끝맺음 테스트, 사실·목소리 불변량, 가짜 인간다움 금지, "다르게가 아니라 낫게" 종료 기준, 표시만 하는 검사 스크립트 원칙 |
| [AshwinSathian/humanize-writing-skill](https://github.com/AshwinSathian/humanize-writing-skill) | b28a65f | Copyright (c) 2026 Ashwin Sathian | MIT | 지어내기 금지를 유일한 절대 규칙으로, 범위(Scope) 규정, 패턴 치환 점검, 블라인드 비교 검증 방법 |

human-copywriting-skill의 NOTICE에 따라, 그 저장소가 참고한 원출처도 밝힌다: Stephen Offer의 [human-voice](https://github.com/stephenoffer/human-voice)(MIT), blader/humanizer(MIT), Wikipedia "Signs of AI writing"(CC BY-SA 4.0, 범주 아이디어만), StoryScope(arXiv:2604.03136, CC0). 이 스킬은 이 원출처들을 직접 읽거나 인용하지 않았다.

## 사용하지 않은 것

- DaleSeo humanizer가 인용한 KatFishNet 논문의 수치: 원문을 확인하지 않아 인용하지 않았다.
- 각 스킬의 예문: 모두 새로 썼다.
- 각 스킬의 스크립트 코드: `scripts/preservation_check.py`는 새로 작성했다.

## MIT 라이선스 허가 문구

위 저장소들은 다음 문구의 MIT 라이선스로 배포된다(저작권자 이름만 다름).

> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:
>
> The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.
>
> THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

## 평가 자료

`evals/cases/`의 입력 글은 이 저장소를 위해 새로 썼다. 예시 A~E의 문장과 「100일의 거짓말」 관련 사실은 이 스킬의 요구 사항 문서에서 가져왔으며, 실제 작품과 대조하지 않았다.
