# Session Export — Random Forest Benchmark

**Date:** 2026-11-09
**Project:** ARCHY-votice-figurines
**Data:** `data/m_othering_14_04_2025.xlsx`
**Method:** random forest (randomForest, ntree = 500), region prediction from iconographic/typological features

---

## 1. Prompt

> **Research question:** Can a supervised classifier predict a figurine's region of origin from iconographic/typological features alone, and do misclassifications cluster at known contact zones — indicating hybrid identity practices from population movement/intermarriage rather than stable cultural boundaries?
>
> **Question:** What would be a good benchmark for this using random forest on `votive_Figurines`?

The benchmark has two halves, because the research question has two claims:

- **Claim A (predictability):** region is learnable from iconography → needs *baselines* + a *permutation null* under a leakage-free validation protocol.
- **Claim B (contact zones):** errors cluster where regions touch → needs a *geographic null* for the error pattern.

---

## 2. Data reconnaissance

928 rows × 43 columns. Variables relevant to the question:

| Variable | NA % | Levels / notes |
|---|---:|---|
| Historical region (target) | 0% | 8 regions |
| Adults' Position | 3% | 5 |
| Subadults' Position | 3% | 26 (multi-state, `+`/`;` separated) |
| Signs of Care toward the Subadults? | 10% | y/n |
| Eye Contact among Adults/Subadults? | 14% | y/n |
| Body Contact between Adults/Subadults? | 5% | y/n |
| Subadult Clothes | 12% | 16 (multi-state) |
| Breastfeeding? | 0% | y/n |
| Typology (Pedrucci 2021; 2022) | 0% | 7 (KP, KT, KPM, DKP, KTM, DKT, Group) |
| Settlement | 8% | 78 settlements (71 in analysis set) |
| Latitude / Longitude | 8% | for the contact-zone test only |
| Min./Max. Year (BCE) | 11% | confound check only |

### Analysis set

