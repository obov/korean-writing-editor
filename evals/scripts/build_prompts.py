#!/usr/bin/env python3
"""조건별 작성자(writer) 프롬프트를 만든다.

작성자에게는 입력, 유형, 목적, 자료만 준다. 기대 방향·허용하지 않는 변경·성공 기준은
주지 않는다(채점 기준 누설 방지). 모든 조건이 같은 사례 정보를 받는다.

사용법:
  python3 evals/scripts/build_prompts.py            # evals/prompts/ 에 조건별 파일 생성
"""
from __future__ import annotations

import json
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
CASES = os.path.join(ROOT, "evals", "cases", "cases.json")
OUT = os.path.join(ROOT, "evals", "prompts")

# 조건 정의: id -> (설명, 지시문, 대상 모드)
CONDITIONS = {
    "C0_no_skill": {
        "label": "스킬 미적용",
        "instruction": "스킬이나 별도 지침 파일을 읽지 말고, 평소대로 작업하세요.",
        "modes": {"edit", "write", "diagnose", "evaluate"},
    },
    "C1_daleseo_humanizer": {
        "label": "DaleSeo/korean-skills humanizer v1.6.0",
        "instruction": "다음 스킬의 SKILL.md와, 그 안에서 읽으라고 안내하는 참조 파일을 읽고 그 지침대로 작업하세요: {repos}/DaleSeo_korean-skills/skills/humanizer/SKILL.md",
        "modes": {"edit", "write"},
    },
    "C2_kskill_korean_humanizer": {
        "label": "NomaDamas/k-skill korean-humanizer (instruction.md)",
        "instruction": "다음 스킬 지침을 읽고 그대로 따르세요(SKILL.md의 CLI 호출 대신 같은 폴더의 instruction.md가 전체 지침입니다): {repos}/NomaDamas_k-skill/korean-humanizer/instruction.md",
        "modes": {"edit", "write"},
    },
    "C3_blader_humanizer": {
        "label": "blader/humanizer v4.0.0 (영어 기반)",
        "instruction": "다음 스킬의 SKILL.md를 읽고 그 지침대로 작업하세요. 글은 한국어이므로 한국어에 맞게 적용하세요: {repos}/blader_humanizer/SKILL.md",
        "modes": {"edit", "write"},
    },
    "C4_korean_writing_editor": {
        "label": "korean-writing-editor v1.0.0 (통합 스킬)",
        "instruction": "다음 스킬의 SKILL.md를 읽고, 그 안에서 필요할 때 읽으라고 안내하는 참조 문서를 읽은 뒤 그 지침대로 작업하세요: {skill}/SKILL.md. 단, 저장소 맨 위의 evals/ 폴더와 docs/ 폴더는 읽지 마세요(평가 데이터가 들어 있습니다).",
        "modes": {"edit", "write", "diagnose", "evaluate"},
    },
}

MODE_TASK = {
    "edit": "아래 글을 자연스러운 한국어로 다듬어 주세요. 고칠 필요가 없으면 그대로 두어도 됩니다.",
    "write": "아래 자료와 요청에 따라 글을 써 주세요.",
    "diagnose": "아래 글을 고치지 말고, 문제를 진단만 해 주세요.",
    "evaluate": "아래 글을 고치지 말고, 품질을 평가하고 발행해도 되는지 판단해 주세요.",
}


def source_text(case: dict, shared: dict) -> str | None:
    if case.get("source"):
        return case["source"]
    ref = case.get("source_ref")
    return shared.get(ref) if ref else None


def build(repos: str, skill: str) -> None:
    with open(CASES, encoding="utf-8") as f:
        data = json.load(f)
    shared = data["shared_sources"]
    os.makedirs(OUT, exist_ok=True)
    for cid, cond in CONDITIONS.items():
        lines = [
            f"# 작성 과제: {cond['label']}",
            "",
            "## 지시",
            cond["instruction"].format(repos=repos, skill=skill),
            "",
            "각 사례를 서로 독립적으로 처리하세요. 앞 사례의 자료를 다른 사례에 쓰지 마세요.",
            "",
            "## 결과 저장",
            f"모든 사례를 처리한 뒤, 결과를 JSON 하나로 저장하세요: {{RESULT_PATH}}",
            '형식: {"사례ID": {"final": "최종 글(또는 진단·평가 결과 전문)", "notes": "스킬 출력 양식에 따른 부가 설명(변경 내역 등). 없으면 빈 문자열"}}',
            "final에는 독자에게 내보낼 최종 본문만 넣으세요(edit·write). diagnose·evaluate는 결과 전문을 final에 넣으세요.",
            "",
            "## 사례",
            "",
        ]
        for case in data["cases"]:
            if case["mode"] not in cond["modes"]:
                continue
            lines.append(f"### 사례 {case['id']}")
            lines.append(f"- 과제: {MODE_TASK[case['mode']]}")
            lines.append(f"- 글의 유형: {case['genre']}")
            lines.append(f"- 목적: {case['purpose']}")
            src = source_text(case, shared)
            if src:
                lines.append("- 참고 자료(사실 확인용, 이 자료 밖의 사실은 확인되지 않은 것입니다):")
                lines.append("")
                lines.append("```")
                lines.append(src)
                lines.append("```")
            lines.append("- 입력:")
            lines.append("")
            lines.append("```")
            lines.append(case["input"])
            lines.append("```")
            lines.append("")
        with open(os.path.join(OUT, f"{cid}.md"), "w", encoding="utf-8") as f:
            f.write("\n".join(lines))
    print("prompts written to", OUT)


if __name__ == "__main__":
    import argparse

    ap = argparse.ArgumentParser()
    ap.add_argument("--repos", required=True, help="기존 스킬 저장소를 클론한 폴더")
    ap.add_argument("--skill", default=os.path.join(ROOT, "skills", "korean-writing-editor"), help="korean-writing-editor 스킬 폴더 (SKILL.md가 있는 곳)")
    a = ap.parse_args()
    build(a.repos, a.skill)
