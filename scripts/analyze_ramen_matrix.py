"""
Quantitative Analysis of Korean Instant Noodles:
1) CAPKO (Cho & Kwon, 2020) HPLC Capsaicinoid Reanalysis (16 regular bag noodles)
2) Nutritional Lipid Load vs. Broth Capsaicinoid Concentration (ppm) & Psychophysical Thresholds
3) 1-Pack vs. 2-Pack Cumulative Lipid-Trigeminal Imbalance & 2024 Water-Reduction Shift
Generates reproducible summary JSON and publication-grade figures.
"""

from __future__ import annotations

import csv
import json
import math
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from statistics import mean, median

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_CSV = BASE_DIR / "data" / "ramen_matrix.csv"
RESULTS_DIR = BASE_DIR / "results"
FIGURES_DIR = BASE_DIR / "figures"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)
FIGURES_DIR.mkdir(parents=True, exist_ok=True)

# Exact CAPKO (Cho & Kwon, 2020, Table 7) HPLC values for all 16 regular bag instant noodles
# Units: capsaicinoid_mg_per_serving (mg/packet), seasoning_g (g)
CAPKO_REGULAR_16 = [
    {"code": "NS NGR mild", "tier": "Mild", "form": "Powder", "cap_mg100": 3.80, "dhc_mg100": 1.57, "tot_mg100": 5.37, "wt_g": 10.6, "mg_serving": 0.57},
    {"code": "SY SGK", "tier": "Mild", "form": "Powder", "cap_mg100": 2.79, "dhc_mg100": 2.36, "tot_mg100": 5.15, "wt_g": 12.0, "mg_serving": 0.62},
    {"code": "OTG Jin mild", "tier": "Mild", "form": "Powder", "cap_mg100": 4.11, "dhc_mg100": 1.81, "tot_mg100": 5.92, "wt_g": 11.1, "mg_serving": 0.66},
    {"code": "OTG BBM", "tier": "Mild", "form": "Liquid", "cap_mg100": 2.04, "dhc_mg100": 0.51, "tot_mg100": 2.55, "wt_g": 28.8, "mg_serving": 0.73},
    {"code": "NS AS", "tier": "Mild", "form": "Powder", "cap_mg100": 4.27, "dhc_mg100": 2.20, "tot_mg100": 6.47, "wt_g": 12.2, "mg_serving": 0.79},
    {"code": "SY SY", "tier": "Mild", "form": "Powder", "cap_mg100": 3.32, "dhc_mg100": 3.43, "tot_mg100": 6.75, "wt_g": 12.2, "mg_serving": 0.82},
    {"code": "SY MPM", "tier": "Hot", "form": "Powder", "cap_mg100": 5.23, "dhc_mg100": 2.89, "tot_mg100": 8.12, "wt_g": 12.3, "mg_serving": 1.00},
    {"code": "SY MSN", "tier": "Hot", "form": "Powder", "cap_mg100": 5.20, "dhc_mg100": 3.63, "tot_mg100": 8.83, "wt_g": 12.8, "mg_serving": 1.13},
    {"code": "PD BBM", "tier": "Hot", "form": "Liquid", "cap_mg100": 3.26, "dhc_mg100": 0.78, "tot_mg100": 4.04, "wt_g": 28.4, "mg_serving": 1.15},
    {"code": "NS NGR hot", "tier": "Hot", "form": "Powder", "cap_mg100": 10.26, "dhc_mg100": 5.54, "tot_mg100": 15.80, "wt_g": 10.5, "mg_serving": 1.66},
    {"code": "OTG Jin hot", "tier": "Hot", "form": "Powder", "cap_mg100": 8.77, "dhc_mg100": 6.27, "tot_mg100": 15.04, "wt_g": 11.4, "mg_serving": 1.71},
    {"code": "NS OJE", "tier": "Hot", "form": "Powder", "cap_mg100": 9.25, "dhc_mg100": 5.91, "tot_mg100": 15.16, "wt_g": 11.8, "mg_serving": 1.79},
    {"code": "NS Shin", "tier": "Hot", "form": "Powder", "cap_mg100": 11.62, "dhc_mg100": 8.40, "tot_mg100": 20.02, "wt_g": 10.5, "mg_serving": 2.10},
    {"code": "OTG Yeol", "tier": "Extremely hot", "form": "Powder", "cap_mg100": 15.40, "dhc_mg100": 12.91, "tot_mg100": 28.31, "wt_g": 11.7, "mg_serving": 3.31},
    {"code": "PD TS", "tier": "Extremely hot", "form": "Powder", "cap_mg100": 26.65, "dhc_mg100": 25.95, "tot_mg100": 52.60, "wt_g": 12.0, "mg_serving": 6.31},
    {"code": "SY BD", "tier": "Extremely hot", "form": "Liquid", "cap_mg100": 17.23, "dhc_mg100": 8.31, "tot_mg100": 25.54, "wt_g": 28.1, "mg_serving": 7.18},
]

