#!/usr/bin/env python3
"""preservation_check.py - 원문과 수정본의 보존 신호를 비교한다 (판정하지 않음).

korean-writing-editor 스킬의 감사(Audit) 단계를 돕는 도구다.
정규표현식으로 찾을 수 있는 것만 찾는다: 수치, 고유명사 후보, 부정, 양태,
직접 인용, 새로 생긴 인과·평가 표지, 어절 변경률, 어미 체계.
의미적 판단(사실이 같은 뜻인지, 추가된 인과가 자료에 있는지)은 하지 않는다.

사용법:
  python3 preservation_check.py --before 원문.txt --after 수정본.txt
  python3 preservation_check.py --before 원문.txt --after 수정본.txt --source 자료.txt --json
  python3 preservation_check.py --before-text "..." --after-text "..."

종료 코드: 0 = 보고 완료 (경고 여부와 무관). 2 = 입력 오류.
표준 라이브러리만 사용한다 (Python 3.9+).
"""
from __future__ import annotations

import argparse
import difflib
import json
import re
import sys
from collections import Counter

# ---------------------------------------------------------------- 패턴

NUM_RE = re.compile(r"\d[\d,\.]*\s*(?:%|퍼센트|년|월|일|시|분|초|명|개|건|원|만|억|조|배|회|차|위|kg|km|m|cm|GB|MB)?")
QUOTE_RE = re.compile(r"[\"“]([^\"”]{1,200})[\"”]")
SENT_SPLIT_RE = re.compile(r"(?<=[.!?。])\s+|\n+")

NEGATION_RE = re.compile(r"(않|없|못하|못 |아니|아닌|말아|마라|금지)")
MODALITY = {
    "가능(~ㄹ 수 있다)": re.compile(r"[ㄹ을를]?\s*수\s*(있|없)"),
    "당위(~해야)": re.compile(r"(해야|어야|아야|여야)\s*(한|합|하|해|된|됩|돼)"),
    "추정(~것 같다/보인다/듯)": re.compile(r"(것\s*같|로\s*보인|으로\s*보인|듯하|듯싶|것으로\s*추정|로\s*추정)"),
    "예측(~ㄹ 것이다)": re.compile(r"(ㄹ|을|할|될|일)\s*것(이다|입니다|이에요|이야|으로\s*보)"),
    "가능성(~ㄹ 수도)": re.compile(r"수도\s*있"),
}
CAUSAL_MARKERS = [
    "때문에", "덕분에", "탓에", "대가로", "결국", "그래서", "따라서", "그 결과",
    "바람에", "으로 인해", "로 인해", "그 과정에서", "끝에",
]
EVAL_MARKERS = [
    "의미 있", "의미있", "깊은", "숭고", "안타깝", "가슴 아프", "감동", "여운", "특별한",
    "중요한 역할", "상징", "이정표", "혁신적", "획기적", "압도적", "진정한", "놀라운",
    "따뜻", "새로운 삶", "희생", "비극", "아름다운",
]
ENDING_PATTERNS = {
    "합쇼체": re.compile(r"(습니다|ㅂ니다|십시오|습니까|입니다|됩니다|합니다)[.!?]?$"),
    "해요체": re.compile(r"(요)[.!?]?$"),
    "해라체": re.compile(r"(다|라|냐|자)[.!?]?$"),
}
DASH_RE = re.compile(r"[—–]")
PARTICLE_TAIL_RE = re.compile(r"(은|는|이|가|을|를|의|에게|와|과|도|만|에서|으로|로)$")


def sentences(text: str) -> list[str]:
    return [s.strip() for s in SENT_SPLIT_RE.split(text) if s and s.strip()]


def eojeol(text: str) -> list[str]:
    return re.findall(r"\S+", text)


def numbers(text: str) -> Counter:
    return Counter(m.group(0).replace(" ", "") for m in NUM_RE.finditer(text))


