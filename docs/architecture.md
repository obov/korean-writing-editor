# 구조

## 1. 파일 구조

```text
korean-writing-editor/                   # 저장소 (mext plugin 전용 프로젝트)
├── skills/korean-writing-editor/        # 스킬 본체. 배포 묶음에는 이 폴더만 들어간다
│   ├── SKILL.md                         # 실행 지침: 원칙 5개, 모드 선택, 7단계 흐름, 종료 조건, 참조 안내
│   ├── references/                      # 필요할 때만 읽는 상세 지침 (Progressive Disclosure)
│   │   ├── modes.md                     # 모드별 입력·절차·출력 양식
│   │   ├── writing-principles.md        # 이해→독자 질문→선별→관계 연결 (Write, 문단 재구성)
│   │   ├── korean-naturalness.md        # 의미 호응, 연어, 조사, 번역투 판단 순서, 대명사, 명사화·피동, 화법, 안 쓰는 표현
│   │   ├── linguistic-patterns.md       # 번역투·AI 상투 신호표 + "괜찮은 경우", 리듬·서식 신호
│   │   ├── discourse-and-coherence.md   # 나열, 압축, 관계 누락, 중복, 과잉 설명, 인위적 해석·연결
│   │   ├── content-editing.md           # 글 전체 진단, 수정 범위, 보존 전략, 수정 기법, 회귀 방지
│   │   ├── genre-guidelines.md          # 9개 유형별 독자·구성·깊이·문체·해석 허용도
│   │   ├── preservation-rules.md        # 사실 장부, 보존 등급, 정보 추가 기준, 감사 6항
│   │   ├── evaluation-rubric.md         # 실패 조건 G1~G4, 11개 항목 수준 기술, 유형별 적용, 발행 판정
│   │   └── examples.md                  # 예시 A~G 판단 사례 (허용 수정 / 허용하지 않는 변경)
│   ├── scripts/
│   │   └── preservation_check.py        # 원문↔수정본 보존 신호 보고 (판정하지 않음)
│   ├── LICENSE                          # 맨 위 LICENSE 복사본 (묶음에 함께 배포)
│   └── ATTRIBUTIONS.md                  # 맨 위 ATTRIBUTIONS.md 복사본
├── evals/
│   ├── README.md                    # 평가 설계, 실행 방법, 결과 해석, 한계
│   ├── cases/cases.json             # 29개 사례 (필수 예시 A~E 포함)
│   ├── prompts/                     # 조건별 작성자 과제, 평가자 지시
│   ├── scripts/                     # 프롬프트 생성, 익명화, 집계
│   ├── baseline/                    # 대조군 정의
│   └── results/                     # raw 결과, 블라인드 입력, 판정, 집계, 나란히 보기
├── docs/                            # 조사·비교·충돌 해결·구조·설계 결정 (스킬 실행 시 읽지 않음)
├── assets/icon.svg · icon.png       # plugin 아이콘 (ChatGPT logo · composerIcon, Claude icon)
├── PLUGIN_README.md                 # plugin 묶음의 README (plugin.readme, Claude 디렉터리 제출 요건)
├── PRIVACY.md                       # 개인정보 처리방침 (수집 없음)
├── mext.config.ts                   # plugin 설정 (ChatGPT · Claude)
├── package.json                     # devDependency @obov/mext 0.13.0, build · test 스크립트
├── README.md
├── ATTRIBUTIONS.md
└── LICENSE
```

## 2. Agent Skills 표준 준수

Agent Skills 명세(agentskills.io)의 요구 사항을 따른다.

- `SKILL.md`에 YAML 프런트매터 `name`, `description`.
- `name`은 소문자·숫자·하이픈, 64자 이내, 디렉터리 이름과 같음: `korean-writing-editor`.
- `description`은 1024자 이내. 무엇을 하는지와 언제 쓰는지(트리거 문구)를 함께 담는다.
- 선택 필드 `license`, `compatibility`, `metadata` 사용. `allowed-tools`는 하네스마다 도구 이름이 달라 넣지 않았다.
- 선택 디렉터리 `references/`, `scripts/` 사용. 참조는 SKILL.md에서 상대 경로로 한 단계만 연결한다.
- SKILL.md 본문은 500줄 이내로 유지한다(현재 약 150줄).

