# 한국 라면 매운맛 선호와 '진라면 순한맛'의 지각된 느끼함 연구

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24712252.svg)](https://doi.org/10.5281/zenodo.24712252)

[English README](README.md) · [웹 아티클 바로 읽기 (한/영)](https://hobby-programmer-5000.github.io/articles/jin-ramen-mild/) · [Zenodo 아카이브 (v1.0.0)](https://zenodo.org/records/24712253)

"설렁탕도 잘 먹는데 왜 유독 진라면 순한맛 두 봉지를 먹으면 느끼할까?"라는 의문에서 출발해, 동료 심사 논문 23편, CAPKO 한국 상용식품 HPLC 실측 데이터, 공식 YouTube Data API v3 익명 댓글 **3,643건**을 재현 가능한 Python 파이프라인으로 분석한 독립 연구 저장소입니다.

## 핵심 결과 요약

1. **유전자가 아니라 17일 반복 노출:** 쌍둥이 연구(유전 설명력 18~58%; Törnwall et al., 2012)와 *TRPV1* SNP(Okamoto et al., 2018)는 개인별 역치 차이를 설명할 뿐이며, 성인 51명에게 17일간 6 ppm 캡사이신 가글을 반복한 실험만으로 *TRPV1* 발현 변화 없이 탈감작이 유도되었습니다(Nolden et al., 2023).
2. **역치 미달 마스킹 + 2봉지 누적 역설:** CAPKO HPLC 실측(Cho & Kwon, 2020) 기준 진라면 순한맛 1봉지 캡사이시노이드는 **0.66 mg**으로, 500 mL 조리 시 최대 **1.32 ppm**(순수 캡사이신 0.91 ppm)에 그쳐 5~10 ppm 타액·점도 마스킹 기준(Yang et al., 2020; Lyu et al., 2021)에 크게 못 미칩니다. 반면 팜유 지방은 **16.0 g(포화지방 8.0 g)**으로 신라면과 동일해 1,000 SHU당 지방 부하(LPR)가 **25.00 g/kSHU**(신라면 4.71의 5.31배)에 달합니다. 2봉지를 끓이면 포화지방은 **16.0 g(한국 1일 기준치 106.7%)**으로 배가되지만 국물 캡사이신 농도는 **1.32 ppm**으로 고정됩니다.
3. **유튜브 댓글 3,643건(단독 호명 1,018건 · 진순/진매 직접 비교 127건)의 반전:**
   - 진라면 순한맛(n = 382)은 긍정·팬덤(**23.82%**)과 담백·구수 칭찬(**7.07%**)이 가장 높고 불호(**2.09%** vs. 진라면 매운맛 **11.68%**, *p* = 3.0 × 10⁻⁶)가 가장 낮아, 매운맛 민감군(SS)의 강한 자기선택 팬덤을 확인했습니다.
   - '물리는 단맛' 불만은 순한맛(0.26%)이 아니라 **진라면 매운맛(7.11%**, Fisher *p* = 2.0 × 10⁻⁶)에서 집중 발생해 역방향 기대 불일치를 입증했습니다.
   - 김치·후추·고추 같은 보완 토핑은 무캡사이신 **사리곰탕면(9.03%**, *p* = 0.0016)과 고지질 **안성탕면(7.14%**, *p* = 0.0072)에서 유의하게 높았습니다.
   - 진순·진매 직접 비교(n = 127)의 **18.9%(24건)**가 반반 섞기나 약간매운맛 수요를 보고했습니다.

## 저장소 구성

| 파일 / 폴더 | 설명 |
| :--- | :--- |
| [paper_korean_ramen_spiciness.md](paper_korean_ramen_spiciness.md) / [report_jin_ramen_mild_study.pdf](report_jin_ramen_mild_study.pdf) | **다학제 정량 분석 전체 보고서 (국문)** — 검증 DOI 23편, CAPKO HPLC, 유튜브 실증 분석, 2×2×2 후속 실험 제안 |
| [paper_korean_ramen_spiciness_en.md](paper_korean_ramen_spiciness_en.md) / [report_jin_ramen_mild_study_en.pdf](report_jin_ramen_mild_study_en.pdf) | **다학제 정량 분석 전체 보고서 (영문, Zenodo 국제 아카이빙용)** |
| [essay_why_jin_mild_feels_greasy.md](essay_why_jin_mild_feels_greasy.md) / [essay_jin_ramen_mild.pdf](essay_jin_ramen_mild.pdf) | **교양 데이터 에세이 (국문)** — 검증 DOI 21편 |
| [essay_why_jin_mild_feels_greasy_en.md](essay_why_jin_mild_feels_greasy_en.md) | **교양 데이터 에세이 (영문)** |
| [post_x_free_tier.md](post_x_free_tier.md) | **X(트위터) 무료 계정용 핵심 요약 포스트 초안** (가중치 280자 이하 검증 완료) |
| [data/](data/) | 봉지라면 11종 영양·SHU·HPLC 행렬(`ramen_matrix.csv`) 및 비식별 유튜브 댓글 2단계 코퍼스 |
| [scripts/](scripts/) | 정량 분석(`analyze_ramen_matrix.py`), 공식 API 수집(`fetch_youtube_comments.py`), 텍스트 마이닝(`discourse_mining_pipeline.py`, `analyze_explicit_mentions.py`), 차트(`plot_fig3_final.py`), PDF 렌더링(`build_pdfs.py`) |
| [figures/](figures/) | 고해상도 분석 차트 3종 (`fig1`, `fig2`, `fig3`) |
| [results/](results/) | JSON 집계 결과 (`analysis_summary.json`, `discourse_explicit_merged.json` 등) |
| [.zenodo.json](.zenodo.json) / [CITATION.cff](CITATION.cff) | 익명/필명(`HobbyProgrammer5000`) 기반 Zenodo DOI 발급 및 인용 메타데이터 |

## 재현 실행 방법

```powershell
# 1. 영양성분·CAPKO HPLC 정량 분석 및 차트(fig1, fig2) 생성
uv run --with matplotlib python scripts/analyze_ramen_matrix.py

# 2. (선택) 공식 YouTube Data API v3 공개 댓글 재수집 (로컬 .env에 YOUTUBE_API_KEY 필요)
uv run --with requests --with python-dotenv python scripts/fetch_youtube_comments.py --per-product 600

# 3. 통합 중복제거 명시적 호명 통계 검정 및 차트(fig3) 생성
uv run --with scipy python scripts/analyze_explicit_mentions.py
uv run --with matplotlib python scripts/plot_fig3_final.py

# 4. 국문·영문 PDF 3종 생성 (로컬 Chrome/Edge 필요)
uv run --with markdown python scripts/build_pdfs.py
```

## 데이터 출처, 익명화 및 라이선스

- **공동 저자 및 AI 활용 투명성:** 인간 저자(`hobby-programmer-5000`, 연구 기획·방향·최종 검증)와 **Google Antigravity**(AI 연구 공저자, OpenAlex·Europe PMC 문헌 탐색·Python 분석 코드·시각화·한/영 집필)가 공동으로 작성했습니다. 23편의 모든 DOI는 Crossref로 실존 검증했고, 모든 통계 수치는 Python 코드로 직접 산출·검증했습니다.
- **개인정보 비식별화:** 유튜브 댓글 수집 단계에서 작성자 닉네임과 채널 ID를 즉시 배제하여 저장하지 않았습니다.
- **출처:** OpenAlex (CC0), Europe PMC, Cho & Kwon (2020), *Food Science & Nutrition*, `10.1002/fsn3.1785` (CAPKO Table 7).
- **라이선스:** 코드 MIT / 문서·차트·요약표 CC BY 4.0 ([LICENSE](LICENSE) 참조).