Complete cases on the 7 iconographic variables + Typology + Settlement + coordinates: **633 rows, 7 regions** (Magna Graecia drops out entirely — its 7 complete iconographic cases all lack settlement and/or coordinates; consistent with the network benchmark's advice to drop it).

| Region | rows | (full data) |
|---|---:|---:|
| Campania | 228 | 325 |
| Etruria | 110 | 174 |
| Latium | 107 | 159 |
| Sicilia | 89 | 132 |
| Apulia | 42 | 56 |
| Lucania | 41 | 53 |
| Bruttium | 16 | 20 |

**Constraints identified (these drive the whole benchmark design):**

1. **Extreme imbalance** — Campania 36% of rows; majority-class baseline already gives accuracy 0.360. Raw accuracy is nearly meaningless → **balanced accuracy is the primary metric** (chance = 1/7 = 0.143).
2. **Massive duplication** — only **145 unique iconographic profiles** among 633 rows; **488 rows (77%) duplicate another row's profile**; 43 of 145 profiles occur in >1 region.
3. **Nesting** — 71 settlements, median 2 rows each, but **Capua alone = 179 rows (28%)**. Rows are not independent; each settlement maps to exactly one region (checked: 0 settlements span regions).
4. **Feature space** — multi-hot expansion of positions/clothes: 44 raw atomic states → **32 retained** (≥1% frequency, non-constant) with Typology, 28 without.

---

## 3. Benchmark recommendation

### Primary protocol: settlement-grouped 5-fold CV + settlement-level label-permutation null

Three ingredients, all needed:

| Ingredient | Choice | Why |
|---|---|---|
| Validation | **5-fold CV grouped by Settlement** (all rows of a settlement in one fold) | rows within a settlement are the same community's assemblage; row-level CV leaks Capua 179× |
| Metric | **balanced accuracy** (mean per-class recall), macro-F1 secondary | majority baseline = 0.143 bal; raw accuracy flatters Campania |
| Null | **permute region labels across settlements, 199×**, retrain + re-evaluate on the *same* folds | preserves class totals, settlement sizes, and nesting; breaks only the iconography↔region link |

This mirrors the network benchmark's lesson: the flattering null (row shuffle) and the defensible null (settlement shuffle) differ several-fold in z — here 5× on balanced accuracy (+37.3 vs +7.3) and 10× on accuracy (+29.3 vs +2.9).

### Baselines (n = 633, 7 classes)

| Baseline | accuracy | balanced acc. | macro-F1 |
|---|---:|---:|---:|
| Chance | 0.143 | 0.143 | — |
| Majority class (always Campania) | **0.360** | **0.143** | 0.076 |
| Stratified-random (mean of 999 draws) | 0.217 | 0.142 | 0.142 |
| *stratified-random 97.5% quantile* | 0.250 | 0.172 | 0.171 |

### Protocol comparison (random forest, 5-fold CV, ntree = 500)

| Protocol | accuracy | balanced acc. | macro-F1 | reading |
|---|---:|---:|---:|---|
| **P1** row-stratified (flattering) | 0.678 | 0.467 | 0.484 | duplicates + settlements split across folds |
| **P2** settlement-grouped (**primary**) | 0.431 | 0.302 | 0.295 | defensible |
| **P3** profile-grouped (all identical profiles in one fold) | 0.483 | 0.285 | 0.279 | duplicate leakage removed |
| P2 + class-weighted RF | 0.423 | 0.438 | 0.385 | trades accuracy for minority recall |
| P2, mtry = 32 (all features) | 0.442 | 0.352 | 0.346 | mtry sensitivity |
| P2, mtry = 2 | 0.253 | 0.143 | 0.134 | collapses to chance — fix mtry a priori |
| Deduplicated (212 unique profile×region rows), profile-grouped | 0.335 | 0.257 | 0.254 | what's left after repetition is removed |
| *Iconographic-only features (no Typology):* P1 / P2 / P3 | 0.676 / 0.378 / 0.482 | 0.481 / 0.261 / 0.289 | 0.504 / 0.254 / 0.286 | Typology adds ~0.04 bal under P2, none under P1 |

**Reading:** naive row-CV overstates accuracy by **+24.7 points** (0.678 → 0.431) purely from duplicate/settlement leakage. Deduplication costs another 10 points.

### What the forest uses (descriptive, full-data fit)

Top permutation importances (MeanDecreaseAccuracy, full-data model — in-sample, so read as description, not effect sizes):

| rank | feature | rank | feature |
|---:|---|---:|---|
| 1 | subadult position: *kept in the arms, frontal* | 7 | typology: KPM |
| 2 | subadult position: *lying in the arms, touching the knee* | 8 | signs of care: yes |
| 3 | adult position: *enthroned* | 9 | clothes: *enveloped in a mantle* |
| 4 | clothes: *naked* | 10 | adult position: *seated* |
| 5 | subadult position: *kept in the arms* | 11 | subadult position: *reaching for the other breast* |
| 6 | subadult position: *seated on the knees* | 12 | signs of care: no |

Subadult position and dress dominate; Typology (Pedrucci) contributes but is not the driver. No geographic/context variable is in the feature set by construction (iconographic + typological only).

### Permutation nulls (199 runs each, ntree = 500)

| Null model | metric | observed | null mean ± SD | 95% null interval | z | p |
|---|---|---:|---:|---|---:|---:|
| A) **Row-level label shuffle** (evaluated on P1 folds — flattering) | accuracy | 0.678 | 0.328 ± 0.012 | 0.303–0.349 | **+29.3** | 0.005 |
| | bal. accuracy | 0.467 | 0.142 ± 0.009 | 0.127–0.160 | **+37.3** | 0.005 |
| B) **Settlement-level label shuffle** (evaluated on P2 folds — **recommended**) | accuracy | 0.431 | 0.160 ± 0.093 | 0.039–0.378 | **+2.9** | 0.015 |
| | bal. accuracy | 0.302 | 0.075 ± 0.031 | 0.027–0.142 | **+7.3** | 0.005 |
| | macro-F1 | 0.295 | 0.070 ± 0.029 | 0.026–0.131 | **+7.9** | 0.005 |
| B′) *sensitivity: Null B re-run with mtry = 32 on both sides* | accuracy | 0.442 | 0.153 ± 0.067 | 0.060–0.306 | **+4.3** | 0.005 |
| | bal. accuracy | 0.352 | 0.088 ± 0.030 | 0.044–0.146 | **+9.0** | 0.005 |
| | macro-F1 | 0.346 | 0.086 ± 0.029 | 0.042–0.149 | **+8.9** | 0.005 |

