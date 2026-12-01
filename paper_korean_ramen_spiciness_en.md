# Lipid Load, Low Capsaicinoid Concentration, and Red-Broth Expectancy Disconfirmation: A Multidisciplinary Quantitative Analysis of Spicy Instant Noodle Preference and Perceived Oiliness in Korean Mild Ramyeon

**Authors:** hobby-programmer-5000 (Independent Researcher), Google Antigravity (AI Research Co-author)  
**Korean Edition:** [paper_korean_ramen_spiciness.md](paper_korean_ramen_spiciness.md)

---

## Abstract

Korean consumers routinely enjoy non-spicy soup dishes such as seolleongtang, janchi-guksu, and white-broth instant noodles, yet low-pungency deep-fried red-broth instant noodles (exemplified by Ottogi Jin Ramen Mild) elicit polarized reactions citing oiliness or blandness. This study evaluates common genetic explanations and builds a multi-layered quantitative model combining sensory neuroscience, food chemistry, cognitive psychology, and consumer discourse analysis. First, a synthesis of 23 peer-reviewed studies indexed in OpenAlex and Europe PMC indicates that Korean spicy-food familiarity stems primarily from lifespan repeated exposure, acquired desensitization, benign masochism, and the cultural schema of "ramyeonization," with *TRPV1* variation explaining individual differences within populations. Second, HPLC capsaicinoid measurements from the CAPKO database (16 Korean instant noodles; Cho & Kwon, 2020) were integrated with official nutrition labels, published Scoville Heat Units (SHU), and recommended water volumes across 11 major Korean instant noodles. Jin Ramen Mild contains the same palm-oil lipid load as spicy benchmarks (16.0 g fat, 8.0 g saturated fat per pack), while its measured 0.66 mg of total capsaicinoids diluted into the updated September 2024 cooking volume (500 mL) yields a theoretical maximum broth concentration of 1.32 ppm (0.91 ppm pure capsaicin). That concentration lies well below experimental thresholds shown to raise broth viscosity discrimination thresholds by 89% (10 ppm; Lyu et al., 2021) and increase saliva flow by 75% (5 ppm; Yang et al., 2020). Jin Ramen Mild's Lipid-to-Pungency Ratio (LPR) reaches 25.00 g/kSHU, 4.69 times the 2024-renewed Jin Ramen Spicy (5.33 g/kSHU) and 5.31 times Shin Ramyun (4.71 g/kSHU). When preparing two packs, cumulative saturated fat doubles to 16.0 g (106.7% of Korea's 15 g daily reference value) while broth capsaicinoid concentration remains fixed at 1.32 ppm, formalizing a "Concentration-Invariant Masking vs. Cumulative Lipid Load Paradox." Third, 3,643 unique anonymized Korean YouTube comments collected via the official YouTube Data API v3 were analyzed after confound auditing, isolating 1,018 unambiguous single-product mentions and 127 direct Jin Mild vs. Jin Spicy comparisons. Contrary to the initial hypothesis, single-product YouTube mentions of Jin Ramen Mild (n = 382) showed the highest positive fandom (23.82%) and clean/savory praise (7.07%) alongside the lowest dislike rate (2.09% vs. Jin Spicy 11.68%, $p = 3.0 \times 10^{-6}$), reflecting self-selection by spicy-sensitive consumers. Sweetness complaints instead spiked in Jin Ramen Spicy (7.11% vs. Jin Mild 0.26%, $p = 2.0 \times 10^{-6}$), demonstrating reverse expectancy disconfirmation. Acid and trigeminal compensatory toppings (kimchi, black pepper, chili) appeared significantly more often in 0 ppm Sarigomtang (9.03%, $p = 0.0016$) and high-fat Anseongtangmyeon (7.14%, $p = 0.0072$) than in Jin Mild (2.36%). Among 127 head-to-head comments, 18.9% (24/127) requested an intermediate half-and-half heat tier. A controlled 2×2×2 blind sensory experiment and dynamic Time-Intensity/TDS fatigue study are outlined for future industry and university validation.

**Keywords:** Korean ramyeon, Jin Ramen Mild, capsaicin, fried noodle lipid load, trigeminal masking, expectancy disconfirmation, sensory-specific satiety

---

## 1. Introduction

Spicy soup noodles have held the category default in South Korea's instant noodle market for decades. Korea's first domestic instant noodle, Samyang Ramyun, launched in 1963 as a mild chicken-broth product. Red chili powder entered formulations in the mid-1960s, and the commercial breakthrough of Nongshim Shin Ramyun in 1986 cemented spicy red soup as the dominant cultural prototype of ramyeon (Han, 2010). Within this market, Ottogi Jin Ramen has maintained top-tier share by offering both Spicy and Mild variants side by side, yet online consumer debates repeatedly polarize around the mild line.

