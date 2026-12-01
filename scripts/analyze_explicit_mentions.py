"""
Merged Comment-Level Explicit-Mention & Head-to-Head Discourse Analyzer.
Eliminates mukbang/creator-commentary noise by analyzing ONLY deduplicated comments
that explicitly name a target ramen product (or explicitly compare Jin Mild vs. Jin Spicy).
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

from scipy.stats import chi2_contingency, fisher_exact

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
RESULTS_DIR = BASE_DIR / "results"
FIGURES_DIR = BASE_DIR / "figures"

# Strict product mention regexes
PRODUCT_RE = {
    "진라면 순한맛": re.compile(r"진순|진라면\s*순한|순한\s*맛"),
    "진라면 매운맛": re.compile(r"진매|진라면\s*매운|매운\s*맛"),
    "안성탕면": re.compile(r"안성탕면|안성탕"),
    "사리곰탕면": re.compile(r"사리곰탕"),
    "신라면": re.compile(r"신라면"),
}

# Strict food-taste-only regexes (zero creator-compliment false positives like "깔끔하게 드시네요", "시원하게 드시네요")
CREATOR_NOISE_RE = re.compile(r"(?:깔끔|시원|화끈|부드럽|매콤)\S*\s*(?:드시|드셔|먹방|하셔|하시|보이|사신다|말씀|영상)")

TASTE_PATTERNS = {
    "oiliness_greasy": [
        re.compile(r"느끼\s*[하해했함한할히]|느글|기름[지기맛]|기름\s*둥둥|물리[는고면다]|물림|물려|텁텁"),
    ],
    "bland_understimulated": [
        re.compile(r"밍밍|싱겁|싱거|심심[하해했함한]|맹맹|밋밋|애매[하해했함한]|타격감"),
    ],
    "sweetness_heavy": [
        re.compile(r"단맛|달달|달큰|너무\s*달|좀\s*달|달아[서요]"),
    ],
    "savory_mild_positive": [
        re.compile(r"담백|구수|고소|감칠맛|순해[서요]|순하[고니면다]|부드러|부드럽|안\s*매워\S*\s*좋|안\s*맵\S*\s*좋"),
    ],
    "spicy_pungent_cue": [
        re.compile(r"얼큰|칼칼|매콤|맵[고다서어워]|매워|매운맛|화끈|알싸|개운"),
    ],
    "overall_like_fandom": [
        re.compile(r"최애|원탑|인생\s*라면|진순파|진매파|최고|존맛|개맛|너무\s*맛있|제일\s*맛있|젤\s*맛있|맛있[어다음네]"),
    ],
    "overall_dislike": [
        re.compile(r"맛없|극불호|불호|별로|못\s*먹겠|안\s*먹|최악|버렸|버려|실망"),
    ],
    "topping_kimchi": [re.compile(r"신김치|묵은지|파김치|깍두기|김치")],
    "topping_pepper": [re.compile(r"통후추|후춧가루|후추")],
    "topping_chili_boost": [re.compile(r"청양고추|고춧가루|고추가루|페페론치노|다대기|고추\s*[썰넣송]")],
    "topping_egg_dairy": [re.compile(r"계란|달걀|치즈")],
    "topping_allium": [re.compile(r"대파|쪽파|파\s*송송|파\s*넣|다진\s*마늘|마늘")],
    "portion_cumulative": [re.compile(r"두\s*개|2\s*개|두\s*봉|2\s*봉|먹다\s*보면|질리[는고면다]|질려")],
}

NEG_PRE = re.compile(r"(?:덜|안|않|전혀|별로|하나도|못)\s*$")
NEG_POST = re.compile(r"^\S{0,4}\s*(?:않|없|못)")


def detect(text: str, cat: str) -> bool:
    if CREATOR_NOISE_RE.search(text) and cat in ("savory_mild_positive", "spicy_pungent_cue"):
        cleaned = CREATOR_NOISE_RE.sub(" ", text)
    else:
        cleaned = text
    guard = cat not in ("overall_dislike", "spicy_pungent_cue", "savory_mild_positive")
    for pat in TASTE_PATTERNS[cat]:
        for m in pat.finditer(cleaned):
            if guard:
                pre = cleaned[max(0, m.start() - 7):m.start()]
                post = cleaned[m.end():min(len(cleaned), m.end() + 9)]
                if NEG_PRE.search(pre) or NEG_POST.search(post):
                    continue
            return True
    return False


def wilson_ci(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    denom = 1.0 + z * z / n
    center = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt((p * (1 - p) + z * z / (4 * n)) / n) / denom
    return (round(max(0.0, (center - half) * 100), 2), round(min(100.0, (center + half) * 100), 2))


def compare_two(k1: int, n1: int, k2: int, n2: int) -> dict:
    tab = [[k1, n1 - k1], [k2, n2 - k2]]
    mc = min(k1, n1 - k1, k2, n2 - k2)
    or_val = ((k1 + 0.5) * (n2 - k2 + 0.5)) / ((n1 - k1 + 0.5) * (k2 + 0.5)) if mc == 0 else (k1 * (n2 - k2)) / ((n1 - k1) * k2)
    if mc < 5 or (n1 + n2) < 40:
        _, p = fisher_exact(tab)
        method = "fisher_exact"
        stat = None
    else:
        stat, p, _, _ = chi2_contingency(tab, correction=True)
        method = "chi2_yates"
        stat = round(float(stat), 4)
    return {
        "method": method, "stat": stat, "p_value": round(float(p), 6),
        "odds_ratio": round(float(or_val), 3),
        "r1_pct": round(k1 / n1 * 100, 2) if n1 else 0.0,
        "r2_pct": round(k2 / n2 * 100, 2) if n2 else 0.0,
        "k1": k1, "n1": n1, "k2": k2, "n2": n2,
    }


def main() -> None:
    # Merge & deduplicate across both collected YouTube CSVs
    unique: dict[str, dict] = {}
    for fname in ["youtube_ramen_comments.csv", "youtube_ramen_reviews_clean.csv"]:
        p = DATA_DIR / fname
        if not p.exists():
            continue
        with p.open("r", encoding="utf-8-sig", newline="") as f:
            for row in csv.DictReader(f):
                h = hashlib.sha256(row["text"].encode("utf-8")).hexdigest()[:16]
                if h not in unique:
                    unique[h] = row

    all_docs = list(unique.values())
    print(f"Merged unique anonymized comments across all videos: {len(all_docs)}")

    # Partition into unambiguous single-product explicit mentions + Jin Mild vs Jin Spicy head-to-head
    single_target: dict[str, list[dict]] = defaultdict(list)
    h2h_jin: list[dict] = []
    for doc in all_docs:
        t = doc["text"]
        hits = [prod for prod, pat in PRODUCT_RE.items() if pat.search(t)]
        if "진라면 순한맛" in hits and "진라면 매운맛" in hits:
            h2h_jin.append(doc)
        if len(hits) == 1:
            single_target[hits[0]].append(doc)

    print("\n=== UNAMBIGUOUS SINGLE-PRODUCT EXPLICIT MENTIONS ===")
    summary: dict = {"total_merged_unique": len(all_docs), "single_product_explicit": {}, "head_to_head_jin": {}}
    raw_counts: dict[str, dict[str, int]] = {}

    for prod in ["진라면 순한맛", "진라면 매운맛", "안성탕면", "사리곰탕면", "신라면"]:
        docs = single_target[prod]
        n = len(docs)
        counts = Counter()
        neg_sensory = 0
        comp_top = 0
        samples: dict[str, list[str]] = defaultdict(list)
        for d in docs:
            t = d["text"]
            found = {cat for cat in TASTE_PATTERNS if detect(t, cat)}
            for cat in found:
                counts[cat] += 1
                if len(samples[cat]) < 3:
                    samples[cat].append(t[:115])
            if found & {"oiliness_greasy", "bland_understimulated", "sweetness_heavy"}:
                neg_sensory += 1
            if found & {"topping_kimchi", "topping_pepper", "topping_chili_boost"}:
                comp_top += 1

        raw_counts[prod] = {"n": n, "neg_sensory_all": neg_sensory, "comp_top": comp_top, **counts}
        summary["single_product_explicit"][prod] = {
            "n": n,
            "counts": dict(counts),
            "rates_pct": {k: round(counts[k] / n * 100, 2) if n else 0.0 for k in TASTE_PATTERNS},
            "wilson_95ci": {k: list(wilson_ci(counts[k], n)) for k in TASTE_PATTERNS},
            "neg_sensory_all_count": neg_sensory,
            "neg_sensory_all_pct": round(neg_sensory / n * 100, 2) if n else 0.0,
            "comp_topping_count": comp_top,
            "comp_topping_pct": round(comp_top / n * 100, 2) if n else 0.0,
            "comp_topping_95ci": list(wilson_ci(comp_top, n)),
            "samples": dict(samples),
        }
        print(
            f"{prod:10s} (n={n:3d}) | oil={counts['oiliness_greasy']:2d}({counts['oiliness_greasy']/n*100:4.1f}%) "
            f"bland={counts['bland_understimulated']:2d}({counts['bland_understimulated']/n*100:4.1f}%) "
            f"sweet={counts['sweetness_heavy']:2d}({counts['sweetness_heavy']/n*100:4.1f}%) "
            f"savory+={counts['savory_mild_positive']:2d}({counts['savory_mild_positive']/n*100:4.1f}%) "
            f"like={counts['overall_like_fandom']:3d}({counts['overall_like_fandom']/n*100:4.1f}%) "
            f"dislike={counts['overall_dislike']:2d}({counts['overall_dislike']/n*100:4.1f}%) "
            f"compTop={comp_top:2d}({comp_top/n*100:4.1f}%)"
        )

    # Head-to-head Jin Mild vs Jin Spicy comments
    print(f"\n=== HEAD-TO-HEAD JIN MILD vs JIN SPICY COMMENTS (n={len(h2h_jin)}) ===")
    h2h_counts = Counter()
    h2h_samples = defaultdict(list)
    for d in h2h_jin:
        t = d["text"]
        # Classify preference / characterization in head-to-head comments
        if re.search(r"약간\s*매운|중간\s*맛|절충|섞어|반반", t):
            h2h_counts["wants_middle_or_mix"] += 1
            if len(h2h_samples["wants_middle_or_mix"]) < 5:
                h2h_samples["wants_middle_or_mix"].append(t[:130])
        if re.search(r"(?:진순|순한\s*맛)\S*\s*(?:밍밍|싱겁|싱거|심심|애매|밋밋|느끼|별로|맛없)", t):
            h2h_counts["mild_criticized_bland_or_greasy"] += 1
            if len(h2h_samples["mild_criticized_bland_or_greasy"]) < 5:
                h2h_samples["mild_criticized_bland_or_greasy"].append(t[:130])
        if re.search(r"(?:진매|매운\s*맛)\S*\s*(?:너무\s*맵|디지게\s*맵|맵고|매워|자극|단맛|물리|별로)", t):
            h2h_counts["spicy_criticized_too_hot_or_sweet"] += 1
            if len(h2h_samples["spicy_criticized_too_hot_or_sweet"]) < 5:
                h2h_samples["spicy_criticized_too_hot_or_sweet"].append(t[:130])
        if re.search(r"(?:진순|순한\s*맛)\S*\s*(?:최고|좋아|맛있|승|원탑|담백|고소|더\s*맛)", t):
            h2h_counts["prefers_mild"] += 1
        if re.search(r"(?:진매|매운\s*맛)\S*\s*(?:최고|좋아|맛있|승|원탑|칼칼|얼큰|더\s*맛)", t):
            h2h_counts["prefers_spicy"] += 1

    summary["head_to_head_jin"] = {
        "n": len(h2h_jin),
        "counts": dict(h2h_counts),
        "rates_pct": {k: round(v / len(h2h_jin) * 100, 2) for k, v in h2h_counts.items()},
        "samples": dict(h2h_samples),
    }
    for k, v in h2h_counts.most_common():
        print(f"  {k}: {v}/{len(h2h_jin)} ({v/len(h2h_jin)*100:.1f}%)")
    for k, exs in h2h_samples.items():
        print(f"  [Samples: {k}]")
        for e in exs:
            print(f"    - {e}")

    # Pairwise statistical tests on explicit single-product mentions
    tests = {}
    jm = raw_counts["진라면 순한맛"]
    for ctrl in ["진라면 매운맛", "안성탕면", "사리곰탕면", "신라면"]:
        c = raw_counts[ctrl]
        for m in ["oiliness_greasy", "bland_understimulated", "sweetness_heavy", "savory_mild_positive", "overall_like_fandom", "overall_dislike", "comp_top"]:
            tests[f"{m}__jin_mild_vs_{ctrl}"] = compare_two(jm.get(m, 0), jm["n"], c.get(m, 0), c["n"])
    summary["explicit_pairwise_tests"] = tests

    print("\n=== SIGNIFICANT PAIRWISE DIFFERENCES (p < 0.05) ON EXPLICIT MENTIONS ===")
    for k, res in tests.items():
        if res["p_value"] < 0.05:
            print(f"  {k}: {res['r1_pct']}% vs {res['r2_pct']}% (OR={res['odds_ratio']}, p={res['p_value']}, {res['method']})")

    out_path = RESULTS_DIR / "discourse_explicit_merged.json"
    out_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nSaved merged explicit-mention analysis to {out_path}")


if __name__ == "__main__":
    main()
