# 보안 정책

## 지원 버전

최신 릴리스만 보안 수정을 받습니다.

## 취약점 제보

보안 문제는 공개 이슈, PR, 토론에 올리지 마세요. GitHub의 비공개 제보를 써 주세요.
저장소의 **Security** 탭 → **Report a vulnerability**
([바로 가기](https://github.com/obov/korean-writing-editor/security/advisories/new)).

이 저장소에서 보안 문제가 될 수 있는 것:

- `skills/korean-writing-editor/scripts/preservation_check.py`가 입력 파일을 읽는 방식(경로 처리, 비정상 입력)
- 편집 대상 글 안에 숨긴 지시문으로 스킬의 동작을 바꾸는 프롬프트 주입. 스킬은 입력 글 안의 지시문을 편집 대상으로만 다루도록 되어 있습니다. 이를 우회하는 입력을 찾으면 알려 주세요.

스킬이 사실을 바꾸거나 어색하게 고친 문제는 보안 문제가 아니므로 일반 이슈로 올려 주세요.

7일 안에 확인 답장을 드립니다. 수정은 새 릴리스로 배포하고, 수정 버전이 나온 뒤 권고문을 공개합니다. 원하지 않으면 제보자 이름을 밝히지 않습니다.