Korean diners do not reject non-spicy dishes in general. Non-fried soup dishes such as seolleongtang, kalguksu, and janchi-guksu enjoy everyday demand, and even within fried instant noodles, white-broth Sarigomtang, soybean-paste Anseongtangmyeon, and black-bean jjajang noodles hold stable followings. In a blind sensory trial of 106 Seoul consumers, familiar regular jjajang ramyeon scored 6.9 out of 9 and outperformed an overly spicy jjajang sample at 5.0 (Xiao et al., 2025). Acceptance in Korean instant noodles tracks the alignment between sensory expectations and physicochemical composition.

Three research gaps persist across the literature. First, sensory studies have separately established that capsaicin dulls soup viscosity perception (Lyu et al., 2021), stimulates salivary clearance (Kono et al., 2017; Yang et al., 2020), and interacts with red color expectations (Shermer & Levitan, 2014; Spence, 2015), yet few analyses tie those mechanisms directly to measured palm-oil loads and HPLC capsaicinoid levels in Korean instant noodles. Second, repeated ramyeon tasting lowers consumer liking via sensory-specific satiety (Yoon et al., 2023), yet the physicochemical shift between one-pack and two-pack servings lacks formal modeling. Third, reproducible text-mining pipelines testing sensory complaints and compensatory toppings in Korean ramyeon discourse remain scarce.

This study pursues three objectives. First, it integrates 23 peer-reviewed studies across genetics, chemesthesis, crossmodal expectation, and Korean sensory science to evaluate popular genetic explanations. Second, it merges CAPKO HPLC data (Cho & Kwon, 2020) with official nutrient panels, SHU values, and cooking water volumes for 11 Korean instant noodles to compute broth capsaicinoid concentration (ppm), Lipid-to-Pungency Ratio (LPR), the September 2024 water-reduction shift, and a one-pack vs. two-pack cumulative load model. Third, it tests sensory and topping discourse hypotheses on 3,643 anonymized YouTube comments using confound-audited regular expressions and exact statistical tests, concluding with limitations and a controlled follow-up design.

---

## 2. Literature Review

### 2.1 Genetic Predisposition, Acquired Desensitization, and Consumer Segmentation

Attributing Korean spicy-food tolerance solely to a shared population gene conflicts with behavioral genetics and sensory physiology. Twin analyses estimate that genetic factors account for 18% to 58% of variance in oral pungency pleasantness, leaving substantial variance to environmental exposure (Törnwall et al., 2012). At the molecular level, single-nucleotide polymorphisms in the *TRPV1* receptor gene (including six variants linked to burning pain and eleven to capsaicin sensitivity, notably homozygous I585V) explain individual threshold variation among Japanese adults (Okamoto et al., 2018), without defining an ethnicity-wide chili-tolerance allele.

Cross-cultural intake differences align much more closely with lifespan exposure. A narrative review of 38 chili-preference studies found that childhood-to-adult dietary environment and repeated intake exerted the strongest influence among five candidate factors: culture, exposure, sex, genetics, and personality (Siebert et al., 2022). In an experimental intervention with 51 healthy adults, rinsing twice daily for 17 days with a 6 ppm capsaicin solution induced significant oral desensitization compared with controls without altering *TRPV1* gene expression (Nolden et al., 2023). Everyday dietary exposure modifies sensory tolerance rapidly without genetic shifts.

Psychologically, bounded exposure turns an initially aversive trigeminal signal into pleasure through benign masochism, with many consumers preferring heat near their upper tolerance limit (Rozin et al., 2013). Recent reviews emphasize sensation seeking, reward sensitivity, and social media reinforcement as drivers distinct from basic taste liking (Uçuk & Spence, 2026). Even inside Korea, spiciness response splits sharply. Hierarchical clustering of 79 Korean consumers using commercial ramyeon samples separated a spicy-tolerant group (ST; n = 52, 65.8%) from a spicy-sensitive group (SS; n = 27, 34.2%), and the two clusters differed sharply in kimchi spiciness liking and Just-About-Right ratings ($p < 0.001$; Chon & Kim, 2025).

### 2.2 Trigeminal Interaction of Capsaicin, Noodle Lipids, and Saliva

Capsaicin activates TRPV1 ion channels on trigeminal nerve endings, a chemesthetic pathway that also processes liquid viscosity, oil coating, and tactile mouthfeel. In a bouillon soup study (n = 47), adding capsaicin raised liquid thickness discrimination thresholds from 11.3 mPa·s at 0 ppm to 16.1 mPa·s at 1 ppm (+42%) and 21.4 mPa·s at 10 ppm (+89%), both inside the broth and after pre-rinse exposure regardless of habitual chili consumption (Lyu et al., 2021). Trigeminal neural noise directly masks heavy, viscous liquid mouthfeel.

Food matrix state alters this masking profile. In an evaluation of liquid tomato soup versus solid beef patties and curry rice (n = 66), chili addition produced stronger burn in liquid soup and significantly suppressed perceived sweetness, sourness, and tomato flavor as pungency rose (Lyu et al., 2022). Lowering capsaicin in liquid ramyeon therefore uncovers both palm-oil coating and underlying broth sweetness and rich beef-stock flavor.

