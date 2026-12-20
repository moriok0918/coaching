#!/usr/bin/env python3
"""coaching skill の整合性チェック。

定理一覧・SKILL・README・skill.yaml・燃え尽き手順の間の
重複記述のドリフトを検出する。一次資料との照合は行わない。
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

EXPECTED_ENTRIES = (
    [str(n) for n in range(1, 6)] + ["6A", "6B"]
    + [str(n) for n in range(7, 39)] + ["38′", "39", "40"]
)
TIERS = {
    "一次資料確認済み": ["1", "2", "3", "4", "5", "6A", "6B", "7", "8", "9",
                          "10", "11", "12", "15", "16", "18", "19", "20",
                          "21", "22", "23", "24", "25", "26", "27", "28",
                          "29", "30", "31", "32", "38", "38′", "39", "40"],
    "部分確認": [],
    "一覧のみ": [],
    "未確認": ["14", "17", "33", "34", "35", "36", "37"],
    "欠番": ["13"],
}
CONFIRMED = TIERS["一次資料確認済み"] + TIERS["部分確認"] + TIERS["一覧のみ"]
BURNOUT_THEOREMS = "4・5・6A・6B・7・9"


def read(rel):
    p = ROOT / rel
    if not p.is_file():
        raise SystemExit(f"NG: missing file {rel}")
    return p.read_text(encoding="utf-8")


def main():
    theorems = read("references/tomabechi-theorems.md")
    skill = read("SKILL.md")
    readme = read("README.md")
    skill_yaml = read("skill.yaml")
    burnout = read("references/burnout-diagnosis.md")
    glossary = read("references/glossary.md")
    evals = read("references/eval-questions.md")
    errors = []

    # 定理項目の網羅と確認水準の分割
    entries = re.findall(r"^- \*\*定理([0-9]+[AB′]?)[：:]", theorems, re.M)
    if entries != EXPECTED_ENTRIES:
        errors.append(f"theorem entries mismatch: {entries}")
    tiered = [n for v in TIERS.values() for n in v]
    if sorted(tiered, key=lambda s: (len(s), s)) != sorted(
            EXPECTED_ENTRIES, key=lambda s: (len(s), s)):
        errors.append("tiers do not partition theorem entries")

    # 確認水準の記述が3ファイルにあること
    for name, text in [("SKILL.md", skill), ("README.md", readme),
                       ("tomabechi-theorems.md", theorems)]:
        for tier in TIERS:
            if tier not in text:
                errors.append(f"{name}: tier {tier} not mentioned")

    # SKILLが確認済み定理すべてに言及すること
    for n in CONFIRMED:
        if not re.search(r"定理" + re.escape(n) + r"(?![0-9])", skill):
            errors.append(f"SKILL.md: confirmed theorem {n} not mentioned")

    # 未確認・欠番の注意が各ファイルにあること
    for name, text in [("SKILL.md", skill), ("README.md", readme),
                       ("skill.yaml", skill_yaml)]:
        for needle in ["14", "17", "33", "37", "13"]:
            if needle not in text:
                errors.append(f"{name}: unconfirmed/gap marker {needle} missing")

    # 定理一覧の出典URLがSKILL側の出典一覧に含まれること
    url_re = r"https?://[^\s）\)]+"
    theorem_urls = set(re.findall(url_re, theorems))
    skill_urls = set(re.findall(url_re, skill))
    for u in sorted(theorem_urls - skill_urls):
        errors.append(f"SKILL.md: source URL missing {u}")

    # 燃え尽き手順が借りる定理集合の一致
    for name, text in [("SKILL.md", skill), ("README.md", readme),
                       ("burnout-diagnosis.md", burnout)]:
        if BURNOUT_THEOREMS not in text:
            errors.append(f"{name}: burnout theorem set {BURNOUT_THEOREMS} missing")

    # 早見表の既知の不一致が再発していないこと
    if "v_{n+1}\\npreceq u_n" not in skill:
        errors.append("SKILL.md: theorem 22 strictness condition missing")
    if "\\mathcal{F}_i(\\top)>\\mathcal{F}_i(0)" not in skill:
        errors.append("SKILL.md: theorem 19 denominator condition missing")
    if "\\mathcal{B}_{alive}" not in skill:
        errors.append("SKILL.md: theorem 26 B_alive scope missing")

    # 用語集と評価用質問の最低限の内容
    for needle in ["TCZ", "K_{crit}", "C_{Self}", "補題0"]:
        if needle not in glossary:
            errors.append(f"glossary.md: {needle} missing")
    n_eval = len(re.findall(r"^\d+\. ", evals, re.M))
    if n_eval < 8:
        errors.append(f"eval-questions.md: only {n_eval} questions")

    if errors:
        for e in errors:
            print("NG:", e)
        return 1
    print(f"OK: {len(entries)} theorem entries, "
          f"{len(CONFIRMED)} confirmed mentioned in SKILL, "
          f"{len(theorem_urls)} source URLs, {n_eval} eval questions")
    return 0


if __name__ == "__main__":
    sys.exit(main())