**Verdict on Claim A:** region *is* predictable from iconographic/typological features above the settlement-shuffle null (bal. accuracy 0.302 vs 0.075 ± 0.031, z = +7.3, p = 0.005; accuracy 0.431 clears the entire null range, p = 0.015), and the conclusion holds when the null is re-run with the same `mtry = 32` (z = +9.0, p = 0.005). But the effect is **modest in practical terms**: +7 accuracy points and +16 balanced-accuracy points over the majority baseline, and it shrinks to bal. 0.257 once duplicated profiles are collapsed. Most of the raw signal is *repetition within settlements*, not region-wide stylistic rules.

### Non-iconographic confound check

Could the "region signal" just be chronology or assemblage size in disguise? Same analysis set, same settlement-grouped folds, same settlement-shuffle null:

| Features (P2 protocol) | accuracy | balanced acc. | macro-F1 |
|---|---:|---:|---:|
| Dates only (Min/Max Year BCE; 108 NAs median-imputed) | 0.216 | 0.145 | 0.133 |
| Assemblage size only (Number of Items) | 0.079 | 0.034 | 0.026 |
| Dates + items | 0.223 | 0.148 | 0.136 |
| *settlement-shuffle null for dates+items (199×)* | 0.155 ± 0.108 | 0.067 ± 0.033 | 0.060 ± 0.029 |
| *iconographic+typology model (P2, for comparison)* | **0.431** | **0.302** | **0.295** |

**Reading:** dates + assemblage size sit at chance on balanced accuracy (0.148 vs 1/7 = 0.143) and do **not** clear their accuracy null (z = +0.7, p = 0.23). Regions overlap in date ranges and in find intensity, so neither predicts region here — the forest's balanced accuracy of 0.302 is genuinely carried by iconographic/typological content, not by period or publication practice. (The small z's on the dates model's balanced accuracy/macro-F1 are an artifact of the settlement-shuffle null collapsing to majority-class predictions — its null bal of 0.067 sits *below* chance; judge such models against the chance line first, the null second.)

---

## 4. Contact-zone benchmark (Claim B)

### Operationalisation

"Contact zone" is defined **from the data**, not asserted: for every settlement, the *border score* = distance to the nearest settlement of a *different* region (haversine). Region-pair distance = minimum settlement-to-settlement distance between the two regions. (To use pre-registered historical zones instead, substitute a fixed adjacency list — the close pairs below — the tests are unchanged.)

Region-pair minimum distances (km): Etruria–Latium 16, Campania–Lucania 25, Apulia–Lucania 36, Campania–Apulia 61, Bruttium–Sicilia 67, Bruttium–Lucania 75, Campania–Latium 78, Apulia–Bruttium 113, Campania–Etruria 139, Campania–Sicilia 240, …

### Test 1 — are misclassified figurines found nearer region borders?

Border score: errors 81.8 km vs correct 71.9 km (medians 92.5 vs 63.8).

| Test | statistic | null | z | p |
|---|---:|---:|---:|---:|
| Row-level, within-region permutation of error flags (B = 999) | diff **+9.9 km** | +4.6 ± 2.2 km | **+2.5** | 0.012 (2-sided) — **wrong direction** |
| Settlement-level Spearman(border, error rate) | ρ = +0.183 | +0.151 ± 0.069 | +0.5 | 0.679 (ns) |

Error rate by settlement border quartile: Q1 (16–51 km from border) **0.46** → Q4 (104–280 km) **0.71** — errors concentrate in *interior* settlements, the opposite of the contact-zone prediction.

### Test 2 — does confusion mass fall on nearby region pairs?

Across the 21 region pairs (exact permutation over all 7! = 5,040 region relabelings):

| Statistic | observed | exact p (one-sided) |
|---|---:|---:|
| Spearman(confusion mass, min settlement distance) | −0.220 | 0.186 |
| Spearman(confusion mass, centroid distance) | −0.177 | 0.271 |

Direction is right (nearby regions confuse more) but not significant with only 21 pairs.

### Test 3 — is more confusion mass on *neighbouring* pairs than chance?

| Threshold | observed share | null mean ± SD | z | p |
|---:|---:|---:|---:|---:|
| ≤ 25 km | **0.261** | 0.095 ± 0.079 | +2.1 | **0.038** |
| ≤ 50 km | 0.264 | 0.143 ± 0.097 | +1.2 | 0.138 |
| ≤ 75 km | 0.389 | 0.238 ± 0.100 | +1.5 | 0.105 |
| ≤ 100 km | 0.464 | 0.333 ± 0.124 | +1.1 | 0.164 |
| confusion-weighted mean distance | 85 km | 111 ± 25 km | −1.1 | 0.149 |