Capsaicin also acts as a potent sialogogue. Among 18 adults tested across capsaicin and five basic taste solutions, capsaicin produced the largest surge in salivary flow alongside elevated salivary alpha-amylase and sympathetic activity (Kono et al., 2017). In vivo measurements showed that 5 ppm capsaicin increased saliva secretion by 75% and diluted retronasal aroma release to 49%–83% of control levels depending on compound hydrophobicity (Yang et al., 2020). Oral processing experiments further showed that chili addition increased bolus saliva incorporation, water drinking, and inter-bite intervals while reducing oral exposure time and chew counts (Lyu et al., 2023). Conversely, dietary fat partitions lipophilic capsaicin into the lipid phase and lowers perceived burn (Gaiser & Hayes, 2024). In deep-fried instant noodles, palm oil and capsaicin counterbalance each other's excess sensations.

### 2.3 Red-Broth Expectancy Disconfirmation and Cumulative Intake Fatigue

Why Jin Ramen Mild draws more comments about oiliness or flatness than Sarigomtang, despite identical 16.0 g fat levels, connects to crossmodal expectation theory. Food color is the primary intrinsic cue shaping pre-consumption flavor predictions, and large mismatches produce negatively valenced disconfirmation (Spence, 2015). Cardello and Sawyer (1992) showed that wider gaps between expected and experienced sensory attributes systematically reduce acceptability and purchase intent, while Piqueras-Fiszman and Spence (2014) formalized how extrinsic and intrinsic cues govern assimilation versus contrast responses.

Red color maps directly onto expected heat. In salsa trials, participants expected red samples to be significantly spicier than non-red samples, and darker, more saturated reds raised expected piquancy further (Shermer & Levitan, 2014). Spence (2018) noted that color-induced sensory assimilation holds only when actual stimulation stays close to expectation and breaks into contrast when the gap widens. Korea's historical "ramyeonization" bound red-brown instant noodle broth to sharp spiciness (Han, 2010). White-broth Sarigomtang sets a beef-bone expectation from sight alone, while red-brown Jin Ramen Mild triggers spicy expectations before delivering mild, mildly sweet, oil-rich broth.

Intake volume compounds this effect. Comparing Korean consumer liking across sample counts in low-complexity almond beverages (n = 322) versus high-complexity vegan ramyeon (n = 287), Yoon et al. (2023) observed stable beverage scores across 1, 2, and 4 samples, whereas ramyeon liking dropped 11.1% from single-sample tasting (7.2) to 3-sample (6.4) and 5-sample (6.4) sessions ($p < 0.05$) through hedonic contrast, carryover, and sensory-specific satiety.

---

## 3. Quantitative Analysis I: Lipid-Capsaicinoid Matrix and Cumulative Load Model

### 3.1 Data Sources and Derived Metrics

Two verified datasets were combined in [ramen_matrix.csv](data/ramen_matrix.csv) and analyzed reproducibly with [analyze_ramen_matrix.py](scripts/analyze_ramen_matrix.py):

1. **HPLC capsaicinoid measurements:** Individual capsaicin, dihydrocapsaicin, and total capsaicinoid amounts (mg/serving) for 16 commercial Korean instant noodles (13 powdered soup noodles, 3 liquid-sauce noodles) were extracted from Table 7 of the CAPKO database (Cho & Kwon, 2020).
2. **Eleven-product nutrition, color, and SHU matrix:** Official single-pack nutrition facts, recommended cooking water (mL), visual broth cues, and published SHU values were compiled for Jin Ramen Mild alongside same-brand comparators (Jin Ramen Spicy, 2025 Jin Ramen Mildly Spicy), high-heat fried controls (Shin Ramyun, Yeul Ramen, Neoguri Spicy), a low-lipid air-dried control (Shin Ramyun Non-Fried), flavor-axis controls (Anseongtangmyeon, Samyang Ramyun Original, Neoguri Mild), and a white-broth visual control (Sarigomtang). Undisclosed official SHU values (Shin Ramyun Non-Fried, Neoguri Mild) were left blank without proxy estimation.

Three metrics were calculated. First, theoretical maximum broth capsaicinoid concentration ($\text{ppm} = \text{mg/L}$) equals single-pack HPLC capsaicinoids (mg) divided by recommended water volume (L). Because lipophilic capsaicin partially partitions into palm oil (Gaiser & Hayes, 2024), this figure represents an upper bound on free aqueous concentration reaching oral TRPV1 receptors. Second, the **Lipid-to-Pungency Ratio (LPR)** quantifies fat load per unit heat as $\text{LPR} = \text{Fat (g)} / (\text{SHU} / 1000)$. Third, cumulative 1-pack and 2-pack intakes were expressed as percentages of South Korea's Ministry of Food and Drug Safety (MFDS) daily reference values (54 g fat, 15 g saturated fat, 2,000 mg sodium), alongside broth lipid density ($\text{g/100 mL}$).

