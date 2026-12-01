"""
Reproducible Consumer-Discourse Text-Mining & Statistical Analysis Pipeline (v2 — Precision Regex + Audit):
- Fixes Korean false-positive traps discovered in Pass 1 audit:
  * Excludes verb '느끼다/느끼는/느끼고' from oiliness ('느끼하/느끼해/느끼함/느글/기름지/물리[고면다]/텁텁')
  * Excludes faction suffix '진순파/진매파' from scallion ('대파', '파 넣', '파 송송', '쪽파', '파기름')
  * Adds 'sweetness_heavy' ('단맛', '달달', '달아', '달큰') discovered from empirical comments
- Runs BOTH product-bucket analysis AND comment-level explicit-mention analysis across merged corpora.
- Computes Wilson 95% CIs, Yates chi-square / Fisher's exact p-values, odds ratios, and PMI.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import re
from collections import Counter, defaultdict
from pathlib import Path

from scipy.stats import chi2_contingency, fisher_exact

# Precision regex patterns (no naive substring traps!)
SENSORY_PATTERNS: dict[str, list[re.Pattern]] = {
    "oiliness_greasy": [
        re.compile(r"느끼\s*[하해했함한할히]"),
        re.compile(r"느글"),
        re.compile(r"기름[지기맛]"),
        re.compile(r"기름\s*둥둥"),
        re.compile(r"물리[는고면다]|물림|물려"),
        re.compile(r"텁텁"),
    ],
    "bland_understimulated": [
        re.compile(r"밍밍"),
        re.compile(r"싱겁|싱거"),
        re.compile(r"심심[하해했함한]"),
        re.compile(r"맹맹|밋밋"),
        re.compile(r"애매[하해했함한]"),
        re.compile(r"타격감"),
    ],
    "sweetness_heavy": [
        re.compile(r"단맛|달달|달큰|너무\s*달|좀\s*달|달아[서요]"),
    ],
    "savory_positive": [
        re.compile(r"담백|구수|고소|깔끔|부드럽|부드러|감칠맛|순해[서요]|순하[고니면다]"),
    ],
    "spicy_refreshing": [
        re.compile(r"얼큰|칼칼|시원[하해했함한]|매콤|화끈|알싸|개운"),
    ],
    "expectancy_mismatch": [
        re.compile(r"덜\s*맵|안\s*맵|맵지\s*않|라면\s*같지|빠진\s*느낌|허전"),
    ],
    "cumulative_portion_satiety": [
        re.compile(r"두\s*개|2\s*개|두\s*봉|2\s*봉|먹다\s*보면|끝으로\s*갈수록|반쯤|국물\s*남|질리[는고면다]|질려"),
    ],
}

TOPPING_PATTERNS: dict[str, list[re.Pattern]] = {
    "aged_kimchi_acid": [re.compile(r"신김치|묵은지|파김치|깍두기|김치")],
    "pepper_trigeminal": [re.compile(r"통후추|후춧가루|후추")],
    "capsaicin_boost": [re.compile(r"청양고추|고춧가루|고추가루|페페론치노|캡사이신|다대기|고추\s*[썰넣송]")],
    "allium_aroma": [re.compile(r"대파|쪽파|파\s*송송|파\s*넣|파기름|다진\s*마늘|마늘")],
    "protein_richness": [re.compile(r"계란|달걀|치즈|만두|떡국|떡\s*넣")],
}

NEGATION_PREFIX_RE = re.compile(r"(?:덜|안|않|전혀|별로|하나도|못)\s*$")
NEGATION_SUFFIX_RE = re.compile(r"^\S{0,4}\s*(?:않|없|못)")

# Comment-level explicit product mention regexes (for head-to-head comparison threads)
EXPLICIT_MENTION_RE = {
    "진라면 순한맛": re.compile(r"진순|진라면\s*순한|순한\s*맛"),
    "진라면 매운맛": re.compile(r"진매|진라면\s*매운|매운\s*맛"),
    "안성탕면": re.compile(r"안성탕면|안성탕"),
    "사리곰탕면": re.compile(r"사리곰탕"),
}


def detect_categories(text: str, patterns: dict[str, list[re.Pattern]], apply_negation_guard: bool = True) -> set[str]:
    found = set()
    for cat, pats in patterns.items():
        guard = apply_negation_guard and cat != "expectancy_mismatch"
        for pat in pats:
            for m in pat.finditer(text):
                if guard:
                    pre = text[max(0, m.start() - 7):m.start()]
                    post = text[m.end():min(len(text), m.end() + 9)]
                    if NEGATION_PREFIX_RE.search(pre) or NEGATION_SUFFIX_RE.search(post):
                        continue
                found.add(cat)
                break
            if cat in found:
                break
    return found


def wilson_ci(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    denom = 1.0 + (z * z) / n
    center = (p + (z * z) / (2.0 * n)) / denom
    half = (z * math.sqrt((p * (1.0 - p) + (z * z) / (4.0 * n)) / n)) / denom
    return (round(max(0.0, (center - half) * 100.0), 2), round(min(100.0, (center + half) * 100.0), 2))


def compute_pmi(co_count: int, count_a: int, count_b: int, total_docs: int) -> float | None:
    if co_count == 0 or count_a == 0 or count_b == 0 or total_docs == 0:
        return None
    p_ab = co_count / total_docs
    p_a = count_a / total_docs
    p_b = count_b / total_docs
    return round(math.log2(p_ab / (p_a * p_b)), 4)


def two_by_two_test(k1: int, n1: int, k2: int, n2: int) -> dict:
    table = [[k1, n1 - k1], [k2, n2 - k2]]
    min_cell = min(k1, n1 - k1, k2, n2 - k2)
    if min_cell == 0:
        or_val = ((k1 + 0.5) * (n2 - k2 + 0.5)) / ((n1 - k1 + 0.5) * (k2 + 0.5))
    else:
        or_val = (k1 * (n2 - k2)) / ((n1 - k1) * k2)

    if min_cell < 5 or (n1 + n2) < 40:
        _, p_val = fisher_exact(table)
        method = "fisher_exact"
        stat = None
    else:
        chi2, p_val, _, _ = chi2_contingency(table, correction=True)
        method = "chi2_yates"
        stat = round(float(chi2), 4)

    return {
        "method": method,
        "statistic": stat,
        "p_value": round(float(p_val), 6),
        "odds_ratio": round(float(or_val), 3),
        "rate_a_pct": round(k1 / n1 * 100.0, 2) if n1 else 0.0,
        "rate_b_pct": round(k2 / n2 * 100.0, 2) if n2 else 0.0,
        "counts": {"k1": k1, "n1": n1, "k2": k2, "n2": n2},
    }


def summarize_grouped(by_group: dict[str, list[dict[str, str]]]) -> dict:
    raw_counts: dict[str, dict[str, int]] = {}
    out: dict = {"total_reviews": sum(len(v) for v in by_group.values()), "groups": {}, "hypothesis_tests": {}}

    for grp, docs in sorted(by_group.items()):
        n = len(docs)
        sens_counts = Counter()
        top_counts = Counter()
        co_counts = Counter()
        neg_sensory = 0  # oiliness OR bland OR sweetness_heavy
        comp_acid_trig = 0
        examples: dict[str, list[str]] = defaultdict(list)

        for doc in docs:
            text = doc["text"]
            s_cats = detect_categories(text, SENSORY_PATTERNS)
            t_cats = detect_categories(text, TOPPING_PATTERNS)
            for s in s_cats:
                sens_counts[s] += 1
                if len(examples[s]) < 4:
                    examples[s].append(text[:120])
            for t in t_cats:
                top_counts[t] += 1
            for s in s_cats:
                for t in t_cats:
                    co_counts[(s, t)] += 1
            if s_cats & {"oiliness_greasy", "bland_understimulated"}:
                neg_sensory += 1
            if t_cats & {"aged_kimchi_acid", "pepper_trigeminal", "capsaicin_boost"}:
                comp_acid_trig += 1

        raw_counts[grp] = {
            "n": n,
            "oiliness_greasy": sens_counts["oiliness_greasy"],
            "bland_understimulated": sens_counts["bland_understimulated"],
            "sweetness_heavy": sens_counts["sweetness_heavy"],
            "oil_or_bland": neg_sensory,
            "savory_positive": sens_counts["savory_positive"],
            "spicy_refreshing": sens_counts["spicy_refreshing"],
            "expectancy_mismatch": sens_counts["expectancy_mismatch"],
            "cumulative_portion_satiety": sens_counts["cumulative_portion_satiety"],
            "comp_acid_trig": comp_acid_trig,
            "aged_kimchi_acid": top_counts["aged_kimchi_acid"],
            "pepper_trigeminal": top_counts["pepper_trigeminal"],
            "capsaicin_boost": top_counts["capsaicin_boost"],
        }

        pmi_pairs = {}
        for (s, t), cnt in co_counts.items():
            pmi_val = compute_pmi(cnt, sens_counts[s], top_counts[t], n)
            if pmi_val is not None:
                pmi_pairs[f"{s}__x__{t}"] = {"count": cnt, "pmi": pmi_val}

        out["groups"][grp] = {
            "n_reviews": n,
            "sensory_counts": {k: sens_counts[k] for k in SENSORY_PATTERNS},
            "sensory_rates_pct": {k: round(sens_counts[k] / n * 100.0, 2) if n else 0.0 for k in SENSORY_PATTERNS},
            "sensory_wilson_95ci": {k: list(wilson_ci(sens_counts[k], n)) for k in SENSORY_PATTERNS},
            "oil_or_bland_count": neg_sensory,
            "oil_or_bland_rate_pct": round(neg_sensory / n * 100.0, 2) if n else 0.0,
            "oil_or_bland_95ci": list(wilson_ci(neg_sensory, n)),
            "topping_counts": {k: top_counts[k] for k in TOPPING_PATTERNS},
            "topping_rates_pct": {k: round(top_counts[k] / n * 100.0, 2) if n else 0.0 for k in TOPPING_PATTERNS},
            "compensatory_acid_trigeminal_count": comp_acid_trig,
            "compensatory_acid_trigeminal_rate_pct": round(comp_acid_trig / n * 100.0, 2) if n else 0.0,
            "compensatory_acid_trigeminal_95ci": list(wilson_ci(comp_acid_trig, n)),
            "sensory_topping_pmi": pmi_pairs,
            "audit_examples": dict(examples),
        }

    target = "진라면 순한맛"
    if target in raw_counts:
        jm = raw_counts[target]
        tests = {}
        for ctrl in ["진라면 매운맛", "안성탕면", "사리곰탕면"]:
            if ctrl not in raw_counts:
                continue
            c = raw_counts[ctrl]
            for metric, label in [
                ("oil_or_bland", "H1_oil_or_bland"),
                ("oiliness_greasy", "H1_oiliness"),
                ("bland_understimulated", "H1_bland"),
                ("savory_positive", "H3_savory_positive"),
                ("spicy_refreshing", "H_spicy_refreshing"),
                ("expectancy_mismatch", "H1_expectancy_mismatch"),
                ("comp_acid_trig", "H2_comp_topping"),
                ("aged_kimchi_acid", "H2_kimchi"),
                ("pepper_trigeminal", "H2_pepper"),
                ("capsaicin_boost", "H2_chili_boost"),
            ]:
                tests[f"{label}__jin_mild_vs_{ctrl}"] = two_by_two_test(jm[metric], jm["n"], c[metric], c["n"])
        out["hypothesis_tests"] = tests

    return out


def analyze_corpus(records: list[dict[str, str]]) -> dict:
    by_video_bucket: dict[str, list[dict[str, str]]] = defaultdict(list)
    by_explicit_only: dict[str, list[dict[str, str]]] = defaultdict(list)

    for rec in records:
        by_video_bucket[rec["product"]].append(rec)
        # Comment-level unambiguous single-product mention
        matched_prods = [p for p, pat in EXPLICIT_MENTION_RE.items() if pat.search(rec["text"])]
        if len(matched_prods) == 1:
            by_explicit_only[matched_prods[0]].append(rec)

    return {
        "video_bucket_analysis": summarize_grouped(by_video_bucket),
        "explicit_mention_analysis": summarize_grouped(by_explicit_only),
    }


def plot_discourse_figure(report: dict, out_png: Path) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import matplotlib.font_manager as fm

    available = {f.name for f in fm.fontManager.ttflist}
    for name in ["Malgun Gothic", "NanumGothic", "AppleGothic", "DejaVu Sans"]:
        if name in available:
            plt.rcParams["font.family"] = name
            break
    plt.rcParams["axes.unicode_minus"] = False

    vb = report["video_bucket_analysis"]
    groups = vb["groups"]
    order = [p for p in ["진라면 순한맛", "진라면 매운맛", "안성탕면", "사리곰탕면"] if p in groups]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 5.4), dpi=200)
    x = list(range(len(order)))
    w = 0.20

    oil_r = [groups[p]["sensory_rates_pct"]["oiliness_greasy"] for p in order]
    bland_r = [groups[p]["sensory_rates_pct"]["bland_understimulated"] for p in order]
    savory_r = [groups[p]["sensory_rates_pct"]["savory_positive"] for p in order]
    spicy_r = [groups[p]["sensory_rates_pct"]["spicy_refreshing"] for p in order]

    ax1.bar([i - 1.5 * w for i in x], oil_r, width=w, color="#C0392B", label="느끼함·물림")
    ax1.bar([i - 0.5 * w for i in x], bland_r, width=w, color="#E67E22", label="밍밍·싱거움·애매함")
    ax1.bar([i + 0.5 * w for i in x], savory_r, width=w, color="#2E86C1", label="담백·구수·순함(긍정)")
    ax1.bar([i + 1.5 * w for i in x], spicy_r, width=w, color="#8E44AD", label="얼큰·칼칼·개운")

    max_y1 = max(oil_r + bland_r + savory_r + spicy_r + [5.0])
    for i, (o, b, s, sp) in enumerate(zip(oil_r, bland_r, savory_r, spicy_r)):
        for dx, val in [(-1.5 * w, o), (-0.5 * w, b), (0.5 * w, s), (1.5 * w, sp)]:
            ax1.text(i + dx, val + max_y1 * 0.02, f"{val:.1f}%", ha="center", va="bottom", fontsize=7.3)

    ax1.set_ylim(0, max_y1 * 1.28)
    ax1.set_xticks(x)
    ax1.set_xticklabels([f"{p}\n(n={groups[p]['n_reviews']})" for p in order], fontsize=8.5)
    ax1.set_ylabel("댓글 출현 비율 (%)", fontsize=9.5)
    ax1.set_title("(A) 순수 리뷰 영상 댓글의 감각 어휘 분포", fontsize=10.5, fontweight="bold")
    ax1.legend(fontsize=7.8, loc="upper right", ncol=2)
    ax1.grid(axis="y", alpha=0.25)

    # Panel B: Compensatory Acid / Trigeminal Toppings with 95% Wilson CI
    kimchi_r = [groups[p]["topping_rates_pct"]["aged_kimchi_acid"] for p in order]
    pepper_r = [groups[p]["topping_rates_pct"]["pepper_trigeminal"] for p in order]
    chili_r = [groups[p]["topping_rates_pct"]["capsaicin_boost"] for p in order]
    comp_r = [groups[p]["compensatory_acid_trigeminal_rate_pct"] for p in order]
    comp_ci = [groups[p]["compensatory_acid_trigeminal_95ci"] for p in order]
    yerr_low = [max(0.0, r - ci[0]) for r, ci in zip(comp_r, comp_ci)]
    yerr_hi = [max(0.0, ci[1] - r) for r, ci in zip(comp_r, comp_ci)]

    ax2.bar([i - 1.5 * w for i in x], kimchi_r, width=w, color="#D35400", label="김치·신김치(산미)")
    ax2.bar([i - 0.5 * w for i in x], pepper_r, width=w, color="#34495E", label="후추(피페린)")
    ax2.bar([i + 0.5 * w for i in x], chili_r, width=w, color="#922B21", label="청양고추·고춧가루")
    ax2.bar(
        [i + 1.5 * w for i in x], comp_r, width=w, color="#1E8449",
        yerr=[yerr_low, yerr_hi], capsize=3, label="보완 토핑 합계(95% CI)"
    )
    max_y2 = max([r + h for r, h in zip(comp_r, yerr_hi)] + [4.0])
    for i, r in enumerate(comp_r):
        ax2.text(i + 1.5 * w, r + yerr_hi[i] + max_y2 * 0.025, f"{r:.1f}%", ha="center", va="bottom", fontsize=7.8, fontweight="bold")

    ax2.set_ylim(0, max_y2 * 1.25)
    ax2.set_xticks(x)
    ax2.set_xticklabels([f"{p}\n(n={groups[p]['n_reviews']})" for p in order], fontsize=8.5)
    ax2.set_ylabel("댓글 출현 비율 (%)", fontsize=9.5)
    ax2.set_title("(B) 보완 토핑(산미·삼차신경 자극) 언급 비율", fontsize=10.5, fontweight="bold")
    ax2.legend(fontsize=7.8, loc="upper right")
    ax2.grid(axis="y", alpha=0.25)

    plt.suptitle(f"레시피 교란 제거 한국 라면 4종 유튜브 리뷰 댓글 분석 (총 N = {vb['total_reviews']:,}건)", fontsize=11.5, fontweight="bold")
    plt.tight_layout()
    out_png.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(out_png, dpi=200)
    plt.close(fig)


def run_self_test() -> None:
    fixture = [
        {"product": "진라면 순한맛", "text": "두 봉지 먹다 보면 좀 느끼하고 밍밍해서 신김치랑 후추를 꼭 넣는다."},
        {"product": "진라면 순한맛", "text": "진순파인데 위로를 느끼고 감동받았음. 담백하고 순하다."},
        {"product": "진라면 매운맛", "text": "얼큰하고 칼칼해서 2봉 먹어도 덜 물리고 개운하다."},
        {"product": "안성탕면", "text": "된장 향이 구수하고 깔끔해서 대파만 넣어도 좋다."},
        {"product": "사리곰탕면", "text": "사골 국물이 고소하고 담백한데 후추를 넣으면 딱이다."},
    ]
    res = analyze_corpus(fixture)
    g = res["video_bucket_analysis"]["groups"]
    assert g["진라면 순한맛"]["sensory_counts"]["oiliness_greasy"] == 1, "Failed to exclude verb '느끼고'"
    assert g["진라면 순한맛"]["topping_counts"]["allium_aroma"] == 0, "Failed to exclude '진순파'"
    assert g["진라면 매운맛"]["sensory_counts"]["oiliness_greasy"] == 0, "Failed negation guard on '덜 물리고'"
    print("SELF_TEST_V2_PASS (verb '느끼다', faction '-파', and negation guards all verified)")


def main() -> None:
    parser = argparse.ArgumentParser(description="Precision Discourse Mining Pipeline v2")
    parser.add_argument("--input", type=Path)
    parser.add_argument("--out", type=Path)
    parser.add_argument("--plot", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()

    if args.self_test:
        run_self_test()
        return
    if not args.input:
        parser.error("Provide --input or --self-test")

    with args.input.open("r", encoding="utf-8-sig", newline="") as f:
        records = list(csv.DictReader(f))
    report = analyze_corpus(records)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"Saved report to {args.out}")
    if args.plot:
        plot_discourse_figure(report, args.plot)
        print(f"Saved chart to {args.plot}")


if __name__ == "__main__":
    main()