# Daily reference values (Korea MFDS: Fat 54 g, Saturated Fat 15 g, Sodium 2000 mg)
KOREA_DV_FAT_G = Decimal("54")
KOREA_DV_SAT_FAT_G = Decimal("15")
KOREA_DV_SODIUM_MG = Decimal("2000")


def r2(val: float | Decimal, places: str = "0.01") -> float:
    return float(Decimal(str(val)).quantize(Decimal(places), rounding=ROUND_HALF_UP))


def setup_korean_font() -> None:
    preferred = ["Malgun Gothic", "NanumGothic", "AppleGothic", "DejaVu Sans"]
    available = {f.name for f in fm.fontManager.ttflist}
    for name in preferred:
        if name in available:
            plt.rcParams["font.family"] = name
            break
    plt.rcParams["axes.unicode_minus"] = False


def load_ramen_matrix() -> list[dict]:
    rows = []
    with DATA_CSV.open("r", encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            row["serving_g"] = int(row["serving_g"])
            row["water_ml"] = int(row["water_ml"])
            row["kcal"] = int(row["kcal"])
            row["fat_g"] = float(row["fat_g"])
            row["sat_fat_g"] = float(row["sat_fat_g"])
            row["sugar_g"] = float(row["sugar_g"])
            row["sodium_mg"] = int(row["sodium_mg"])
            row["capko_capsaicinoid_mg"] = float(row["capko_capsaicinoid_mg"]) if row["capko_capsaicinoid_mg"] else None
            row["published_shu"] = int(row["published_shu"]) if row["published_shu"] else None
            rows.append(row)
    return rows


def compute_metrics(rows: list[dict]) -> dict:
    enriched = []
    for r in rows:
        water_l = Decimal(str(r["water_ml"])) / Decimal("1000")
        fat_d = Decimal(str(r["fat_g"]))
        sat_d = Decimal(str(r["sat_fat_g"]))
        sugar_d = Decimal(str(r["sugar_g"]))
        sod_d = Decimal(str(r["sodium_mg"]))

        # Broth-normalized lipid density (g fat per 100 mL cooking water)
        lipid_g_per_100ml = r2(fat_d / (Decimal(str(r["water_ml"])) / Decimal("100")))

        # Estimated aqueous capsaicinoid concentration (ppm = mg/L) assuming full dissolution in cooking water
        broth_cap_ppm = None
        lipid_per_mg_cap = None
        sat_fat_per_mg_cap = None
        if r["capko_capsaicinoid_mg"] is not None:
            cap_d = Decimal(str(r["capko_capsaicinoid_mg"]))
            broth_cap_ppm = r2(cap_d / water_l)
            if cap_d > 0:
                lipid_per_mg_cap = r2(fat_d / cap_d)
                sat_fat_per_mg_cap = r2(sat_d / cap_d)

        # SHU-based Lipid-to-Pungency Ratio: g fat per 1,000 SHU
        lpr_shu = None
        if r["published_shu"] and r["published_shu"] > 0:
            lpr_shu = r2(fat_d / (Decimal(str(r["published_shu"])) / Decimal("1000")))

        # 1-pack vs 2-pack cumulative burden
        dv_sat_1 = r2((sat_d / KOREA_DV_SAT_FAT_G) * Decimal("100"), "0.1")
        dv_sat_2 = r2(((sat_d * 2) / KOREA_DV_SAT_FAT_G) * Decimal("100"), "0.1")
        dv_fat_2 = r2(((fat_d * 2) / KOREA_DV_FAT_G) * Decimal("100"), "0.1")
        dv_sod_2 = r2(((sod_d * 2) / KOREA_DV_SODIUM_MG) * Decimal("100"), "0.1")

        # Theoretical aqueous ppm in 2 packs cooked in 2x water is IDENTICAL to 1 pack
        enriched.append({
            **r,
            "lipid_g_per_100ml": lipid_g_per_100ml,
            "broth_cap_ppm_1pack": broth_cap_ppm,
            "broth_cap_ppm_2pack": broth_cap_ppm,
            "lipid_per_mg_cap_g_mg": lipid_per_mg_cap,
            "sat_fat_per_mg_cap_g_mg": sat_fat_per_mg_cap,
            "lpr_fat_per_kshu": lpr_shu,
            "pack1_sat_fat_dv_pct": dv_sat_1,
            "pack2_fat_g": r2(fat_d * 2, "0.1"),
            "pack2_sat_fat_g": r2(sat_d * 2, "0.1"),
            "pack2_sugar_g": r2(sugar_d * 2, "0.1"),
            "pack2_sat_fat_dv_pct": dv_sat_2,
            "pack2_fat_dv_pct": dv_fat_2,
            "pack2_sodium_dv_pct": dv_sod_2,
        })

    # CAPKO 16-product tier summary
    tiers = {}
    for t in ["Mild", "Hot", "Extremely hot"]:
        vals = [x["mg_serving"] for x in CAPKO_REGULAR_16 if x["tier"] == t]
        powder_vals = [x["mg_serving"] for x in CAPKO_REGULAR_16 if x["tier"] == t and x["form"] == "Powder"]
        tiers[t] = {
            "n_all": len(vals),
            "mean_mg_serving": r2(mean(vals)),
            "median_mg_serving": r2(median(vals)),
            "min_mg_serving": min(vals),
            "max_mg_serving": max(vals),
            "n_powder_soup": len(powder_vals),
            "mean_powder_ppm_500ml": r2(mean(powder_vals) / 0.50) if powder_vals else None,
            "mean_powder_ppm_550ml": r2(mean(powder_vals) / 0.55) if powder_vals else None,
        }

    # Exact Jin Ramen Mild 2024 water reduction impact (550 mL -> 500 mL)
    jin_fat = Decimal("16.0")
    jin_cap = Decimal("0.66")
    jin_pure_cap = Decimal("4.11") * Decimal("11.1") / Decimal("100")  # 0.45621 mg pure capsaicin
    water_shift = {
        "lipid_g_per_100ml_550ml": r2(jin_fat / Decimal("5.5")),
        "lipid_g_per_100ml_500ml": r2(jin_fat / Decimal("5.0")),
        "lipid_density_increase_pct": r2(((jin_fat / Decimal("5.0")) / (jin_fat / Decimal("5.5")) - 1) * 100, "0.1"),
        "total_capsaicinoid_ppm_550ml": r2(jin_cap / Decimal("0.55")),
        "total_capsaicinoid_ppm_500ml": r2(jin_cap / Decimal("0.50")),
        "pure_capsaicin_mg_serving": r2(jin_pure_cap, "0.001"),
        "pure_capsaicin_ppm_550ml": r2(jin_pure_cap / Decimal("0.55")),
        "pure_capsaicin_ppm_500ml": r2(jin_pure_cap / Decimal("0.50")),
    }

    # Key direct product ratios
    by_name = {x["product_ko"]: x for x in enriched}
    jin_mild = by_name["진라면 순한맛"]
    jin_hot = by_name["진라면 매운맛"]
    shin = by_name["신라면"]
    shin_dry = by_name["신라면 건면"]
    yeul = by_name["열라면"]
    ratios = {
        "hplc_cap_ratio_jin_hot_to_mild": r2(jin_hot["capko_capsaicinoid_mg"] / jin_mild["capko_capsaicinoid_mg"]),
        "hplc_cap_ratio_shin_to_jin_mild": r2(shin["capko_capsaicinoid_mg"] / jin_mild["capko_capsaicinoid_mg"]),
        "hplc_cap_ratio_yeul_to_jin_mild": r2(yeul["capko_capsaicinoid_mg"] / jin_mild["capko_capsaicinoid_mg"]),
        "shu_ratio_jin_hot2024_to_mild": r2(jin_hot["published_shu"] / jin_mild["published_shu"]),
        "lpr_ratio_jin_mild_to_jin_hot2024": r2(jin_mild["lpr_fat_per_kshu"] / jin_hot["lpr_fat_per_kshu"]),
        "lpr_ratio_jin_mild_to_shin": r2(jin_mild["lpr_fat_per_kshu"] / shin["lpr_fat_per_kshu"]),
        "fat_ratio_fried_to_nonfried_shin": r2(shin["fat_g"] / shin_dry["fat_g"]),
        "sat_fat_ratio_fried_to_nonfried_shin": r2(shin["sat_fat_g"] / shin_dry["sat_fat_g"]),
    }

    return {
        "products": enriched,
        "capko_regular_16_summary": tiers,
        "jin_mild_2024_water_shift": water_shift,
        "key_ratios": ratios,
        "psychophysical_benchmarks": {
            "lyu_2021_soup_thickness_1ppm_pct": 42.0,
            "lyu_2021_soup_thickness_10ppm_pct": 89.0,
            "yang_2020_saliva_5ppm_pct": 75.0,
            "chon_2025_st_n": 52,
            "chon_2025_ss_n": 27,
            "chon_2025_st_pct": r2(Decimal("52") / Decimal("79") * 100, "0.1"),
            "chon_2025_ss_pct": r2(Decimal("27") / Decimal("79") * 100, "0.1"),
            "yoon_2023_ramen_liking_1sample": 7.2,
            "yoon_2023_ramen_liking_3sample": 6.4,
            "yoon_2023_ramen_liking_drop_pct": r2((Decimal("7.2") - Decimal("6.4")) / Decimal("7.2") * 100, "0.1"),
        },
    }


def make_figures(summary: dict) -> None:
    setup_korean_font()
    products = summary["products"]

    # Figure 1: Broth Capsaicinoid Concentration (ppm) vs. Fat Load (g/serving), colored by Visual Cue
    fig, ax = plt.subplots(figsize=(9.5, 6.0), dpi=200)
    hplc_prods = [p for p in products if p["broth_cap_ppm_1pack"] is not None]
    # Add Shin Non-Fried using Shin's capsaicinoid proxy? No — ONLY plot directly verified data!
    # Plot exact CAPKO-measured + Sarigomtang (0.00 mg) products on X=broth_cap_ppm_1pack, Y=fat_g
    # And add Shin Non-Fried in a second panel using published SHU so zero proxy assumptions are mixed!
    color_map = {
        "red": "#D62728",
        "red_brown": "#B2472A",
        "red_orange": "#E67E22",
        "brown_kelp": "#8C6D46",
        "white": "#5D7B93",
    }
    label_map = {
        "red": "붉은 국물 (고매운맛 기대)",
        "red_brown": "붉은·진갈색 국물 (매운맛 기대 점화)",
        "red_orange": "주황·붉은 국물",
        "brown_kelp": "갈색 다시마 국물",
        "white": "백색 국물 (사골 기대)",
    }

    plotted_cats = set()
    for p in hplc_prods:
        c = color_map[p["broth_color"]]
        lbl = label_map[p["broth_color"]] if p["broth_color"] not in plotted_cats else None
        plotted_cats.add(p["broth_color"])
        size = 240 if p["product_ko"] == "진라면 순한맛" else 130
        edge = "#111111" if p["product_ko"] == "진라면 순한맛" else "white"
        lw = 2.2 if p["product_ko"] == "진라면 순한맛" else 1.0
        ax.scatter(p["broth_cap_ppm_1pack"], p["fat_g"], s=size, c=c, edgecolors=edge, linewidths=lw, zorder=4, label=lbl)

    # Psychophysical vertical benchmark lines
    ax.axvline(1.0, color="#666666", linestyle="--", linewidth=1.2, zorder=2)
    ax.text(0.94, 17.72, "Lyu et al. (2021)\n1 ppm (+42% 점도역치)", fontsize=8.3, color="#444444", va="top", ha="right")
    ax.axvline(5.0, color="#2E7D32", linestyle=":", linewidth=1.5, zorder=2)
    ax.text(5.06, 17.72, "Yang et al. (2020)\n5 ppm (+75% 타액분비)", fontsize=8.3, color="#2E7D32", va="top", ha="left")

    # Highlight the "Unmasked Greasy Red-Broth Zone"
    ax.axvspan(0.5, 2.0, ymin=0.45, ymax=0.95, color="#FDEBD0", alpha=0.45, zorder=1)
    ax.text(1.25, 13.7, "저자극·고지질 붉은 국물 구간\n(기대 불일치 + 마스킹 취약)", fontsize=8.5, ha="center", color="#935116",
            bbox=dict(boxstyle="round,pad=0.3", fc="#FFF5E6", ec="#D35400", alpha=0.9))

    offsets = {
        "진라면 순한맛": (0.14, 0.30),
        "진라면 매운맛": (-0.65, 0.35),
        "신라면": (0.20, -0.50),
        "안성탕면": (0.28, 0.12),
        "사리곰탕면": (0.08, -0.50),
        "너구리 순한맛": (0.14, -0.45),
        "너구리 얼큰한맛": (0.14, -0.45),
        "삼양라면 오리지널": (0.22, -0.48),
        "열라면": (-0.55, 0.32),
    }
    for p in hplc_prods:
        dx, dy = offsets.get(p["product_ko"], (0.1, 0.15))
        weight = "bold" if p["product_ko"] == "진라면 순한맛" else "normal"
        ax.annotate(
            f"{p['product_ko']}\n({p['broth_cap_ppm_1pack']} ppm)",
            (p["broth_cap_ppm_1pack"], p["fat_g"]),
            xytext=(p["broth_cap_ppm_1pack"] + dx, p["fat_g"] + dy),
            fontsize=8.2,
            fontweight=weight,
            arrowprops=dict(arrowstyle="-", color="#999999", lw=0.7),
            zorder=5,
        )

    ax.set_xlim(-0.3, 7.4)
    ax.set_ylim(12.8, 18.0)
    ax.set_xlabel("조리 국물 내 추정 캡사이시노이드 농도 (ppm = mg/L, Cho & Kwon 2020 HPLC 기반)", fontsize=10)
    ax.set_ylabel("1봉지 지방 함량 (g, 유탕면 팜유 기반)", fontsize=10)
    ax.set_title("한국 주요 유탕 봉지라면의 지질 부하 대비 국물 캡사이시노이드 농도 및 감각 역치 비교", fontsize=11.5, fontweight="bold", pad=12)
    ax.grid(True, linestyle="-", alpha=0.2)
    ax.legend(loc="lower right", frameon=True, fontsize=8.3)
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "fig1_lipid_capsaicin_quadrant.png", dpi=200)
    plt.close(fig)

    # Figure 2: 1-Pack vs. 2-Pack Cumulative Lipid-Trigeminal Imbalance Paradox
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.0, 5.0), dpi=200)

    compare_names = ["진라면 순한맛", "안성탕면", "사리곰탕면", "진라면 매운맛", "신라면", "열라면", "신라면 건면"]
    prods_c = [next(p for p in products if p["product_ko"] == n) for n in compare_names]
    x = list(range(len(prods_c)))
    sat1 = [p["sat_fat_g"] for p in prods_c]
    sat2 = [p["pack2_sat_fat_g"] for p in prods_c]

    w = 0.36
    ax1.bar([i - w / 2 for i in x], sat1, width=w, color="#5DADE2", label="1봉지 포화지방 (g)")
    ax1.bar([i + w / 2 for i in x], sat2, width=w, color="#C0392B", label="2봉지 누적 포화지방 (g)")
    ax1.axhline(15.0, color="#1B2631", linestyle="--", linewidth=1.3, label="한국 1일 영양성분 기준치 (15 g)")
    ax1.set_xticks(x)
    ax1.set_xticklabels([n.replace(" ", "\n") for n in compare_names], fontsize=8.3)
    ax1.set_ylabel("포화지방 (g)", fontsize=9.5)
    ax1.set_title("(A) 1봉 vs. 2봉 누적 포화지방 부하", fontsize=10.5, fontweight="bold")
    ax1.set_ylim(0, 21)
    ax1.legend(fontsize=8, loc="upper right")
    ax1.grid(axis="y", alpha=0.25)

    # Right panel: SHU-based Lipid-to-Pungency Ratio (g fat per 1,000 SHU) for published-SHU products
    lpr_names = ["안성탕면", "진라면 순한맛", "진라면 약간매운맛", "삼양라면 오리지널", "너구리 얼큰한맛", "진라면 매운맛", "신라면", "열라면"]
    prods_l = [next(p for p in products if p["product_ko"] == n) for n in lpr_names]
    lpr_vals = [p["lpr_fat_per_kshu"] for p in prods_l]
    bar_colors = ["#C0392B" if n == "진라면 순한맛" else ("#8E44AD" if n == "진라면 약간매운맛" else ("#D4AC0D" if n == "안성탕면" else "#5D6D7E")) for n in lpr_names]

    y = list(range(len(prods_l)))
    bars = ax2.barh(y, lpr_vals, color=bar_colors)
    ax2.set_yticks(y)
    ax2.set_yticklabels(lpr_names, fontsize=8.5)
    ax2.invert_yaxis()
    ax2.set_xlabel("지질-자극 비율 LPR (지방 g / 1,000 SHU)", fontsize=9.5)
    ax2.set_title("(B) 단위 매운맛(1,000 SHU)당 지질 부하 (높을수록 마스킹 취약)", fontsize=10.5, fontweight="bold")
    ax2.set_xlim(0, 31)
    for bar, val in zip(bars, lpr_vals):
        ax2.text(val + 0.4, bar.get_y() + bar.get_height() / 2, f"{val:.2f}", va="center", fontsize=8.3)
    ax2.grid(axis="x", alpha=0.25)

    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "fig2_cumulative_load_paradox.png", dpi=200)
    plt.close(fig)