### 3.2 CAPKO Tier Structure and Eleven-Product Comparison

Aggregating the 16 CAPKO instant noodles by heat tier showed clear separation. Mild noodles (n = 6; 5 powdered soup) averaged 0.70 mg/serving (median 0.70 mg, range 0.57–0.82 mg), yielding a powdered-soup mean of 1.38 ppm in 500 mL (1.26 ppm in 550 mL). Hot noodles (n = 7; 6 powdered soup) averaged 1.51 mg/serving (median 1.66 mg, range 1.00–2.10 mg), yielding 3.13 ppm in 500 mL (2.85 ppm in 550 mL). Extremely hot noodles (n = 3; 2 powdered soup) averaged 5.60 mg/serving (range 3.31–7.18 mg), reaching 9.62 ppm in 500 mL (8.75 ppm in 550 mL).

| Product | Noodle Type | Broth Color Cue | Fat 1-Pack / 2-Pack (g) | 2-Pack Sat. Fat (%DV) | Water (mL) | Lipid Density (g/100 mL) | CAPKO HPLC (mg) | Est. Broth Conc. (ppm) | Published SHU | LPR (g/kSHU) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Jin Ramen Mild** | Fried | Red-brown | 16.0 / 32.0 | 16.0 (106.7%) | 500 | **3.20** | **0.66** | **1.32** | 640 | **25.00** |
| **Anseongtangmyeon** | Fried | Red-brown (doenjang) | 17.0 / 34.0 | 18.0 (120.0%) | 550 | 3.09 | 0.79 | 1.44 | 640 | 26.56 |
| **Sarigomtang** | Fried | **White (beef bone)** | 16.0 / 32.0 | 16.0 (106.7%) | 550 | 2.91 | 0.00 | 0.00 | 0 | N/A |
| **Neoguri Mild** | Fried | Brown (kelp udon) | 15.0 / 30.0 | 16.0 (106.7%) | 550 | 2.73 | 0.57 | 1.04 | Undisclosed | N/A |
| **Samyang Original** | Fried | Orange-red (ham) | 16.0 / 32.0 | 16.0 (106.7%) | 550 | 2.91 | 0.82 | 1.49 | 1,900 | 8.42 |
| **Jin Mildly Spicy** | Fried | Red broth | 18.0 / 36.0 | 18.0 (120.0%) | 500 | 3.60 | Unmeasured | N/A | 1,650* | 10.91 |
| **Neoguri Spicy** | Fried | Red broth | 15.0 / 30.0 | 16.0 (106.7%) | 550 | 2.73 | 1.66 | 3.02 | 2,100 | 7.14 |
| **Jin Ramen Spicy** | Fried | Red broth | 16.0 / 32.0 | 16.0 (106.7%) | 500 | 3.20 | 1.71** | 3.42** | 3,000** | **5.33** |
| **Shin Ramyun** | Fried | Red broth | 16.0 / 32.0 | 16.0 (106.7%) | 550 | 2.91 | 2.10 | 3.82 | 3,400 | **4.71** |
| **Yeul Ramen** | Fried | Red broth | 16.0 / 32.0 | 16.0 (106.7%) | 500 | 3.20 | 3.31 | 6.62 | 5,013 | **3.19** |
| **Shin Non-Fried** | **Air-dried** | Red broth | **3.6 / 7.2** | **2.4 (16.0%)** | 500 | **0.72** | Unmeasured | N/A | Undisclosed | N/A |

*\* Jin Ramen Mildly Spicy (May 2025 launch) uses the midpoint (1,650 SHU) of its published 1,500–1,800 SHU range. \*\* Jin Ramen Spicy's 1.71 mg (3.42 ppm) CAPKO value was measured before the September 2024 renewal (~2,000 SHU); post-renewal SHU rose to ~3,000 SHU. Computed metrics are stored in [analysis_summary.json](results/analysis_summary.json).*

![Lipid load versus estimated broth capsaicinoid concentration and sensory thresholds across Korean instant noodles](figures/fig1_lipid_capsaicin_quadrant.png)

Four structural patterns emerge from Table 1 and Figure 1:

