# 대조군 정의

모든 조건은 같은 모델(Claude Opus 5.5, `claude-opus-5-5`), 같은 입력(evals/prompts/의 사례 블록), 같은 실행 형태(조건당 서브에이전트 1개가 모든 사례를 처리)로 실행했다. 조건 사이의 차이는 "읽고 따르라는 지침 파일"뿐이다.

| 조건 ID | 설명 | 지침 | 처리한 사례 |
|---|---|---|---|
| C0_no_skill | 스킬 미적용 | 없음. "자연스러운 한국어로 다듬어 주세요"와 사례 정보만 | 29 (edit·write·diagnose·evaluate) |
| C1_daleseo_humanizer | DaleSeo/korean-skills humanizer v1.6.0 | `skills/humanizer/SKILL.md` + 참조 문서 | 27 (edit·write) |
| C2_kskill_korean_humanizer | NomaDamas/k-skill korean-humanizer | `korean-humanizer/instruction.md` (CLI가 출력하는 전체 지침과 같은 원문) | 27 |
| C3_blader_humanizer | blader/humanizer v4.0.0 (영어 기반) | `SKILL.md`, "한국어에 맞게 적용하라"는 한 줄 추가 | 27 |
| C4_korean_writing_editor | 이 스킬 v1.0.0 | `SKILL.md` + 필요한 참조 문서. evals/, docs/ 읽기 금지 | 29 |

기존 스킬 세 개는 diagnose·evaluate 모드를 설계 범위에 두지 않으므로 해당 사례(D01, V01)에서 제외했다. no-ai-slop, human-copywriting, humanize-writing은 영어 전용이고 blader/humanizer와 성격이 겹쳐, 실행 비용을 줄이려고 대조군에서 뺐다(조사·채택 분석은 docs/에 있다).

기존 스킬의 원본은 각 저장소의 커밋(docs/research.md §1)에서 가져왔고 수정하지 않았다.
