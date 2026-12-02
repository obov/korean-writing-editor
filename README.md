<img src="assets/icon.svg" width="72" alt="" align="right">

# korean-writing-editor

[![ci](https://github.com/obov/korean-writing-editor/actions/workflows/ci.yml/badge.svg)](https://github.com/obov/korean-writing-editor/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

한국어 글을 **쓰고, 진단하고, 고치고, 평가하는** Agent Skill입니다.

AI 문체를 지우거나 탐지기를 피하는 도구가 아닙니다. 내용을 이해한 편집자가 하듯, 사실과 의미를 지키면서 독자에게 문제가 되는 부분만 원인에 맞는 범위로 고칩니다. 이미 자연스러운 문장은 그대로 둡니다.

```
원문: 100일의 거짓말은 이가경이 사토를 직접 사살하며 작전을 완수하는 결말이에요.
      홍석원·유소란·김태웅은 목숨을 잃고, 이가경은 살아남아요.

수정: 100일의 거짓말은 이가경이 사토를 직접 사살하며 작전을 완수하는 것으로 끝나요.
      작전은 성공하지만 홍석원·유소란·김태웅은 목숨을 잃고, 이가경은 살아남아요.

이유: ① 드라마(주어)와 결말(서술어)의 의미 호응
      ② 작전 성공과 동료의 죽음이 관계 없이 나열됨 → 대조로 연결
      (자료가 인과를 말하지 않으므로 "그 대가로"는 쓰지 않음)
```

## 무엇이 다른가

- **표현이 아니라 원인을 진단합니다.** 의미, 표현, 문장 구성, 담화, 글 구조, 형식의 여섯 층위로 문제를 나누고, 층위에 맞는 범위만 고칩니다. 낱말 문제로 문단을 갈아엎지 않고, 구조 문제를 낱말 바꾸기로 덮지 않습니다.
- **기존 한국어 humanizer가 다루지 않던 문제를 다룹니다.** 주어·서술어의 의미 호응, 정보 나열과 과잉 압축, 의미 중복, 과잉 설명, 인위적 해석과 억지 대조, 글의 목적과 구성.
- **사실 장부와 "관계 불명".** 고치기 전에 사실과 사건 사이의 관계를 적고, 자료가 관계를 말하지 않으면 "관계 불명"으로 둡니다. 연결을 매끄럽게 하려고 인과를 지어내는 실수를 막습니다.
- **금지 목록이 아니라 신호 목록.** 번역투나 상투 표현은 "문제일 수 있다는 신호"이고, 항목마다 "괜찮은 경우"를 함께 적었습니다. 횟수 제한, 문장 길이 제한, 어미 할당은 없습니다.
- **네 가지 모드.** Write(자료로 새 글), Diagnose(고치지 않고 문제 분석), Edit(필요한 곳만 수정), Evaluate(루브릭 점수와 발행 판정).
- **점수로 상쇄되지 않는 실패 조건.** 사실 왜곡, 핵심 정보 손실, 근거 없는 정보 추가, 사용자 제약 위반은 다른 점수가 아무리 높아도 실패입니다.
- **9개 글 유형별 기준.** 정보성 블로그, 뉴스, 줄거리 요약, 제품 소개, 기술 문서, 튜토리얼, 해설, 에세이, 마케팅마다 구성·설명 깊이·해석 허용도가 다릅니다.

## 설치

**Claude Code**

```bash
claude plugin marketplace add "obov/korean-writing-editor#dist"
claude plugin install korean-writing-editor@korean-writing-plugins
# 또는 한 줄로 (Claude Code 2.1.292+)
claude plugin install korean-writing-editor --marketplace "obov/korean-writing-editor#dist"
```

`dist` 브랜치에는 CI가 빌드한 plugin 묶음(스킬, 아이콘, README)만 있습니다. 평가 자료와 문서는 설치되지 않습니다.

**ChatGPT**: [Releases](https://github.com/obov/korean-writing-editor/releases/latest)에서 `korean-writing-editor-<버전>-chatgpt.zip`을 내려받아 ChatGPT > Plugins > Upload plugin에 올립니다.

**스킬 폴더 복사 (Claude Code, Codex CLI 등)**

```bash
cp -r skills/korean-writing-editor ~/.claude/skills/     # Claude Code 개인 스킬
cp -r skills/korean-writing-editor ~/.codex/skills/      # Codex CLI
```

폴더 이름은 `korean-writing-editor`로 유지하세요(`name` 필드와 같아야 합니다). 스킬 폴더를 지원하지 않는 하네스라면 작업 지시에 "`skills/korean-writing-editor/SKILL.md`를 읽고 따르라"고 적으세요. 특정 도구 이름에 의존하지 않습니다.

## plugin 빌드와 배포 (mext)

[mext](https://www.npmjs.com/package/@obov/mext) 0.13.0으로 스킬 하나를 ChatGPT · Claude plugin으로 묶습니다. MCP 명령어 없는 plugin 전용 프로젝트이고, 설정은 `mext.config.ts`에 있습니다.

```bash
npm install
npm run build             # .mext/targets/openai · .mext/targets/claude
npm run build:upload      # .mext/targets/openai-upload.zip (ChatGPT 업로드용)
npm run build:portal      # .mext/targets/openai-portal.zip (ChatGPT 공개 디렉터리 제출용, 제출 규칙 검사)
npm run build:claude      # .mext/targets/claude (dist 브랜치와 같은 내용)
npm run validate:claude   # claude plugin validate --profile directory (디렉터리 제출 기준)
npm test                  # 묶음 점검
```

- 묶음에는 `skills/korean-writing-editor/`(`scripts/` 제외), `assets/icon.png`, plugin README(`PLUGIN_README.md`, 설정 `plugin.readme`), `LICENSE`만 들어갑니다. `scripts/preservation_check.py`는 Claude 디렉터리가 인증 조직이 아닌 곳의 스크립트를 받지 않아 plugin 묶음에서 뺐습니다. 스킬 폴더를 직접 복사하면 함께 설치됩니다. `evals/`, `docs/`는 배포되지 않습니다.
- main에 push하면 `publish` 워크플로가 Claude 묶음을 `dist` 브랜치에 커밋합니다. `v<버전>` 태그를 push하면 ChatGPT 업로드용·공개 제출용 ZIP과 Claude 묶음 ZIP을 GitHub Release에 올립니다.
- 버전을 올릴 때는 `skills/korean-writing-editor/SKILL.md`의 `metadata.version`, `mext.config.ts`의 `plugin.version`, `package.json`의 `version`을 함께 바꿉니다(워크플로가 일치를 검사합니다). 스킬 폴더의 `LICENSE`, `ATTRIBUTIONS.md`는 맨 위 파일의 복사본입니다.
- 아이콘 원본은 `assets/icon.svg`이고, `rsvg-convert -w 1024 -h 1024 assets/icon.svg -o assets/icon.png`로 PNG를 만듭니다(Claude 디렉터리는 PNG·JPEG만 받습니다).

## 사용 예

```
이 문단 자연스럽게 다듬어줘. 드라마 결말 정리 블로그 글이야. (자료: …)
→ Edit: 수정본 + 변경 내역 + 보존 확인

이 글 고치지 말고 뭐가 어색한지만 알려줘.
→ Diagnose: 원문 인용 · 유형 · 심각도 · 이유 · 개선 방향

이 원고 발행해도 될지 평가해줘. 원 자료도 같이 줄게.
→ Evaluate: 실패 조건 · 항목별 점수와 근거 · 판정 · 우선 수정 사항

이 기사 메모로 해요체 500자 뉴스 정리 글 써줘.
→ Write: 완성된 글 + 확인이 필요한 부분
```

자료(원본 기사, 대본 요약, 사실 목록)를 함께 주면, 모호한 표현을 자료의 구체 정보로 바꾸고 사실 오류를 확인할 수 있습니다. 자료가 없으면 원문 밖의 사실을 더하지 않습니다.

## 보존 점검 스크립트 (선택)

스킬 폴더를 직접 복사해 설치한 경우에만 들어 있습니다(plugin 설치본에는 없고, 스킬은 같은 항목을 직접 대조합니다).

```bash
python3 skills/korean-writing-editor/scripts/preservation_check.py --before 원문.txt --after 수정본.txt [--source 자료.txt] [--json]
```

수치, 고유명사 후보, 부정, 양태(가능·당위·추정·예측), 직접 인용, 새로 생긴 인과·평가 표지, 어미 체계, 어절 변경률을 비교해 **신호만** 보고합니다. 판정은 하지 않습니다. Python 3.9+ 표준 라이브러리만 씁니다.

## 구조

```
skills/korean-writing-editor/   스킬 본체 (배포 대상)
  SKILL.md                      실행 지침 (원칙, 모드, 흐름, 종료 조건)
  references/                   필요할 때만 읽는 상세 지침 10개
  scripts/                      preservation_check.py
evals/                          평가 사례 29개, 실행·익명화·집계 스크립트, 결과
docs/                           조사, 스킬 비교, 충돌 해결, 구조, 설계 결정
assets/                         plugin 아이콘 (SVG 원본, PNG)
PLUGIN_README.md                plugin 묶음에 들어가는 README
mext.config.ts, package.json    plugin 빌드 설정
```

자세한 구조는 [docs/architecture.md](docs/architecture.md), 설계 근거는 [docs/design-decisions.md](docs/design-decisions.md)에 있습니다.

## 평가 결과

모델 Claude Opus 5.5, 사례 29개, 5개 조건(스킬 미적용, DaleSeo humanizer, k-skill korean-humanizer, blader humanizer, 이 스킬)을 같은 입력으로 실행하고, 두 평가자(Opus, Sonnet)가 블라인드로 판정했습니다.

| 조건 | 실패 조건(사실 왜곡·지어내기 등) | 성공 기준 충족 | 자연스러움 | 과잉 수정 |
|---|---|---|---|---|
| 스킬 미적용 | 7.4% | 86.7% | 4.48 | 9.3% |
| DaleSeo humanizer | 13.0% | 86.1% | 4.22 | 14.8% |
| k-skill korean-humanizer | 11.1% | 82.1% | 3.94 | 5.6% |
| blader humanizer | 9.3% | 94.1% | 4.50 | 9.3% |
| **korean-writing-editor** | **0%** | **96.9%** | **4.54** | **0%** |

- 다른 조건에서는 전언("~로 알려졌다")을 확정 진술로 바꾸기, 가능 표현을 단정으로 바꾸기, 자료에 없는 감상("묵직한 여운이 남는 결말이에요", "저는 그 장면이 꽤 오래 기억에 남았어요") 추가가 나왔습니다. 이 스킬에서는 나오지 않았습니다.
- 사례 안 순위는 blader humanizer와 스킬 미적용보다 조금 뒤였습니다. 확신이 약한 곳을 보수적으로 남긴 탓입니다.
- 평가에서 찾은 약점 세 가지(합친 문장 안의 중복, 한 문장에 겹친 번역투, 분량 확인)를 v1.0.1에서 고치고 해당 사례를 다시 돌려 확인했습니다.

자세한 내용: [evals/results/REPORT.md](evals/results/REPORT.md) · 모든 조건의 결과 나란히 보기: [evals/results/comparison.md](evals/results/comparison.md) · 평가 설계: [evals/README.md](evals/README.md)

## 한계

- **한국어 원어민 평가를 하지 않았습니다.** 평가자는 언어 모델(Claude 계열) 두 개이고, 작성자와 같은 계열입니다. comparison.md로 직접 비교해 보시길 권합니다.
- 사례 29개, 조건당 1회 실행이라 표본이 작고 통계 검정을 하지 않았습니다. 사례와 성공 기준을 스킬 작성자가 썼습니다.
- 필수 예시 A~E의 문장은 스킬의 `references/examples.md`에도 있어 이 스킬에 유리합니다(집계에서 분리 보고).
- 강한 기반 모델에서는 스킬 미적용과의 차이가 주로 사실 보존과 불필요한 수정 방지에서 나타납니다. 약한 모델에서의 효과는 확인하지 않았습니다.
- 「100일의 거짓말」 관련 사실은 요구 사항 문서의 예문에서만 가져왔고 실제 작품과 대조하지 않았습니다.
- 맞춤법·띄어쓰기 규범 검사는 중심 기능이 아닙니다. 규칙 기반 최종 검수는 별도 맞춤법 검사기를 쓰세요.
- `preservation_check.py`는 형태 기반이라 고유명사 후보 추정 등에 오탐·미탐이 있습니다. 판정에 쓰지 마세요.
- 원문의 장식적 대구를 풀다가 더 평이한 대구로 다시 세우는 경향(T15)이 남아 있습니다.

## 기여

스킬이 사실을 바꿨거나 멀쩡한 문장을 고친 사례, 한국어 원어민의 결과 비교 의견이 가장 도움이 됩니다. [CONTRIBUTING.md](CONTRIBUTING.md)와 [행동 강령](CODE_OF_CONDUCT.md)을 읽어 주세요. 보안 문제는 [SECURITY.md](SECURITY.md)의 방법으로 비공개 제보해 주세요. 이 plugin은 어떤 정보도 수집하지 않습니다([개인정보 처리방침](PRIVACY.md)).

## 출처

DaleSeo/korean-skills, NomaDamas/k-skill, epoko77-ai/im-not-ai, blader/humanizer, petergyang/no-ai-slop, madebybeings/human-copywriting-skill, AshwinSathian/humanize-writing-skill(모두 MIT)을 조사해 개념을 참고했습니다. 자세한 내용과 저작권 표시는 [ATTRIBUTIONS.md](ATTRIBUTIONS.md)에 있습니다.

## 라이선스

[MIT](LICENSE)

---

**English**: A Korean writing and editing Agent Skill (write, diagnose, edit, evaluate) that preserves facts and meaning and fixes only what readers would stumble on, by cause. It is not an AI-detector evasion tool. Packaged as a ChatGPT and Claude Code plugin with [mext](https://www.npmjs.com/package/@obov/mext). Documentation is in Korean.