1. **Sub-threshold masking and salivation:** Diluting Jin Ramen Mild's 0.66 mg of total capsaicinoids into 500 mL yields at most 1.32 ppm (0.91 ppm pure capsaicin from 0.456 mg), far short of the 5 ppm salivation benchmark (Yang et al., 2020) and 10 ppm strong thickness-masking benchmark (Lyu et al., 2021). Accounting for lipid partitioning into 16.0 g of palm oil (Gaiser & Hayes, 2024), free aqueous TRPV1 stimulation likely dips below 1 ppm. Yeul Ramen (6.62 ppm) surpasses the 5 ppm salivation level, while Shin Ramyun (3.82 ppm) and pre-renewal Jin Spicy (3.42 ppm) supply 2.59 to 5.02 times Jin Mild's concentration.
2. **Equal palm oil, 4.69–5.31x wider LPR:** Jin Mild, Jin Spicy, and Shin Ramyun share identical single-pack fat (16.0 g) and saturated fat (8.0 g), whereas air-dried Shin Non-Fried lowers total fat 4.44-fold (3.6 g) and saturated fat 6.67-fold (1.2 g). Yet Jin Mild's LPR (25.00 g/kSHU) is 4.69 times 2024 Jin Spicy (5.33 g/kSHU) and 5.31 times Shin Ramyun (4.71 g/kSHU).
3. **Color and flavor-axis separation across controls:** Sarigomtang matches Jin Mild's 16.0 g fat with 0.00 mg capsaicinoids, yet white soup prevents spicy-broth disconfirmation. Anseongtangmyeon reaches an equally high LPR (26.56 g/kSHU) while shifting aroma toward fermented soybean paste (doenjang) and lower sugar (3.0 g). Jin Mild places beef-bone seasoning, glucose, and soy sauce directly behind salt and sugar, pushing chili powder lower while retaining a red-brown visual cue.
4. **Natural experiment from the 2024 renewal and 2025 Mildly Spicy launch:** In September 2024, Ottogi cut recommended water for Jin Ramen from 550 mL to 500 mL (-9.1%). Jin Spicy simultaneously lifted heat from ~2,000 to ~3,000 SHU, while Jin Mild remained near 640–700 SHU with richer beef-stock notes. Jin Mild's broth lipid density climbed 10.0% from 2.91 to 3.20 g/100 mL, while pure capsaicin nudged only from 0.83 to 0.91 ppm. Eight months later (May 2025), Ottogi released Jin Ramen Mildly Spicy (LPR 10.91 g/kSHU) to bridge that gap.

### 3.3 Concentration-Invariant Masking vs. Cumulative Lipid Load Paradox

![One-pack versus two-pack cumulative saturated fat load and lipid-to-pungency ratio](figures/fig2_cumulative_load_paradox.png)

Cooking two standard packs of deep-fried ramyeon at double water volume (1,000–1,100 mL) introduces a sharp physicochemical asymmetry (Figure 2A):

- **Linear doubling of cumulative lipid and sugar load:** Two packs of Jin Ramen Mild deliver 32.0 g of total fat (59.3% DV) and 16.0 g of saturated fat, reaching **106.7%** of South Korea's 15.0 g daily benchmark in one meal. Sugar doubles from 4.0 g to 8.0 g, and total oral exposure and swallow counts roughly double, accelerating the sensory-specific satiety decline documented by Yoon et al. (2023).
- **Invariance of masking concentration:** Doubling both seasoning and water holds broth capsaicinoid concentration fixed at 1.32 ppm (0.91 ppm pure capsaicin). Per-spoonful TRPV1 activation and salivary clearance do not scale up, so cumulative palm-oil coating outpaces oral clearance in the second half of the meal. Spicy controls carry the same 32.0 g of fat across two packs, yet 3.42–6.62 ppm capsaicinoids continuously suppress viscosity sensitivity (Lyu et al., 2021) and promote salivary dilution and water intake (Lyu et al., 2023; Yang et al., 2020).

---

## 4. Quantitative Analysis II: Text Mining of 3,643 Anonymized YouTube Comments

### 4.1 Collection, Confound Audit, and Precision Lexicon

Adapting online ramyeon review analytics (Kim et al., 2018), public Korean comments covering four target products (Jin Ramen Mild, Jin Ramen Spicy, Anseongtangmyeon, Sarigomtang) were gathered in two passes via the official YouTube Data API v3 (`search.list`, `commentThreads.list`) using [fetch_youtube_comments.py](scripts/fetch_youtube_comments.py). Author display names and channel IDs were stripped at ingestion. Auditing Pass 1 (29 videos, 2,400 comments) exposed three confounds:

1. **Lexical false positives:** Naive substring matching misclassified the Korean verb *neukkida* ("to feel") as *neukkihada* ("greasy"), faction suffixes (*jinsun-pa*, *jinmae-pa*) as scallions (*pa*), and the adverb *jinjja* ("really") as salty (*jjada*).
2. **Recipe hacks and mukbang praise:** Viral high-fat hack videos (such as sesame-oil/MSG recipes or yukgaejang transformations) and compliments on a host's clean eating style contaminated product-level sentiment.
3. **Mixed-product comparison threads:** Videos comparing Jin Mild versus Jin Spicy contained comments referencing both variants, making video-level query labels noisy.