Sensitivities: P1 (leaky) predictions give p = 0.087 at 50 km; **class-weighted RF** gives p = **0.013** at 50 km (0.340 vs 0.143). So the neighbour-enrichment signal exists but is threshold- and model-dependent.

### Where the errors actually go (P2 confusion, 360 errors)

| confusion pair | n | min distance (km) |
|---|---:|---:|
| Campania ↔ Sicilia | **90** | **240** |
| Campania ↔ Lucania | 54 | 25 |
| Apulia ↔ Campania | 43 | 61 |
| Etruria ↔ Latium | 40 | 16 |
| Campania ↔ Etruria | 37 | 139 |
| Campania ↔ Latium | 27 | 78 |
| Etruria ↔ Sicilia | 14 | 442 |

Per-region error rate (P2): Bruttium 1.00, Lucania 1.00, Apulia 0.90, Sicilia 0.63, Campania 0.52, Etruria 0.50, Latium 0.34.

**Reading of Claim B:** mixed, and mostly *against* a simple contact-zone story.

- The single largest confusion (25% of all error mass) is **Campania ↔ Sicilia — 240 km apart, no shared border**. Etruria ↔ Sicilia (442 km) reinforces this. Misclassification follows *shared colonial-Greek iconographic repertoire* across the sea, not territorial adjacency.
- Genuine adjacency effects are present but secondary: Campania ↔ Lucania (25 km), Etruria ↔ Latium (16 km) are the next-largest pairs, and confusion mass on ≤25 km pairs exceeds the geographic null (p = 0.038; p = 0.013 with class weighting).
- Border-proximity of errors is *negative*: figurines from interior settlements are *more* often misclassified (row-level p = 0.012, wrong direction — but likely anti-conservative given 77% duplicate rows; the duplicate-safe settlement-level version is ns, z = +0.5).

So errors do not cluster at contact zones in a way that would support hybrid-border populations as the dominant source of ambiguity; they cluster where a **supra-regional colonial style** is shared. A defensible phrasing for the write-up: *predictability is real but modest, and residual confusion reflects long-distance cultural connectivity rather than border intermixture.*

---

## 5. Practical guardrails

- **Fix the validation protocol before looking.** Row-level CV (0.678) vs settlement-grouped (0.431) is a 25-point swing; only the latter is defensible. Report both, argue from P2.
- **Primary metric = balanced accuracy.** Chance/majority = 0.143 with 7 classes. Raw accuracy alone makes a Campania-only classifier look competent (0.360).
- **Fix `mtry` a priori** (primary results use the randomForest default `mtry = floor(sqrt(p))` = 5). mtry = 2 collapses to chance (bal 0.143); mtry = 32 reaches 0.352. Never quote a tuned test score against an untuned null — if you tune, re-run the null with the same setting (row B′ above does exactly this; the conclusion is unchanged).
- **Report the null distribution, not just p** — settlement-shuffle accuracy spans 0.04–0.38; z and the interval tell the reader more than p = 0.015.
- **State the NA policy.** Complete-case costs 295/928 rows (32%) and may encode publication practice rather than iconography. Alternative: code NA as an explicit "not recorded" state and re-run as sensitivity.
- **Magna Graecia is unmodellable** (0 complete cases with settlement/coordinates) — say so; do not merge it silently.
- **Capua (28% of the analysis set)** dominates P2's test fold sizes; consider a leave-Capua-out sensitivity pass.
- **Rows ≠ objects.** `Number of Items` (Campania 325 rows = 893 items; Etruria 174 rows = 1,209 items) — run an items-weighted sensitivity pass before making any claim about "how regional" a style is.
- **Typology is a mild leakage risk**: it is an external scholarly classification (Pedrucci), not an observed motif. The iconographic-only variant (P2 bal 0.261) is the stricter reading of "iconographic features alone".
- **Bruttium (n = 16) and Lucania (n = 41) are never correctly classified under P2** — per-region recall for these is 0; either use class weighting or restrict inference to the 4–5 adequately recalled regions.

---

## 6. Scripts