def proper_noun_candidates(texts: list[str]) -> set[str]:
    """고유명사 후보: 가운뎃점 나열 요소, 따옴표 안 낱말, 여러 번 나오는 2~4음절 명사 덩어리.

    한국어 형태소 분석기 없이 추정하므로 오탐이 많다. 보고용이다.
    """
    cands: set[str] = set()
    joined = "\n".join(t for t in texts if t)
    for m in re.finditer(r"([가-힣A-Za-z0-9]{2,6})(?:·([가-힣A-Za-z0-9]{2,6}))+", joined):
        for part in m.group(0).split("·"):
            cands.add(PARTICLE_TAIL_RE.sub("", part) or part)
    # 주격/주제/목적격 조사 앞의 2~4음절 덩어리가 2회 이상
    stems = Counter(re.findall(r"([가-힣]{2,4})(?=(?:은|는|이|가|을|를|의|에게|와|과)\b)", joined))
    for s, c in stems.items():
        if c >= 2:
            cands.add(s)
    for m in re.finditer(r"[A-Z][A-Za-z0-9\-]+", joined):
        cands.add(m.group(0))
    return cands


def count_in(text: str, term: str) -> int:
    return text.count(term)


def modality_counts(text: str) -> dict[str, int]:
    return {k: len(p.findall(text)) for k, p in MODALITY.items()}


def ending_profile(text: str) -> dict[str, int]:
    prof = Counter()
    for s in sentences(text):
        s2 = re.sub(r"[\"'”’)\]]+$", "", s)
        for name, pat in ENDING_PATTERNS.items():
            if pat.search(s2):
                prof[name] += 1
                break
        else:
            prof["기타"] += 1
    return dict(prof)


def change_rate(before: str, after: str) -> float:
    a, b = eojeol(before), eojeol(after)
    if not a:
        return 0.0
    sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
    same = sum(blk.size for blk in sm.get_matching_blocks())
    return round(100.0 * (1 - same / max(len(a), 1)), 1)


def untouched_sentences(before: str, after: str) -> tuple[int, int]:
    bs = sentences(before)
    norm_after = re.sub(r"\s+", " ", after)
    kept = sum(1 for s in bs if re.sub(r"\s+", " ", s) in norm_after)
    return kept, len(bs)


