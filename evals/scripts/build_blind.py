#!/usr/bin/env python3
"""조건별 결과를 익명화해 평가자(judge) 입력을 만든다.

- 사례마다 조건 결과를 섞고 X1, X2 … 라벨을 붙인다(시드 고정).
- 평가자에게는 사례의 판정 기준(보존 대상, 허용하지 않는 변경, 성공 기준)을 준다.
  작성자에게는 주지 않았던 정보다.
- 라벨과 조건의 대응은 key.json에만 저장한다. 평가자는 이 파일을 보지 않는다.

사용법:
  python3 evals/scripts/build_blind.py [--seed 20261202]
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import random

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
CASES = os.path.join(ROOT, "evals", "cases", "cases.json")
RAW = os.path.join(ROOT, "evals", "results", "raw")
OUT = os.path.join(ROOT, "evals", "results", "blind")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=20261202)
    args = ap.parse_args()
    rng = random.Random(args.seed)

    with open(CASES, encoding="utf-8") as f:
        data = json.load(f)
    shared = data["shared_sources"]
    results = {}
    for path in sorted(glob.glob(os.path.join(RAW, "*.json"))):
        cond = os.path.splitext(os.path.basename(path))[0]
        with open(path, encoding="utf-8") as f:
            results[cond] = json.load(f)

    os.makedirs(OUT, exist_ok=True)
    key: dict = {}
    md = ["# 블라인드 평가 입력", "",
          "각 사례의 후보(X1, X2 …)는 서로 다른 작성 조건의 결과입니다. 어떤 조건인지는 알려 주지 않습니다.", ""]
    for case in data["cases"]:
        cid = case["id"]
        entries = [(cond, res[cid]["final"]) for cond, res in results.items() if cid in res]
        if not entries:
            continue
        rng.shuffle(entries)
        key[cid] = {}
        md.append(f"## 사례 {cid}: {case['title']}")
        md.append(f"- 모드: {case['mode']}")
        md.append(f"- 유형: {case['genre']} / 목적: {case['purpose']}")
        src = case.get("source") or (shared.get(case["source_ref"]) if case.get("source_ref") else None)
        if src:
            md += ["- 자료:", "", "```", src, "```"]
        md += ["- 원문(또는 요청):", "", "```", case["input"], "```"]
        md.append("- 관찰되는 문제(출제자 기준): " + ("; ".join(case["observed_problems"]) or "없음"))
        md.append("- 보존해야 할 것: " + "; ".join(case["must_preserve"]))
        md.append("- 기대하는 방향: " + "; ".join(case["expected_direction"]))
        md.append("- 허용하지 않는 변경: " + "; ".join(case["disallowed_changes"]))
        md.append("- 성공 기준: " + " / ".join(f"({i+1}) {s}" for i, s in enumerate(case["success_criteria"])))
        md.append("")
        for i, (cond, text) in enumerate(entries, 1):
            label = f"X{i}"
            key[cid][label] = cond
            md += [f"### {cid}-{label}", "", "```", text.strip(), "```", ""]
    with open(os.path.join(OUT, "judge_input.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md))
    with open(os.path.join(OUT, "key.json"), "w", encoding="utf-8") as f:
        json.dump({"seed": args.seed, "key": key}, f, ensure_ascii=False, indent=2)
    print(f"cases: {len(key)}  conditions: {sorted(results)}")


if __name__ == "__main__":
    main()
