"""Generate final Figure 3 from results/discourse_explicit_merged.json."""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm

BASE_DIR = Path(__file__).resolve().parent.parent
IN_JSON = BASE_DIR / "results" / "discourse_explicit_merged.json"
OUT_PNG = BASE_DIR / "figures" / "fig3_youtube_discourse_analysis.png"


def main() -> None:
    available = {f.name for f in fm.fontManager.ttflist}
    for name in ["Malgun Gothic", "NanumGothic", "AppleGothic", "DejaVu Sans"]:
        if name in available:
            plt.rcParams["font.family"] = name
            break
    plt.rcParams["axes.unicode_minus"] = False

    data = json.loads(IN_JSON.read_text(encoding="utf-8"))
    sp = data["single_product_explicit"]
    order = ["진라면 순한맛", "진라면 매운맛", "안성탕면", "사리곰탕면", "신라면"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 5.5), dpi=200)
    x = list(range(len(order)))

    # Panel A: Positive fandom vs Dislike vs Sweetness complaints
    w = 0.25
    like_r = [sp[p]["rates_pct"]["overall_like_fandom"] for p in order]
    dislike_r = [sp[p]["rates_pct"]["overall_dislike"] for p in order]
    sweet_r = [sp[p]["rates_pct"]["sweetness_heavy"] for p in order]

    ax1.bar([i - w for i in x], like_r, width=w, color="#2E86C1", label="긍정·팬덤 언급")
    ax1.bar(x, dislike_r, width=w, color="#C0392B", label="불호·실망 언급")
    ax1.bar([i + w for i in x], sweet_r, width=w, color="#E67E22", label="단맛·달달 불만")

    for i, (l, d, s) in enumerate(zip(like_r, dislike_r, sweet_r)):
        ax1.text(i - w, l + 0.5, f"{l:.1f}%", ha="center", va="bottom", fontsize=7.6)
        ax1.text(i, d + 0.5, f"{d:.1f}%", ha="center", va="bottom", fontsize=7.6)
        ax1.text(i + w, s + 0.5, f"{s:.1f}%", ha="center", va="bottom", fontsize=7.6)

    # Annotate key p-values (clear white space, zero bar/label overlap)
    ax1.annotate("p < 0.001***\n(진매 단맛 불만)", xy=(1 + w, sweet_r[1] + 2.0), xytext=(1.35, 21.0),
                 fontsize=7.8, color="#A04000", fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color="#A04000", lw=1.0),
                 bbox=dict(boxstyle="round,pad=0.25", fc="#FEF5E7", ec="#E67E22"))

    ax1.set_ylim(0, 29.0)
    ax1.set_xticks(x)
    ax1.set_xticklabels([f"{p.replace(' ', chr(10))}\n(n={sp[p]['n']})" for p in order], fontsize=8.3)
    ax1.set_ylabel("단독 호명 댓글 내 출현 비율 (%)", fontsize=9.5)
    ax1.set_title("(A) 제품별 팬덤(호감)·불호 및 '단맛' 불만 비율", fontsize=10.5, fontweight="bold")
    ax1.legend(fontsize=8.2, loc="upper right")
    ax1.grid(axis="y", alpha=0.25)

    # Panel B: Savory/Mild positive vs Compensatory Acid/Trigeminal Topping Rate (with 95% Wilson CI)
    w2 = 0.34
    savory_r = [sp[p]["rates_pct"]["savory_mild_positive"] for p in order]
    comp_r = [sp[p]["comp_topping_pct"] for p in order]
    comp_ci = [sp[p]["comp_topping_95ci"] for p in order]
    yerr_lo = [max(0.0, r - ci[0]) for r, ci in zip(comp_r, comp_ci)]
    yerr_hi = [max(0.0, ci[1] - r) for r, ci in zip(comp_r, comp_ci)]

    ax2.bar([i - w2 / 2 for i in x], savory_r, width=w2, color="#2980B9", label="담백·구수·순함(긍정 감각)")
    ax2.bar(
        [i + w2 / 2 for i in x], comp_r, width=w2, color="#1E8449",
        yerr=[yerr_lo, yerr_hi], capsize=3.5, label="보완 토핑(김치·후추·고추, 95% CI)"
    )

    for i, (sv, cp, hi) in enumerate(zip(savory_r, comp_r, yerr_hi)):
        ax2.text(i - w2 / 2, sv + 0.35, f"{sv:.1f}%", ha="center", va="bottom", fontsize=7.8)
        ax2.text(i + w2 / 2, cp + hi + 0.4, f"{cp:.1f}%", ha="center", va="bottom", fontsize=7.8, fontweight="bold")

    ax2.annotate("0 ppm 사리곰탕 (p=0.0016**)\n고지질 안성탕면 (p=0.0072**)", xy=(3 + w2 / 2 - 0.12, comp_r[3] + yerr_hi[3] + 0.3),
                 xytext=(0.75, 12.6), fontsize=7.8, color="#145A32", fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color="#1E8449", lw=1.0),
                 bbox=dict(boxstyle="round,pad=0.25", fc="#EAFAF1", ec="#1E8449"))

    ax2.set_ylim(0, 17.5)
    ax2.set_xticks(x)
    ax2.set_xticklabels([f"{p.replace(' ', chr(10))}\n(n={sp[p]['n']})" for p in order], fontsize=8.3)
    ax2.set_ylabel("단독 호명 댓글 내 출현 비율 (%)", fontsize=9.5)
    ax2.set_title("(B) 담백·구수 긍정 감각 vs. 산미·삼차신경 보완 토핑 비율", fontsize=10.5, fontweight="bold")
    ax2.legend(fontsize=8.0, loc="upper left")
    ax2.grid(axis="y", alpha=0.25)

    h2h = data["head_to_head_jin"]
    plt.suptitle(
        f"유튜브 공개 댓글 3,643건 중 명시적 단일 제품 호명 분석 (N = 1,018건) | 진순·진매 직접 비교(n={h2h['n']}) 중 '중간맛·반반' 수요 {h2h['rates_pct']['wants_middle_or_mix']:.1f}%",
        fontsize=10.8, fontweight="bold",
    )
    plt.tight_layout()
    plt.savefig(OUT_PNG, dpi=200)
    plt.close(fig)
    print(f"Saved final Figure 3 to {OUT_PNG}")


if __name__ == "__main__":
    main()