Pass 2 collected 2,073 comments across 25 pure review and comparison videos after excluding 17 recipe-modification keywords. Deduplicating both passes yielded **3,643 unique anonymized comments**. Applying adjective-inflection regexes, host-praise exclusions, and a Korean negation context guard (-7/+9 characters) in [analyze_explicit_mentions.py](scripts/analyze_explicit_mentions.py), we isolated **1,018 comments unambiguously naming exactly one of five brands** (Jin Mild, Jin Spicy, Anseongtangmyeon, Sarigomtang, Shin Ramyun) and **127 comments directly comparing Jin Mild and Jin Spicy** ([discourse_explicit_merged.json](results/discourse_explicit_merged.json)).

### 4.2 Single-Product Mentions (N = 1,018) and Head-to-Head Comparisons (n = 127)

| Explicitly Named Product | n | Positive / Fandom (%) | Dislike / Disappointed (%) | Clean / Savory (%) | Oily / Cloying (%) | Bland / Flat (%) | Sweet Complaint (%) | Compensatory Toppings* (% [95% CI]) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Jin Ramen Mild** | 382 | **23.82** (91) | **2.09** (8) | **7.07** (27) | 0.26 (1) | 0.79 (3) | 0.26 (1) | 2.36 (9) [1.24, 4.42] |
| **Jin Ramen Spicy** | 197 | 8.63 (17) | **11.68** (23) | 1.52 (3) | 1.52 (3) | 1.02 (2) | **7.11** (14) | 3.05 (6) [1.40, 6.49] |
| **Anseongtangmyeon** | 238 | 15.97 (38) | 6.30 (15) | 5.88 (14) | 1.68 (4) | 1.68 (4) | 0.42 (1) | **7.14** (17) [4.51, 11.14] |
| **Sarigomtang** | 144 | 14.58 (21) | 4.86 (7) | 0.00 (0) | 0.69 (1) | 0.00 (0) | 0.00 (0) | **9.03** (13) [5.36, 14.83] |
| **Shin Ramyun** | 57 | 8.77 (5) | 10.53 (6) | 3.51 (2) | 0.00 (0) | 0.00 (0) | 1.75 (1) | 1.75 (1) [0.31, 9.29] |

*\* Compensatory toppings: comments mentioning kimchi (acid), black pepper (piperine), or fresh/powdered chili (capsaicin). Counts appear in parentheses; brackets show 95% Wilson confidence intervals.*

![Explicit single-product mention proportions and compensatory topping rates across 3,643 anonymized YouTube comments](figures/fig3_youtube_discourse_analysis.png)

Testing each brand against Jin Ramen Mild (n = 382) with Yates-corrected $\chi^2$ and Fisher exact tests yielded four empirical results:

1. **Rejection of prior H1 and confirmation of SS-group self-selection:** Oiliness (0.26%) and blandness (0.79%) rates in Jin Mild single-product mentions did not exceed comparator brands. Jin Mild achieved significantly higher positive fandom (23.82%) than Jin Spicy (8.63%, $\text{OR} = 3.311$, $p = 1.5 \times 10^{-5}$), Anseongtangmyeon (15.97%, $p = 0.025$), Sarigomtang (14.58%, $p = 0.029$), and Shin Ramyun (8.77%, $p = 0.017$). Clean/savory mentions (7.07%) exceeded Jin Spicy (1.52%, $\text{OR} = 4.918$, $p = 0.0029$) and Sarigomtang (0.00%, $p = 0.0002$), while dislikes (2.09%) fell far below Jin Spicy (11.68%, $\text{OR} = 0.162$, $p = 3.0 \times 10^{-6}$) and Shin Ramyun (10.53%, $p = 0.0029$). Spicy-sensitive consumers (34.2% of Korean diners; Chon & Kim, 2025) actively self-select into Jin Mild videos and vocalize brand loyalty.
2. **Reverse sweetness expectancy disconfirmation in Jin Ramen Spicy ($p = 2.0 \times 10^{-6}$):** Complaints about cloying sweetness concentrated in **Jin Ramen Spicy (7.11%, 14/197)** over Jin Mild (0.26%, 1/382; $\text{OR} = 0.034$, Fisher $p = 2.0 \times 10^{-6}$), with commenters noting switches to Shin Ramyun due to Jin Spicy's lingering sweetness. Mild buyers accept sweet-savory broth (4.0 g sugar), whereas spicy buyers expect clean pungency and experience disconfirmation from Jin Spicy's 4.6 g sugar profile.
3. **Broader validation of compensatory toppings (H2):** Jin Mild's topping rate (2.36%) matched Jin Spicy (3.05%, $p > 0.05$), whereas **0 ppm Sarigomtang (9.03%, $\text{OR} = 0.243$, $p = 0.0016$)** and **high-fat Anseongtangmyeon (7.14%, $\text{OR} = 0.314$, $p = 0.0072$)** showed significantly higher topping rates than Jin Mild. Commenters explicitly noted never finishing two packs of Sarigomtang and recommended black pepper or chili flakes to cut richness. Acid and trigeminal compensation operates across low-capsaicin fried noodles, peaking in 0 ppm and maximum-fat products.
4. **Intermediate heat demand in direct comparisons (n = 127):** Among comments directly contrasting Jin Mild and Jin Spicy, **18.9% (24/127)** expressed demand for mixing both packets half-and-half or welcomed Jin Ramen Mildly Spicy. Stated preferences split narrowly between Spicy (11.0%, 14/127) and Mild (8.7%, 11/127), and criticisms of Jin Mild framed the shortfall primarily as insufficient kick.