def main() -> None:
    rows = load_ramen_matrix()
    summary = compute_metrics(rows)
    out_json = RESULTS_DIR / "analysis_summary.json"
    out_json.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    make_figures(summary)
    print(json.dumps({
        "capko_regular_16_summary": summary["capko_regular_16_summary"],
        "jin_mild_2024_water_shift": summary["jin_mild_2024_water_shift"],
        "key_ratios": summary["key_ratios"],
        "psychophysical_benchmarks": summary["psychophysical_benchmarks"],
    }, ensure_ascii=False, indent=2))
    print("\n--- Product Table ---")
    for p in summary["products"]:
        print(
            f"{p['product_ko']:12s} | fat={p['fat_g']:4.1f}g (2pk={p['pack2_fat_g']:4.1f}g) | "
            f"sat={p['sat_fat_g']:3.1f}g (2pk DV={p['pack2_sat_fat_dv_pct']:5.1f}%) | "
            f"cap={str(p['capko_capsaicinoid_mg']):>4s}mg ({str(p['broth_cap_ppm_1pack']):>4s} ppm) | "
            f"SHU={str(p['published_shu']):>4s} | LPR={str(p['lpr_fat_per_kshu']):>5s} | "
            f"g/100mL={p['lipid_g_per_100ml']:4.2f}"
        )


if __name__ == "__main__":
    main()
