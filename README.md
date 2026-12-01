# Korean Ramyeon Spiciness & Perceived Oiliness Study

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24712252.svg)](https://doi.org/10.5281/zenodo.24712252)

[한국어 README](README.ko.md) · [Web Article (KO / EN)](https://hobby-programmer-5000.github.io/articles/jin-ramen-mild/) · [Zenodo Archive (v1.0.0)](https://zenodo.org/records/24712253)

An independent, reproducible multidisciplinary quantitative study examining why eating two packs of low-capsaicin red-broth fried instant noodles (Ottogi Jin Ramen Mild) can feel unexpectedly oily, and contrasting sensory-science mechanisms with empirical consumer discourse across **3,643 anonymized Korean YouTube comments**.

## Key Findings at a Glance

1. **Exposure, not a population gene:** Twin heritability (18%–58%; Törnwall et al., 2012) and *TRPV1* SNPs (Okamoto et al., 2018) explain individual threshold variation, whereas 17 days of 6 ppm capsaicin rinsing already induces desensitization without changing *TRPV1* expression (Nolden et al., 2023).
2. **Sub-threshold masking + Two-Pack Paradox:** From CAPKO HPLC data (Cho & Kwon, 2020), Jin Ramen Mild contains **0.66 mg** capsaicinoids per pack (**1.32 ppm** in 500 mL; **0.91 ppm** pure capsaicin), far below 5–10 ppm salivation/thickness-masking benchmarks (Yang et al., 2020; Lyu et al., 2021), while holding the same **16.0 g fat / 8.0 g saturated fat** as Shin Ramyun (LPR **25.00** vs. **4.71 g/kSHU**). Cooking 2 packs doubles saturated fat to **16.0 g (106.7% Korea DV)** while leaving broth capsaicinoid concentration fixed at **1.32 ppm**.
3. **Empirical plot twists (N = 3,643 comments; 1,018 unambiguous single-product mentions; 127 Jin Mild vs. Spicy comparisons):**
   - Jin Ramen Mild (n = 382) posted the highest positive fandom (**23.82%**) and savory/clean praise (**7.07%**) with the lowest dislike rate (**2.09%** vs. Jin Spicy **11.68%**, *p* = 3.0 × 10⁻⁶), reflecting strong spicy-sensitive self-selection on YouTube.
   - Cloying-sweetness complaints spiked in **Jin Ramen Spicy (7.11%)** over Jin Mild (**0.26%**, Fisher *p* = 2.0 × 10⁻⁶), showing reverse expectancy disconfirmation.
   - Compensatory toppings (kimchi, black pepper, chili) peaked in 0 ppm **Sarigomtang (9.03%**, *p* = 0.0016) and high-fat **Anseongtangmyeon (7.14%**, *p* = 0.0072).
   - **18.9% (24/127)** of head-to-head comments requested a half-and-half or mildly spicy middle tier.

## Repository Contents

| Path | Description |
| :--- | :--- |
| [paper_korean_ramen_spiciness_en.md](paper_korean_ramen_spiciness_en.md) / [report_jin_ramen_mild_study_en.pdf](report_jin_ramen_mild_study_en.pdf) | **Full Quantitative Working Paper (English)** — 23 verified DOIs, CAPKO HPLC analysis, YouTube empirical study, 2×2×2 follow-up protocol |
| [paper_korean_ramen_spiciness.md](paper_korean_ramen_spiciness.md) / [report_jin_ramen_mild_study.pdf](report_jin_ramen_mild_study.pdf) | **Full Quantitative Working Paper (Korean)** |
| [essay_why_jin_mild_feels_greasy_en.md](essay_why_jin_mild_feels_greasy_en.md) | **General-Audience Data Essay (English)** — 21 verified DOIs |
| [essay_why_jin_mild_feels_greasy.md](essay_why_jin_mild_feels_greasy.md) / [essay_jin_ramen_mild.pdf](essay_jin_ramen_mild.pdf) | **General-Audience Data Essay (Korean)** |
| [post_x_free_tier.md](post_x_free_tier.md) | **X (Twitter) Free-Tier Summary Drafts** (verified ≤ 280 weighted chars) |
| [data/ramen_matrix.csv](data/ramen_matrix.csv) | 11 Korean instant noodles nutrition, water volume, CAPKO HPLC, and published SHU matrix |
| [data/youtube_ramen_comments.csv](data/youtube_ramen_comments.csv) & [data/youtube_ramen_reviews_clean.csv](data/youtube_ramen_reviews_clean.csv) | Pass 1 (2,400) and confound-filtered Pass 2 (2,073) anonymized YouTube comments (3,643 unique; author names & channel IDs stripped at ingestion) |
| [scripts/analyze_ramen_matrix.py](scripts/analyze_ramen_matrix.py) | Computes ppm, LPR, 2024 water shift, 1-pack vs. 2-pack %DV, and builds `fig1` & `fig2` |
| [scripts/fetch_youtube_comments.py](scripts/fetch_youtube_comments.py) | Official YouTube Data API v3 collector with immediate PII stripping |
| [scripts/discourse_mining_pipeline.py](scripts/discourse_mining_pipeline.py) | Precision Korean sensory regexes + negation window guard (`--self-test`) |
| [scripts/analyze_explicit_mentions.py](scripts/analyze_explicit_mentions.py) | Deduplicates both YouTube passes, isolates 1,018 single-product & 127 head-to-head mentions, runs Yates χ² / Fisher exact tests + Wilson 95% CIs |
| [scripts/plot_fig3_final.py](scripts/plot_fig3_final.py) | Generates `figures/fig3_youtube_discourse_analysis.png` |
| [scripts/build_pdfs.py](scripts/build_pdfs.py) | Renders print-ready A4 PDFs (KO/EN) with embedded charts via headless Chrome |
| [figures/](figures/) | High-resolution charts (`fig1`, `fig2`, `fig3`) |
| [results/](results/) | Machine-readable JSON outputs (`analysis_summary.json`, `discourse_explicit_merged.json`, etc.) |
| [.zenodo.json](.zenodo.json) & [CITATION.cff](CITATION.cff) | Zenodo DOI archiving and GitHub citation metadata (pseudonymous author `HobbyProgrammer5000`) |

## Reproduction

```bash
# 1. Recompute nutrition & CAPKO HPLC matrix + generate fig1 and fig2
uv run --with matplotlib python scripts/analyze_ramen_matrix.py

# 2. (Optional) Re-collect YouTube comments (requires YOUTUBE_API_KEY in local .env)
uv run --with requests --with python-dotenv python scripts/fetch_youtube_comments.py --per-product 600

# 3. Run deduplicated explicit-mention statistical tests and generate fig3
uv run --with scipy python scripts/analyze_explicit_mentions.py
uv run --with matplotlib python scripts/plot_fig3_final.py

# 4. Rebuild all three PDFs (requires local Chrome/Edge)
uv run --with markdown python scripts/build_pdfs.py
```

## Ethics, Privacy & Transparency

- **Co-authorship & AI disclosure:** Co-authored by `hobby-programmer-5000` (human author: research question, direction, verification) and **Google Antigravity** (AI research co-author: OpenAlex/Europe PMC literature retrieval, Python pipelines, visualization, bilingual drafting). All 23 bibliographic DOIs were verified against Crossref, and all statistics were reproduced directly in Python.
- **Privacy:** All YouTube comment author names and channel IDs were discarded during API ingestion. No API keys or personal user paths are stored in this repository.
- **Data attribution:** Bibliographic data from OpenAlex (CC0) and Europe PMC; HPLC measurements from Cho & Kwon (2020), *Food Science & Nutrition*, `10.1002/fsn3.1785` (CAPKO Table 7).
- **License:** MIT (code) / CC BY 4.0 (manuscripts, essays, figures, compiled tables). See [LICENSE](LICENSE).