---

## 5. General Discussion

Taken together, the evidence connects Korean spicy ramyeon preference and Jin Ramen Mild's mixed reception across four causal links. First, Korean heat comfort arises from repeated lifelong exposure (Nolden et al., 2023; Siebert et al., 2022), benign masochism (Rozin et al., 2013), and the cultural schema of red-broth ramyeonization (Han, 2010). Second, deep-fried instant noodles carry 15–18 g of palm oil per pack, and spicy lines use 3.4–6.6 ppm capsaicinoids to raise viscosity thresholds (Lyu et al., 2021) and drive salivary rinsing (Kono et al., 2017; Yang et al., 2020). Third, Jin Ramen Mild pairs red-brown visual cues (Shermer & Levitan, 2014; Spence, 2015) with 1.32 ppm capsaicinoids and a 25.00 g/kSHU LPR, combining weak trigeminal clearance with crossmodal contrast. Fourth, doubling serving size to two packs doubles saturated fat to 16.0 g (106.7% DV) while holding masking concentration fixed, surfacing late-meal oiliness.

Korean consumers remain heterogeneous. For the 34.2% spicy-sensitive cluster identified by Chon and Kim (2025), 1.32 ppm heat and beef-soy umami hit Just-About-Right comfort, especially in single-pack meals or alongside aged kimchi and black pepper. That structural split between ST and SS cohorts explains how Jin Ramen Mild sustains both recurring critiques of flatness/oiliness and a loyal online fanbase.

---

## 6. Limitations and Future Research

This analysis integrates 23 peer-reviewed papers, published HPLC values, nutrition labels, and observational social discourse, leaving three experimental steps for food industry R&D centers and university sensory labs:

1. **Controlled 2×2×2 blind sensory experiment:** Future panels ($N \ge 120$, pre-clustered into ST and SS segments following Chon & Kim, 2025) should test a **2 (visual cue: opaque vessel/blindfolded vs. visible red broth) × 2 (noodle lipid: fried 16 g vs. air-dried 3.6 g) × 2 (capsaicin concentration: ~1.3 ppm vs. ~3.8 ppm)** crossover design holding redness ($a^*$), salinity, and temperature constant. Measuring perceived oiliness, expectancy disconfirmation, and overall liking will isolate main effects and three-way interactions.
2. **Dynamic 1-pack to 2-pack Time-Intensity and TDS tracking:** The concentration-invariant masking paradox warrants Home-Use Testing (HUT), a protocol recommended for complex ramyeon (Yoon et al., 2023), recording Time-Intensity oiliness and Temporal Dominance of Sensations at 1/3, 2/3, 1.0, 1.5, and 2.0 packs to pinpoint the exact fatigue divergence point.
3. **Post-2024 HPLC re-assay and e-commerce review cross-validation:** CAPKO values predate Ottogi's September 2024 renewal and May 2025 Mildly Spicy launch, so fresh aqueous-versus-lipid-phase HPLC assays on cooked broths are needed. Because YouTube comments reflect strong viewer self-selection, stratified sampling of verified e-commerce purchase reviews should cross-check these proportions.

---

## References