def analyze(before: str, after: str, source: str | None = None) -> dict:
    report: dict = {"warnings": [], "info": {}}
    w = report["warnings"]

    # 1. 수치
    nb, na = numbers(before), numbers(after)
    lost = list((nb - na).elements())
    added = list((na - nb).elements())
    if source:
        ns = numbers(source)
        added = [x for x in added if x not in ns]
    if lost:
        w.append({"type": "수치 감소", "items": lost, "note": "원문에 있던 수치·날짜가 수정본에 없음. 의도적 삭제인지 확인"})
    if added:
        w.append({"type": "수치 추가", "items": added, "note": "원문(과 자료)에 없던 수치가 생김. 근거 확인"})

    # 2. 고유명사 후보
    cands = proper_noun_candidates([before, source or ""])
    missing = sorted(c for c in cands if count_in(before, c) > 0 and count_in(after, c) == 0)
    if missing:
        w.append({"type": "고유명사 후보 누락", "items": missing, "note": "후보 추정이라 오탐 가능. 인물·기관명이면 누락 여부 확인"})

    # 3. 직접 인용
    qb = QUOTE_RE.findall(before)
    changed_quotes = [q for q in qb if q not in after]
    if changed_quotes:
        w.append({"type": "직접 인용 변경", "items": changed_quotes, "note": "큰따옴표 안 문장은 원문 그대로 둬야 함"})

    # 4. 부정
    neg_b, neg_a = len(NEGATION_RE.findall(before)), len(NEGATION_RE.findall(after))
    if neg_b != neg_a:
        w.append({"type": "부정 표현 수 변화", "items": [f"{neg_b} → {neg_a}"], "note": "부정이 뒤집혔거나 사라졌는지 문장별로 확인"})

    # 5. 양태
    mb, ma = modality_counts(before), modality_counts(after)
    for k in mb:
        if mb[k] != ma[k]:
            w.append({"type": "양태 표현 수 변화", "items": [f"{k}: {mb[k]} → {ma[k]}"], "note": "확신의 정도(가능·당위·추정·예측)가 바뀌었는지 확인"})

    # 6. 새 인과·평가 표지
    def new_markers(markers: list[str]) -> list[str]:
        out = []
        for m in markers:
            cb, ca = count_in(before, m), count_in(after, m)
            cs = count_in(source, m) if source else 0
            if ca > cb and cs == 0:
                out.append(f"{m} (+{ca - cb})")
        return out

    nc = new_markers(CAUSAL_MARKERS)
    if nc:
        w.append({"type": "새 인과·결과 표지", "items": nc, "note": "자료가 그 인과를 말하는지 확인. 없으면 근거 없는 추가(G3)"})
    ne = new_markers(EVAL_MARKERS)
    if ne:
        w.append({"type": "새 평가·감상 표지", "items": ne, "note": "자료에 없는 평가·감상인지 확인"})

    # 7. 줄표
    if DASH_RE.search(after) and not DASH_RE.search(before):
        w.append({"type": "줄표 추가", "items": DASH_RE.findall(after), "note": "원문에 없던 줄표"})

    # 8. 어미 체계
    eb, ea = ending_profile(before), ending_profile(after)
    dom_b = max(eb, key=eb.get) if eb else None
    dom_a = max(ea, key=ea.get) if ea else None
    if dom_b and dom_a and dom_b != dom_a and dom_b != "기타":
        w.append({"type": "어미 체계 변화", "items": [f"{dom_b} → {dom_a}"], "note": "문체가 바뀌었는지 확인"})
    styles_b = {k for k, v in eb.items() if v and k != "기타"}
    styles_a = {k for k, v in ea.items() if v and k != "기타"}
    if len(styles_b) <= 1 and len(styles_a) > 1:
        w.append({"type": "어미 혼용 발생", "items": [str(ea)], "note": "원문은 한 체계였는데 수정본에서 섞임"})

    kept, total = untouched_sentences(before, after)
    report["info"] = {
        "어절_변경률(%)": change_rate(before, after),
        "그대로_남은_문장": f"{kept}/{total}",
        "어미_원문": eb,
        "어미_수정본": ea,
        "양태_원문": mb,
        "양태_수정본": ma,
        "원문_길이(공백포함)": len(before),
        "수정본_길이(공백포함)": len(after),
    }
    report["note"] = "이 보고는 신호일 뿐 판정이 아니다. 변경률이 높아도 원인 있는 구조 수정이면 정상이고, 낮아도 사실 하나가 바뀌면 실패다."
    return report


def render(report: dict) -> str:
    lines = ["# 보존 점검 보고 (신호, 판정 아님)", ""]
    if not report["warnings"]:
        lines.append("- 기계적으로 찾을 수 있는 보존 신호 변화 없음. 의미 대조는 따로 해야 한다.")
    for item in report["warnings"]:
        lines.append(f"- [{item['type']}] {', '.join(map(str, item['items']))}")
        lines.append(f"    → {item['note']}")
    lines.append("")
    lines.append("## 참고 수치")
    for k, v in report["info"].items():
        lines.append(f"- {k}: {v}")
    lines.append("")
    lines.append(report["note"])
    return "\n".join(lines)


def read(path: str | None, text: str | None) -> str | None:
    if text is not None:
        return text
    if path is None:
        return None
    with open(path, encoding="utf-8") as f:
        return f.read()


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--before")
    ap.add_argument("--after")
    ap.add_argument("--source", help="자료 파일 (있으면 수치·표지 추가 판단에 사용)")
    ap.add_argument("--before-text")
    ap.add_argument("--after-text")
    ap.add_argument("--source-text")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    try:
        before = read(args.before, args.before_text)
        after = read(args.after, args.after_text)
        source = read(args.source, args.source_text)
    except OSError as e:
        print(f"입력 오류: {e}", file=sys.stderr)
        return 2
    if before is None or after is None:
        print("--before/--after (또는 --before-text/--after-text)가 필요합니다.", file=sys.stderr)
        return 2
    rep = analyze(before, after, source)
    if args.json:
        print(json.dumps(rep, ensure_ascii=False, indent=2))
    else:
        print(render(rep))
    return 0


if __name__ == "__main__":
    sys.exit(main())