Saved from this session (all under `C:\Users\Arian\AppData\Local\Temp\opencode\`):

| File | Purpose |
|---|---|
| `rf_recon.R` | data reconnaissance (NA, levels, duplicates, nesting, region pairs) |
| `rf_benchmark_main.R` | features, baselines, protocols P1/P2/P3, confusion matrices, importance; saves `oof.rds` |
| `rf_summary.R` | corrected metric table (macro-F1 fix), mtry sensitivity, duplicate structure |
| `rf_null.R` | permutation nulls: `row` (Null A) and `settlement` (Null B), 199× |
| `rf_null_mtry32.R` | settlement-shuffle null at mtry = 32 (sensitivity; saved as `null_mtry32_settlement.rds`) |
| `rf_contact_zone.R` | border scores, 3 contact-zone tests, confusion-pair distances |
| `rf_dates_baseline.R` | non-iconographic baseline (dates, assemblage size) + its settlement null |
| `oof.rds`, `null_row.rds`, `null_settlement.rds`, `null_mtry32_settlement.rds`, `contact_zone.rds`, `null_dates.rds` | cached results |

Core of the primary benchmark (`rf_benchmark_main.R`):

```r
# analysis set: complete cases on 7 iconographic vars + Typology + Settlement + coords
dA <- d |> select(all_of(c(ico7, typv)), Settlement, Latitude, Longitude) |> drop_na()  # n = 633
y  <- factor(dA$`Historical region`)                                                    # 7 classes

# multi-hot iconographic states, drop <1% and constant states
X2 <- build_X(dA, include_typ = TRUE)   # 32 features

# P2: 5 folds grouped by settlement (largest groups first, greedy size balance)
folds <- group_folds(dA$Settlement, k = 5)

cv_run <- function(X, y, folds) {
  pred <- character(length(y))
  for (k in sort(unique(folds))) {
    te <- folds == k
    fit <- randomForest(X[!te, ], factor(as.character(y[!te])), ntree = 500)
    pred[te] <- as.character(predict(fit, X[te, ]))
  }
  pred
}
metrics <- function(pred, truth) { # accuracy, balanced accuracy, macro-F1
  cls <- sort(unique(truth))
  rec <- sapply(cls, function(cl) mean(pred[truth == cl] == cl))
  f1  <- sapply(cls, function(cl) { # guard 0/0 when a class is never predicted
    tp <- sum(pred == cl & truth == cl); fp <- sum(pred == cl & truth != cl)
    fn <- sum(pred != cl & truth == cl)
    if (tp + fp == 0 || tp + fn == 0) return(0)
    p <- tp/(tp + fp); r <- tp/(tp + fn); if (p + r == 0) return(0) else 2*p*r/(p+r)
  })
  c(acc = mean(pred == truth), bal = mean(rec), macroF1 = mean(f1))
}

# Null B (defensible): permute region labels ACROSS SETTLEMENTS, keep folds fixed
settlement <- dA$Settlement
sreg <- tapply(as.character(y), settlement, function(x) x[1])   # one region per settlement
null <- replicate(199, {
  ps <- sample(sreg); names(ps) <- names(sreg)
  yp <- unname(ps[settlement])
  metrics(cv_run(X2, yp, folds), yp)
})
```

Contact-zone core (`rf_contact_zone.R`):

```r
# border score: distance from each settlement to the nearest settlement of another region
hav <- function(la1, lo1, la2, lo2) {
  r <- pi/180
  a <- 0.5 - cos((la2-la1)*r)/2 + cos(la1*r)*cos(la2*r)*(1-cos((lo2-lo1)*r))/2
  2*6371*asin(pmin(1, sqrt(a)))
}
border[i] <- min(Dm[i, st$reg != st$reg[i]])

# Test 1: shuffle error flags WITHIN each region (preserves per-class error rates)
# Test 2: Spearman(confusion mass, region-pair distance), exact over all 7! relabelings
# Test 3: share of confusion mass on pairs <= T km, exact over all 7! relabelings
```

---

## 7. Open next steps

- Fold this benchmark section (code + tables) into `Tutorial.qmd` / `README.qmd`
- Items-weighted sensitivity pass (rows ≠ objects) and leave-Capua-out pass
- Decide the NA policy (complete-case vs explicit "not recorded" state)
- Pre-register a historical contact-zone adjacency list and re-run Tests 2–3 against it