- Cardello, A. V., & Sawyer, F. M. (1992). Effects of disconfirmed consumer expectations on food acceptability. *Journal of Sensory Studies*, *7*(4), 253–277. https://doi.org/10.1111/j.1745-459x.1992.tb00194.x
- Cho, H., & Kwon, Y. (2020). Development of a database of capsaicinoid contents in foods commonly consumed in Korea. *Food Science & Nutrition*, *8*(8), 4611–4624. https://doi.org/10.1002/fsn3.1785
- Chon, S. Y., & Kim, M. K. (2025). Spicy or not? Exploring kimchi's spiciness perception across spicy food tolerant and sensitive groups. *Journal of Food Science*, *90*(6), e70331. https://doi.org/10.1111/1750-3841.70331
- Gaiser, J., & Hayes, J. E. (2024). Fat, protein, and temperature each contribute to reductions in capsaicin oral burn. *Journal of Food Science*, *89*(8), 5091–5100. https://doi.org/10.1111/1750-3841.17221
- Han, K.-K. (2010). Noodle odyssey: East Asia and beyond. *Korea Journal*, *50*(1), 60–84. https://doi.org/10.25024/kj.2010.50.1.60
- Kim, A. Y., Ha, J. G., Choi, H., & Moon, H. (2018). Automated text analysis based on skip-gram model for food evaluation in predicting consumer acceptance. *Computational Intelligence and Neuroscience*, *2018*, 1–12. https://doi.org/10.1155/2018/9293437
- Kono, Y., Kubota, A., Taira, M., Katsuyama, N., & Sugimoto, K. (2017). Effects of oral stimulation with capsaicin on salivary secretion and neural activities in the autonomic system and the brain. *Journal of Dental Sciences*, *13*(2), 116–123. https://doi.org/10.1016/j.jds.2017.08.007
- Lyu, C., Schijvens, D., Hayes, J. E., & Stieger, M. (2021). Capsaicin burn increases thickness discrimination thresholds independently of chronic chili intake. *Food Research International*, *149*, 110702. https://doi.org/10.1016/j.foodres.2021.110702
- Lyu, C., Hendriks, A., Geary, L. N., Forde, C. G., & Stieger, M. (2022). Getting hot: Effect of chili pepper addition on sensory perception of liquid and solid foods. *Journal of Food Science*, *88*(S1), 158–171. https://doi.org/10.1111/1750-3841.16425
- Lyu, C., Vonk, M., Hayes, J. E., Chen, J., Forde, C. G., & Stieger, M. (2023). The heat is on: Consumers modify their oral processing behavior when eating spicy foods. *Current Research in Food Science*, *7*, 100597. https://doi.org/10.1016/j.crfs.2023.100597
- Nolden, A. A., Lenart, G., Spielman, A. I., & Hayes, J. E. (2023). Inducible desensitization to capsaicin with repeated low-dose exposure in human volunteers. *Physiology & Behavior*, *275*, 114447. https://doi.org/10.1016/j.physbeh.2023.114447
- Okamoto, N., Okumura, M., Tadokoro, O., Sogawa, N., Tomida, M., & Kondo, E. (2018). Effect of single-nucleotide polymorphisms in TRPV1 on burning pain and capsaicin sensitivity in Japanese adults. *Molecular Pain*, *14*, 1744806918804439. https://doi.org/10.1177/1744806918804439
- Piqueras-Fiszman, B., & Spence, C. (2014). Sensory expectations based on product-extrinsic food cues: An interdisciplinary review of the empirical evidence and theoretical accounts. *Food Quality and Preference*, *40*(Part A), 165–179. https://doi.org/10.1016/j.foodqual.2014.09.013
- Rozin, P. N., Guillot, L., Fincher, K. M., Rozin, A., & Tsukayama, E. (2013). Glad to be sad, and other examples of benign masochism. *Judgment and Decision Making*, *8*(4), 439–447. https://doi.org/10.1017/s1930297500005295
- Shermer, D. Z., & Levitan, C. (2014). Red hot: The crossmodal effect of color intensity on perceived piquancy. *Multisensory Research*, *27*(3–4), 207–223. https://doi.org/10.1163/22134808-00002457
- Siebert, E., Lee, S. Y., & Prescott, M. P. (2022). Chili pepper preference development and its impact on dietary intake: A narrative review. *Frontiers in Nutrition*, *9*, 1039207. https://doi.org/10.3389/fnut.2022.1039207
- Spence, C. (2015). On the psychological impact of food colour. *Flavour*, *4*(1), 21. https://doi.org/10.1186/s13411-015-0031-3
- Spence, C. (2018). Crossmodal contributions to the perception of piquancy/spiciness. *Journal of Sensory Studies*, *34*(1), e12476. https://doi.org/10.1111/joss.12476
- Törnwall, O., Silventoinen, K., Kaprio, J. A., & Tuorila, H. (2012). Why do some like it hot? Genetic and environmental contributions to the pleasantness of oral pungency. *Physiology & Behavior*, *107*(3), 381–389. https://doi.org/10.1016/j.physbeh.2012.09.010
- Uçuk, C., & Spence, C. (2026). Spicy personality: On the relationship between personality traits and the preference for spicy foods. *Foods*, *15*(3), 559. https://doi.org/10.3390/foods15030559
- Xiao, K., Chung, S. J., Wong, R., Lee, B., Kim, H., & Zhu, B. (2025). Effect of familiarity, brand loyalty and food neophobicity on food acceptance: A case study of instant noodles with consumers in Seoul, Beijing, and Shanghai. *Current Research in Food Science*, *10*, 101026. https://doi.org/10.1016/j.crfs.2025.101026
- Yang, N., Galves, C., Racioni Goncalves, A. C., Chen, J., & Fisk, I. D. (2020). Impact of capsaicin on aroma release: In vitro and in vivo analysis. *Food Research International*, *133*, 109197. https://doi.org/10.1016/j.foodres.2020.109197
- Yoon, J.-Y., Kwak, H. S., Kim, M.-R., & Chung, S.-J. (2023). Effects of test location and sample number on the liking ratings of almond beverage and vegan ramen products. *Foods*, *12*(3), 632. https://doi.org/10.3390/foods12030632
