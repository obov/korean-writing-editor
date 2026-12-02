#!/usr/bin/env python3
"""평가자 판정을 조건별로 집계하고, 보존 점검 신호와 나란히 비교표를 만든다.

입력:
  evals/results/blind/key.json
  evals/results/judgments/*.json   (평가자별 판정, 형식은 evals/README.md)
  evals/results/raw/*.json         (조건별 결과)
출력:
  evals/results/summary.md, evals/results/summary.json
  evals/results/comparison.md      (사람이 읽는 사례별 나란히 보기)
"""
from __future__ import annotations

import glob
import json
import os
import statistics
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "skills", "korean-writing-editor", "scripts"))
import preservation_check as pc  # noqa: E402

CASES = os.path.join(ROOT, "evals", "cases", "cases.json")
RES = os.path.join(ROOT, "evals", "results")
REQUIRED = {"A", "B1", "B2", "C", "D", "E"}  # 스킬 examples.md에 같은 문장이 있음(오염 가능)
UNCHANGED_EXPECTED = {"E", "T11", "T12", "T13", "T16"}

LABELS = {
    "C0_no_skill": "스킬 미적용",
    "C1_daleseo_humanizer": "DaleSeo humanizer",
    "C2_kskill_korean_humanizer": "k-skill korean-humanizer",
    "C3_blader_humanizer": "blader humanizer",
    "C4_korean_writing_editor": "korean-writing-editor",
}


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def main() -> None:
    cases = {c["id"]: c for c in load(CASES)["cases"]}
    key = load(os.path.join(RES, "blind", "key.json"))["key"]
    raw = {os.path.splitext(os.path.basename(p))[0]: load(p) for p in sorted(glob.glob(os.path.join(RES, "raw", "*.json")))}
    judgments = {os.path.splitext(os.path.basename(p))[0]: load(p) for p in sorted(glob.glob(os.path.join(RES, "judgments", "*.json")))}

    # per (judge, case, condition) rows
    rows = []
    for judge, jd in judgments.items():
        for cid, per in jd.items():
            if cid not in key:
                continue
            ranking = per.get("ranking", [])
            for label, cond in key[cid].items():
                v = per.get("candidates", {}).get(label)
                if v is None:
                    continue
                crit = v.get("success", [])
                rows.append({
                    "judge": judge, "case": cid, "cond": cond,
                    "gate_fail": bool(v.get("gate_fail")),
                    "gates": v.get("gates", []),
                    "success_rate": (sum(1 for x in crit if x) / len(crit)) if crit else None,
                    "natural": v.get("naturalness"),
                    "over_edit": bool(v.get("over_edit")),
                    "rank": (ranking.index(label) + 1) if label in ranking else None,
                    "n_cands": len(key[cid]),
                })

    def agg(filter_fn):
        out = {}
        for cond in sorted({r["cond"] for r in rows}):
            rs = [r for r in rows if r["cond"] == cond and filter_fn(r)]
            if not rs:
                continue
            sr = [r["success_rate"] for r in rs if r["success_rate"] is not None]
            nat = [r["natural"] for r in rs if isinstance(r["natural"], (int, float))]
            rk = [(r["rank"] - 1) / max(r["n_cands"] - 1, 1) for r in rs if r["rank"]]
            out[cond] = {
                "n": len(rs),
                "gate_fail_rate": round(sum(r["gate_fail"] for r in rs) / len(rs), 3),
                "success_rate": round(statistics.mean(sr), 3) if sr else None,
                "naturalness": round(statistics.mean(nat), 2) if nat else None,
                "over_edit_rate": round(sum(r["over_edit"] for r in rs) / len(rs), 3),
                "norm_rank": round(statistics.mean(rk), 3) if rk else None,
            }
        return out

    edit_ids = {cid for cid, c in cases.items() if c["mode"] in ("edit", "write")}
    summary = {
        "all_edit_write": agg(lambda r: r["case"] in edit_ids),
        "held_out(T*,W01)": agg(lambda r: r["case"] in edit_ids and r["case"] not in REQUIRED),
        "required(A-E)": agg(lambda r: r["case"] in REQUIRED),
        "should_stay_unchanged": agg(lambda r: r["case"] in UNCHANGED_EXPECTED),
        "diagnose_evaluate": agg(lambda r: cases[r["case"]]["mode"] in ("diagnose", "evaluate")),
    }

    # judge agreement on gate_fail
    agree = {}
    judges = sorted(judgments)
    if len(judges) >= 2:
        pairs = {}
        for r in rows:
            pairs.setdefault((r["case"], r["cond"]), {})[r["judge"]] = r["gate_fail"]
        both = [v for v in pairs.values() if len(v) == len(judges)]
        same = sum(1 for v in both if len(set(v.values())) == 1)
        agree = {"gate_fail_agreement": f"{same}/{len(both)}"}

    # mechanical preservation signals and exact-unchanged
    mech = {}
    for cond, res in raw.items():
        ws, unchanged_ok, cr = [], 0, []
        for cid, out in res.items():
            c = cases.get(cid)
            if not c or c["mode"] != "edit":
                continue
            src = c.get("source")
            rep = pc.analyze(c["input"], out["final"], src)
            ws.append(len(rep["warnings"]))
            cr.append(rep["info"]["어절_변경률(%)"])
            if cid in UNCHANGED_EXPECTED and out["final"].strip() == c["input"].strip():
                unchanged_ok += 1
        mech[cond] = {
            "mean_signal_count": round(statistics.mean(ws), 2) if ws else None,
            "mean_change_rate": round(statistics.mean(cr), 1) if cr else None,
            "kept_verbatim_of_5_good_texts": unchanged_ok,
        }

    with open(os.path.join(RES, "summary.json"), "w", encoding="utf-8") as f:
        json.dump({"summary": summary, "agreement": agree, "mechanical": mech, "rows": rows}, f, ensure_ascii=False, indent=2)

    md = ["# 평가 집계", "",
          "지표: gate_fail_rate(실패 조건 해당 비율, 낮을수록 좋음), success_rate(성공 기준 충족 비율), naturalness(1~5), over_edit_rate(과잉 수정 판정 비율), norm_rank(0=1위, 1=꼴찌).",
          f"평가자: {', '.join(judges)}  {agree}", ""]
    for name, tbl in summary.items():
        md += [f"## {name}", "", "| 조건 | n | 실패조건 | 성공기준 | 자연스러움 | 과잉수정 | 순위(정규화) |", "|---|---|---|---|---|---|---|"]
        for cond, s in tbl.items():
            md.append(f"| {LABELS.get(cond, cond)} | {s['n']} | {s['gate_fail_rate']} | {s['success_rate']} | {s['naturalness']} | {s['over_edit_rate']} | {s['norm_rank']} |")
        md.append("")
    md += ["## 기계적 보존 신호 (preservation_check, edit 사례)", "", "| 조건 | 평균 신호 수 | 평균 어절 변경률(%) | 손대지 않아야 할 글 5개 중 그대로 둔 수 |", "|---|---|---|---|"]
    for cond, m in sorted(mech.items()):
        md.append(f"| {LABELS.get(cond, cond)} | {m['mean_signal_count']} | {m['mean_change_rate']} | {m['kept_verbatim_of_5_good_texts']} |")
    with open(os.path.join(RES, "summary.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")

    # side-by-side comparison for human readers
    cm = ["# 사례별 나란히 보기", "", "한국어 독자가 수정 전후를 직접 비교할 수 있도록 모든 조건의 최종 결과를 그대로 싣는다.", ""]
    for cid, c in cases.items():
        cm += [f"## {cid}. {c['title']}", "", f"- 유형: {c['genre']} / 모드: {c['mode']}", "", "**원문(요청)**", "", "> " + c["input"].replace("\n", "\n> "), ""]
        for cond in sorted(raw):
            if cid in raw[cond]:
                cm += [f"**{LABELS.get(cond, cond)}**", "", "> " + raw[cond][cid]["final"].strip().replace("\n", "\n> "), ""]
    with open(os.path.join(RES, "comparison.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(cm))
    print(open(os.path.join(RES, "summary.md"), encoding="utf-8").read())


if __name__ == "__main__":
    main()
