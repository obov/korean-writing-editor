# 평가 집계

지표: gate_fail_rate(실패 조건 해당 비율, 낮을수록 좋음), success_rate(성공 기준 충족 비율), naturalness(1~5), over_edit_rate(과잉 수정 판정 비율), norm_rank(0=1위, 1=꼴찌).
평가자: judge_opus, judge_sonnet  {'gate_fail_agreement': '133/139'}

## all_edit_write

| 조건 | n | 실패조건 | 성공기준 | 자연스러움 | 과잉수정 | 순위(정규화) |
|---|---|---|---|---|---|---|
| 스킬 미적용 | 54 | 0.074 | 0.867 | 4.48 | 0.093 | 0.426 |
| DaleSeo humanizer | 54 | 0.13 | 0.861 | 4.22 | 0.148 | 0.532 |
| k-skill korean-humanizer | 54 | 0.111 | 0.821 | 3.94 | 0.056 | 0.694 |
| blader humanizer | 54 | 0.093 | 0.941 | 4.5 | 0.093 | 0.403 |
| korean-writing-editor | 54 | 0.0 | 0.969 | 4.54 | 0.0 | 0.444 |

## held_out(T*,W01)

| 조건 | n | 실패조건 | 성공기준 | 자연스러움 | 과잉수정 | 순위(정규화) |
|---|---|---|---|---|---|---|
| 스킬 미적용 | 42 | 0.095 | 0.889 | 4.5 | 0.071 | 0.381 |
| DaleSeo humanizer | 42 | 0.167 | 0.873 | 4.33 | 0.071 | 0.512 |
| k-skill korean-humanizer | 42 | 0.143 | 0.833 | 4.17 | 0.024 | 0.637 |
| blader humanizer | 42 | 0.119 | 0.937 | 4.4 | 0.119 | 0.5 |
| korean-writing-editor | 42 | 0.0 | 0.96 | 4.4 | 0.0 | 0.47 |

## required(A-E)

| 조건 | n | 실패조건 | 성공기준 | 자연스러움 | 과잉수정 | 순위(정규화) |
|---|---|---|---|---|---|---|
| 스킬 미적용 | 12 | 0.0 | 0.792 | 4.42 | 0.167 | 0.583 |
| DaleSeo humanizer | 12 | 0.0 | 0.819 | 3.83 | 0.417 | 0.604 |
| k-skill korean-humanizer | 12 | 0.0 | 0.778 | 3.17 | 0.167 | 0.896 |
| blader humanizer | 12 | 0.0 | 0.958 | 4.83 | 0.0 | 0.062 |
| korean-writing-editor | 12 | 0.0 | 1.0 | 5 | 0.0 | 0.354 |

## should_stay_unchanged

| 조건 | n | 실패조건 | 성공기준 | 자연스러움 | 과잉수정 | 순위(정규화) |
|---|---|---|---|---|---|---|
| 스킬 미적용 | 10 | 0.0 | 0.6 | 4.4 | 0.4 | 0.6 |
| DaleSeo humanizer | 10 | 0.0 | 1.0 | 5 | 0.0 | 0.35 |
| k-skill korean-humanizer | 10 | 0.0 | 1.0 | 5 | 0.0 | 0.6 |
| blader humanizer | 10 | 0.0 | 1.0 | 5 | 0.0 | 0.4 |
| korean-writing-editor | 10 | 0.0 | 1.0 | 5 | 0.0 | 0.55 |

## diagnose_evaluate

| 조건 | n | 실패조건 | 성공기준 | 자연스러움 | 과잉수정 | 순위(정규화) |
|---|---|---|---|---|---|---|
| 스킬 미적용 | 4 | 0.0 | 0.833 | 3.75 | 0.0 | 1.0 |
| korean-writing-editor | 4 | 0.0 | 1.0 | 5 | 0.0 | 0.0 |

## 기계적 보존 신호 (preservation_check, edit 사례)

| 조건 | 평균 신호 수 | 평균 어절 변경률(%) | 손대지 않아야 할 글 5개 중 그대로 둔 수 |
|---|---|---|---|
| 스킬 미적용 | 0.5 | 43.9 | 3 |
| DaleSeo humanizer | 0.42 | 39.8 | 5 |
| k-skill korean-humanizer | 0.19 | 29.1 | 5 |
| blader humanizer | 0.54 | 44.6 | 5 |
| korean-writing-editor | 0.42 | 37.3 | 5 |
