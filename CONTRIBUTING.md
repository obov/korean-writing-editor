# 기여 안내

korean-writing-editor에 관심을 가져 주셔서 감사합니다. 이 저장소는 한국어 글쓰기·편집 Agent Skill 하나와, 그 스킬을 검증하는 평가 자료로 이루어져 있습니다.

## 가장 도움이 되는 기여

1. **스킬이 잘못 고친 사례 제보.** 사실을 바꿨거나, 자료에 없는 내용을 더했거나, 멀쩡한 문장을 고친 경우입니다. 원문, 스킬의 출력, 무엇이 문제인지를 [이슈](../../issues/new/choose)로 알려 주세요. 평가 사례(`evals/cases/cases.json`)로 옮길 수 있는 사례가 가장 값집니다.
2. **한국어 원어민 평가.** 지금 평가는 언어 모델 평가자만 썼습니다. [evals/results/comparison.md](evals/results/comparison.md)를 읽고 어느 결과가 더 자연스러운지 의견을 주시면 큰 도움이 됩니다.
3. **판단 기준 개선.** `skills/korean-writing-editor/references/`의 신호 목록, 유형별 기준, 루브릭에 대한 제안입니다.

## 스킬을 고칠 때 지켜 주세요

- **기계적 규칙을 넣지 않습니다.** "~를 쓰지 마라", "문장은 N자 이하", "같은 어미는 N번까지" 같은 규칙은 받지 않습니다. 표현은 문제일 수 있다는 **신호**로 적고, 괜찮은 경우를 함께 적습니다. 배경은 [docs/design-decisions.md](docs/design-decisions.md)에 있습니다.
- **우선순위를 바꾸지 않습니다.** 사실 > 목적 > 명료성 > 자연스러움 > 일관성 > 간결성 > 문체 > 형식. 자연스럽게 만들려고 사실을 바꾸는 변경은 받지 않습니다.
- **평가 사례 문장을 스킬에 넣지 않습니다.** `evals/cases/`의 문장이 `references/`에 들어가면 평가가 오염됩니다(필수 예시 A~E는 예외로 이미 분리 보고 중).
- **SKILL.md는 짧게 유지합니다.** 자세한 내용은 `references/`에 두고 SKILL.md에서 안내합니다.
- **근거를 남깁니다.** 판단 기준을 바꾸면 PR에 이유와, 바뀌기 전후로 달라지는 사례를 적어 주세요. 설계 결정을 바꾸는 경우 `docs/design-decisions.md`에 항목을 추가합니다.

## 확인 방법

```bash
npm install
npm run build          # ChatGPT · Claude plugin 묶음 (.mext/targets/)
npm test               # 묶음 점검
python3 -m py_compile skills/korean-writing-editor/scripts/preservation_check.py
```

판단 기준을 바꿨다면, 관련 평가 사례를 다시 돌려 결과를 PR에 붙여 주세요. 실행 방법은 [evals/README.md](evals/README.md)에 있습니다. 전체 평가를 다시 돌릴 필요는 없고, 바뀐 기준과 관련된 사례와 회귀 확인용 사례 몇 개면 충분합니다.

## 파일을 고칠 때

- 맨 위의 `LICENSE`, `ATTRIBUTIONS.md`를 고치면 `skills/korean-writing-editor/` 안의 복사본도 같이 고칩니다(배포 묶음에는 스킬 폴더만 들어갑니다).
- 버전을 올릴 때는 `skills/korean-writing-editor/SKILL.md`의 `metadata.version`, `mext.config.ts`의 `plugin.version`, `package.json`의 `version`을 함께 바꿉니다.
- 다른 스킬·저장소의 내용을 참고했다면 `ATTRIBUTIONS.md`에 출처와 라이선스를 적습니다.

## 행동 강령

이 프로젝트는 [행동 강령](CODE_OF_CONDUCT.md)을 따릅니다. 참여하면 이를 지키는 데 동의한 것으로 봅니다.

## 라이선스

기여한 내용은 이 저장소의 [MIT 라이선스](LICENSE)로 배포됩니다.