특정 하네스 기능(서브에이전트, 슬래시 명령, 특정 도구 이름)에 의존하지 않는다. 파일을 읽을 수 있는 에이전트라면 동작하고, 스크립트는 선택 사항이다.

## 3. Progressive Disclosure

| 단계 | 로드되는 것 | 크기 |
|---|---|---|
| 1. 발견 | name + description | 약 700자 |
| 2. 활성화 | SKILL.md 본문 | 약 150줄 |
| 3. 필요 시 | 현재 층위·유형에 해당하는 참조 문서 하나 또는 둘 | 문서당 100~250줄 |

SKILL.md는 판단 원칙과 흐름만 담고, 신호 목록·예문·루브릭 수준 기술은 참조로 뺐다. 짧은 문장 하나를 고치는 작업은 SKILL.md와 korean-naturalness.md 정도만 읽으면 된다. SKILL.md의 진단 층위 표가 어느 문서를 읽을지 알려 준다.

## 4. 실행 흐름

```mermaid
flowchart TD
    R[요청] --> M{모드 선택}
    M -->|자료만| W[Write]
    M -->|고치지 말고 문제만| DG[Diagnose]
    M -->|고쳐 줘| E[Edit]
    M -->|평가만| EV[Evaluate]

    subgraph 공통
      U[1 Understand<br/>사실 장부·관계 불명 표시] --> P[2 Plan<br/>유형·독자 질문·보존 대상]
    end

    W --> U
    DG --> U
    E --> U
    EV --> U

    P -->|Write| DR[3 Draft]
    P -->|Diagnose/Edit| D4[4 Diagnose<br/>글→문단→문장, 원인 층위·심각도]
    P -->|Evaluate| G[7 Evaluate<br/>게이트 G1~G4 → 항목 점수 → 판정]

    D4 -->|Diagnose| OUT1[진단 보고]
    D4 -->|Edit| ED[5 Edit<br/>원인 범위만 수정]
    DR --> AU
    ED --> AU[6 Audit<br/>감사 6항 + preservation_check]
    AU -->|문제| ED
    AU -->|통과| G
    G -->|치명·주요 남음, 2회 미만| ED
    G -->|종료 조건| OUT2[결과 + 변경 내역 + 보존 확인]
```

## 5. 판단 체계

판단은 세 축으로 이뤄진다.

1. **원인 층위**: 의미 / 표현 / 문장 구성 / 담화 / 글 구조 / 형식. 층위가 수정 범위를 정한다.
2. **심각도**: 치명 / 주요 / 보통 / 경미. 독자에게 생기는 문제의 크기. 심각도가 수정 여부를 정한다(경미는 기본적으로 고치지 않는다).
3. **우선순위**: 사실 > 목적 > 명료성 > 자연스러움 > 일관성 > 간결성 > 문체 > 형식. 두 수정이 부딪힐 때 우선순위가 이긴다.

신호(특정 표현)는 이 세 축에 들어가기 전 단계의 후보일 뿐이다. 신호가 독자에게 실제 문제를 만들 때만 층위·심각도를 받는다.

## 6. 보존 체계

- **사실 장부**: 이해 단계에서 만든다. 대상·사건·결과·관계(관계 불명 포함)·수치·부정·양태·출처·범위.
- **보존 등급**: 절대 보존 / 의미 보존 / 기본 보존 / 변경 가능.
- **정보 추가 기준**: 자료에 있는 것만. 없으면 줄이기·표시·질문.
- **감사 6항**: 사실 변경, 정보 손실, 근거 없는 추가, 문체, 새 문제, 과잉 수정.
- **기계 보조**: preservation_check.py가 수치·고유명사 후보·부정·양태·인용·새 인과/평가 표지·어미 체계를 보고. 판정은 하지 않는다.
- **종료 조건**: 최대 2회, "다르기만 한 수정" 감지 시 중단, 회귀 시 마지막 통과 버전.
