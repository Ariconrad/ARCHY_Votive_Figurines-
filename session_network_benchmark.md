# Session Export — Network Analysis Benchmark

**Date:** 2026-11-02
**Project:** ARCHY-votice-figurines
**Data:** `data/m_othering_14_04_2025.xlsx`

---

## 1. Prompt

> **Research question:** Can hybrid iconographic types reveal zones of migrant/colonial entanglement and emergent "creolized" identities?
>
> **Hypothesis:** The terracotta votive figurines differ by historical region in the positions and clothes of the subadult, as well the signs of care towards the subadult and the contact with the subadult from the adult.
>
> **Question:** What would be a good benchmark for my data using network analysis on `data/m_othering_14_04_2025.xlsx`?

---

## 2. Data reconnaissance

928 rows × 43 columns. Key variables for the hypothesis:

| Variable | NA count | NA % | Distinct levels |
|---|---:|---:|---:|
| Historical region | 0 | 0% | 8 |
| Settlement | 76 | 8% | 78 |
| Adults' Position | 31 | 3% | 5 |
| Subadults' Position | 31 | 3% | 26 |
| Signs of Care toward the Subadults? | 93 | 10% | 2 |
| Eye Contact among Adults/Subadults? | 131 | 14% | 2 |
| Body Contact between Adults and Subadults? | 51 | 5% | 2 |
| Subadult Clothes | 111 | 12% | 16 |
| Breastfeeding? | 0 | 0% | 2 |
| Adults' Gender | 0 | 0% | 3 |
| Biological Sex of the Subadult | 837 | 90% | 6 |

### Regional distribution (rows / items / settlements)

| Historical region | rows | items | settlements |
|---|---:|---:|---:|
| Campania | 325 | 893 | 18 |
| Etruria | 174 | 1209 | 11 |
| Latium | 159 | 286 | 10 |
| Sicilia | 132 | 145 | 19 |
| Apulia | 56 | 60 | 9 |
| Lucania | 53 | 102 | 10 |
| Bruttium | 20 | 21 | 5 |
| Magna Graecia | 9 | 9 | 1 |

**Constraints identified:**

- Complete cases on the 7 hypothesis variables: **703 / 928 (76%)**
- Extreme regional imbalance: Campania 248 vs Magna Graecia 7 (complete cases)
- **561 of 703 rows are exact duplicates of another row's iconographic profile — only 142 unique profiles**
- Rows per settlement: median 2, **max 179** → rows are not independent observations
- 38 raw atomic iconographic states → 28 retained after dropping states present in <1% of rows

---

## 3. Benchmark recommendation

### Primary: settlement-stratified permutation null

**Permute `Historical region` labels at the settlement level, 999×, holding the network fixed.**

This preserves the three things that would otherwise fake structure:

1. the extreme regional imbalance (Campania's 35% share stays 35%)
2. the marginal frequency of every iconographic state
3. the nesting — all rows from one settlement travel together

**Result (Jaccard ≥ 0.5 similarity graph, 703 nodes / 61,720 edges, observed assortability = +0.082):**

| Null model | null mean ± SD | z | p |
|---|---|---:|---:|
| A) Row-level label shuffle | −0.0018 ± 0.0016 | **+50.7** | 0.001 |
| B) **Settlement-level shuffle (recommended)** | +0.0371 ± 0.0135 | **+3.3** | 0.002 |

The benchmark choice changes the z-score by **15×**. Model A is flattering and wrong; Model B is the defensible one.

### Secondary: configuration-model degree-preserving rewiring (199×)

For graph-level statistics only:

| Statistic | observed | null ± SD |
|---|---:|---:|
| transitivity | 0.7323 | 0.2737 ± 0.0006 |
| modularity | 0.4442 | 0.0565 ± 0.0013 |

⚠️ The null SD collapses to ~0.0006 because of duplicate profiles, so report the **effect size**, not the absurd z.

### Observed statistics vs. permutation null (row-level, 999×)

| Statistic | observed | null ± SD | z | p |
|---|---:|---:|---:|---:|
| assortability | +0.0780 | −0.0017 ± 0.0016 | +50.0 | 0.001 |
| Q(region) | +0.0603 | −0.0013 ± 0.0012 | +49.3 | 0.001 |
| NMI(Louvain, region) | 0.1220 | 0.0105 ± 0.0031 | +35.9 | 0.001 |

---

## 4. Two robustness benchmarks

### Threshold sensitivity

The signal is not stable across similarity cutoffs:

| Jaccard ≥ | edges | density | giant % | assortability | z (perm) |
|---:|---:|---:|---:|---:|---:|
| 0.30 | 121,526 | 0.493 | 100% | 0.027 | 29.2 |
| 0.40 | 115,035 | 0.466 | 100% | 0.028 | 32.5 |
| 0.50 | 61,720 | 0.250 | 100% | 0.078 | 53.7 |
| 0.60 | 27,542 | 0.112 | 100% | 0.192 | 76.6 |
| 0.70 | 26,017 | 0.105 | 100% | 0.199 | 79.8 |
| 0.80 | 8,336 | 0.034 | 17% | 0.494 | 115.7 |
| 0.90 | 8,012 | 0.032 | 10% | 0.518 | 112.2 |
| 1.00 | 8,012 | 0.032 | 10% | 0.518 | 105.4 |

### Deduplication check (222 unique profile × region nodes)

| | t=0.50 | t=0.70 | t=1.00 |
|---|---:|---:|---:|
| row-level assortability | +0.078 | +0.199 | +0.518 |
| **deduplicated** | **+0.015** | **+0.023** | **−0.183** |

**Interpretation:** at row level, identical profiles look strongly region-concentrated (0.518). At type level, the *same* iconographic types recur **across** regions (−0.183). Repeated-within-region instances inflate apparent regional differentiation, while unique hybrid types cross boundaries — directly relevant to the entanglement/creolization research question, and cutting against a strong version of the hypothesis.

**Effect size:** same-region mean Jaccard = 0.417 vs cross-region = 0.347, **ratio only 1.20**. Small effect, even when significant.

---

## 5. Practical guardrails

- **Drop or merge Magna Graecia** (n=7; 0 once settlement is required) — too small to benchmark.
- **Run a `Number of Items`-weighted sensitivity pass**: Campania 325 rows = 893 items, Etruria 174 rows = **1,209 items**. Rows ≠ objects.
- **Report the null distribution, not just p** — with n≈700, anything reaches p<0.001.
- **State the NA policy**: complete-case costs 24–32% of rows and may encode publication practice rather than iconography. Alternative: code NA as an explicit "not recorded" state.
- Restrict inference to the 6–7 adequately sampled regions; treat the rest as qualitative.

---

## 6. Scripts

Saved from this session:

- `C:\Users\Arian\AppData\Local\Temp\opencode\benchmark_network.R` — main benchmark (threshold sensitivity, permutation null, rewiring null, deduplication check)
- `C:\Users\Arian\AppData\Local\Temp\opencode\benchmark_settlement.R` — settlement-level permutation null

### `benchmark_network.R`

```r
suppressMessages({
  library(readxl); library(dplyr); library(tidyr); library(tibble); library(igraph)
})
set.seed(459)

d <- read_excel("C:/Users/Arian/Downloads/ARCHY-votice-figurines/data/m_othering_14_04_2025.xlsx")

core <- c("Historical region", "Adults' Position", "Subadults' Position",
          "Signs of Care toward the Subadults?", "Eye Contact among Adults/Subadults?",
          "Body Contact between Adults and Subadults?", "Subadult Clothes", "Breastfeeding?")
d1 <- d |> select(all_of(core)) |> drop_na()
n <- nrow(d1)
cat("Complete cases:", n, "of", nrow(d), "\n")
print(sort(table(d1$`Historical region`), decreasing = TRUE))

tok <- function(x) {
  v <- unlist(strsplit(tolower(x), "\\s*\\+\\s*|\\s*;\\s*"))
  v <- trimws(gsub("\\s+", " ", v))
  v[nzchar(v)]
}
atomic <- function(v) lapply(v, tok)

parts <- list(
  adult_pos = atomic(d1$`Adults' Position`),
  sub_pos   = atomic(d1$`Subadults' Position`),
  care      = as.list(ifelse(d1$`Signs of Care toward the Subadults?` == "y", "care_yes", "care_no")),
  eye       = as.list(ifelse(d1$`Eye Contact among Adults/Subadults?` == "y", "eye_yes", "eye_no")),
  body      = as.list(ifelse(d1$`Body Contact between Adults and Subadults?` == "y", "body_yes", "body_no")),
  clothes   = atomic(d1$`Subadult Clothes`),
  breast    = as.list(ifelse(d1$`Breastfeeding?` == "y", "breast_yes", "breast_no"))
)

states <- unlist(lapply(names(parts), function(nm) {
  paste0(nm, "::", unique(unlist(parts[[nm]])))
}))
M <- matrix(0L, n, length(states))
for (nm in names(parts)) {
  idx <- which(startsWith(states, paste0(nm, "::")))
  base <- sub(paste0("^", nm, "::"), "", states[idx])
  for (i in seq_len(n)) {
    hit <- match(intersect(parts[[nm]][[i]], base), base)
    if (length(hit) && !all(is.na(hit))) M[i, idx[hit[!is.na(hit)]]] <- 1L
  }
}
colnames(M) <- states

freq <- colSums(M)
keep <- freq >= ceiling(0.01 * n)
cat("\nAtomic states:", ncol(M), "-> retained:", sum(keep),
    "| dropped as rare:", sum(!keep), "\n")
M <- M[, keep, drop = FALSE]

# --- Jaccard similarity matrix ------------------------------------------------
S <- matrix(0, n, n)
for (i in seq_len(n - 1)) for (j in (i + 1):n) {
  a <- M[i, ]; b <- M[j, ]
  u <- sum(a | b)
  if (u > 0) S[i, j] <- S[j, i] <- sum(a & b) / u
}
prof <- apply(M, 1, paste0, collapse = "")
cat("Identical iconographic profiles:", n - length(unique(prof)),
    "rows are duplicates of another profile;",
    length(unique(prof)), "unique profiles\n")

reg <- d1$`Historical region`
regi <- as.integer(factor(reg))

# --- helpers ------------------------------------------------------------------
nmi <- function(a, b) {
  tab <- table(a, b); p <- tab / sum(sum(tab))
  px <- rowSums(p); py <- colSums(p)
  den <- px %o% py
  ok <- p > 0
  mi <- sum(p[ok] * log2(p[ok] / den[ok]))
  hx <- -sum(px[px > 0] * log2(px[px > 0]))
  hy <- -sum(py[py > 0] * log2(py[py > 0]))
  2 * mi / (hx + hy)
}
zfun <- function(o, v) (o - mean(v)) / sd(v)
pfun <- function(o, v) (sum(v >= o) + 1) / (length(v) + 1)
mk <- function(th) {
  el <- which(S >= th & upper.tri(S), arr.ind = TRUE)
  g <- make_empty_graph(n, directed = FALSE)
  if (nrow(el)) g <- add_edges(g, as.vector(t(el)))
  simplify(g)
}

# --- threshold sensitivity ----------------------------------------------------
cat("\n=== THRESHOLD SENSITIVITY (Jaccard >= t) ===\n")
cat(sprintf("%5s %7s %6s %7s %10s %8s\n", "t", "edges", "dens", "giant%", "assort", "z(perm)"))
for (th in c(0.30, 0.40, 0.50, 0.60, 0.70, 0.80, 0.90, 1.00)) {
  g <- mk(th)
  if (ecount(g) == 0) next
  a <- assortativity_nominal(g, regi, directed = FALSE)
  comp <- components(g)
  giant <- max(comp$csize) / vcount(g)
  zs <- replicate(299, {
    p <- sample(regi)
    assortativity_nominal(g, p, directed = FALSE)
  })
  cat(sprintf("%5.2f %7d %6.3f %7.0f%% %10.3f %8.1f\n",
              th, ecount(g), edge_density(g), 100 * giant, a, zfun(a, zs)))
}

# --- primary benchmark at a chosen threshold ---------------------------------
TH <- 0.50
g <- mk(TH)
cat("\n=== PRIMARY NETWORK (Jaccard >= ", TH, ") ===\n", sep = "")
cat("nodes:", vcount(g), " edges:", ecount(g), " density:", round(edge_density(g), 4),
    " components:", count_components(g),
    " giant:", round(max(components(g)$csize) / vcount(g), 3),
    " transitivity:", round(transitivity(g), 3),
    " mean degree:", round(2 * ecount(g) / vcount(g), 2), "\n")

r_obs  <- assortativity_nominal(g, regi, directed = FALSE)
Q_obs  <- modularity(g, membership = regi)
clu    <- cluster_louvain(g)
nmi_obs <- nmi(membership(clu), reg)

cat(sprintf("\nobserved: assortability=%.4f  Q(region)=%.4f  NMI(louvain,region)=%.4f  ncomm=%d\n",
            r_obs, Q_obs, nmi_obs, length(clu)))

B <- 999
rnull <- Qnull <- nnul <- numeric(B)
for (b in seq_len(B)) {
  p <- sample(regi)
  rnull[b] <- assortativity_nominal(g, p, directed = FALSE)
  Qnull[b] <- modularity(g, membership = p)
  nnul[b]  <- nmi(membership(clu), p)
}
cat("\n=== BENCHMARK 1: label-permutation null (999x) ===\n")
cat(sprintf("assortability   obs=%+.4f  null=%+.4f+-%.4f  z=%+.1f  p=%.4f\n",
            r_obs, mean(rnull), sd(rnull), zfun(r_obs, rnull), pfun(r_obs, rnull)))
cat(sprintf("Q(region)       obs=%+.4f  null=%+.4f+-%.4f  z=%+.1f  p=%.4f\n",
            Q_obs, mean(Qnull), sd(Qnull), zfun(Q_obs, Qnull), pfun(Q_obs, Qnull)))
cat(sprintf("NMI(louv,region) obs=%.4f  null=%.4f+-%.4f  z=%+.1f  p=%.4f\n",
            nmi_obs, mean(nnul), sd(nnul), zfun(nmi_obs, nnul), pfun(nmi_obs, nnul)))

# --- structural benchmark: degree-preserving rewiring -------------------------
set.seed(459)
B2 <- 199
tr <- md <- numeric(B2)
for (b in seq_len(B2)) {
  gr <- simplify(sample_degseq(degree(g), method = "configuration"))
  if (is_directed(gr)) gr <- as_undirected(gr, mode = "collapse")
  tr[b] <- transitivity(gr)
  md[b] <- modularity(cluster_louvain(gr))
}
cat("\n=== BENCHMARK 2: degree-preserving rewiring (configuration model, 199x) ===\n")
cat(sprintf("transitivity    obs=%.4f  null=%.4f+-%.4f  z=%+.1f  p=%.4f\n",
            transitivity(g), mean(tr), sd(tr), zfun(transitivity(g), tr), pfun(transitivity(g), tr)))
cat(sprintf("modularity      obs=%.4f  null=%.4f+-%.4f  z=%+.1f  p=%.4f\n",
            modularity(clu), mean(md), sd(md), zfun(modularity(clu), md), pfun(modularity(clu), md)))

# --- robustness: deduplicate repeated depictions ------------------------------
cat("\n=== BENCHMARK 3: deduplicated to unique (profile x region) nodes ===\n")
key <- paste(prof, reg, sep = "||")
ukey <- unique(key)
uM <- M[match(ukey, key), , drop = FALSE]
ureg <- reg[match(ukey, key)]
n2 <- nrow(uM)
cat("unique profile-region nodes:", n2, " (from", n, "rows)\n")
S2 <- matrix(0, n2, n2)
for (i in seq_len(n2 - 1)) for (j in (i + 1):n2) {
  a <- uM[i, ]; b <- uM[j, ]
  u <- sum(a | b); if (u > 0) S2[i, j] <- S2[j, i] <- sum(a & b) / u
}
uregi <- as.integer(factor(ureg))
for (th in c(0.50, 0.70, 1.00)) {
  el <- which(S2 >= th & upper.tri(S2), arr.ind = TRUE)
  g2 <- make_empty_graph(n2, directed = FALSE)
  if (nrow(el)) g2 <- simplify(add_edges(g2, as.vector(t(el))))
  if (ecount(g2) == 0) next
  a <- assortativity_nominal(g2, uregi, directed = FALSE)
  zs <- replicate(499, assortativity_nominal(g2, sample(uregi), directed = FALSE))
  cat(sprintf("  t=%.2f edges=%6d assort=%+.3f null=%+.3f z=%+6.1f p=%.4f\n",
              th, ecount(g2), a, mean(zs), zfun(a, zs), pfun(a, zs)))
}

# --- pairwise: same-region vs cross-region similarity -------------------------
ut <- upper.tri(S)
sr <- mean(S[outer(reg, reg, "==") & ut])
cr <- mean(S[outer(reg, reg, "!=") & ut])
cat(sprintf("\nsame-region mean Jaccard=%.4f | cross-region=%.4f | ratio=%.2f\n", sr, cr, sr / cr))
```

### `benchmark_settlement.R`

```r
suppressMessages({ library(readxl); library(dplyr); library(tidyr); library(igraph) })
set.seed(459)

d <- read_excel("C:/Users/Arian/Downloads/ARCHY-votice-figurines/data/m_othering_14_04_2025.xlsx")
core <- c("Historical region", "Settlement", "Adults' Position", "Subadults' Position",
          "Signs of Care toward the Subadults?", "Eye Contact among Adults/Subadults?",
          "Body Contact between Adults and Subadults?", "Subadult Clothes", "Breastfeeding?")
d1 <- d |> select(all_of(core)) |> drop_na()
n <- nrow(d1)
cat("complete cases with settlement:", n, "\n")
print(sort(table(d1$`Historical region`), decreasing = TRUE))

tok <- function(x) { v <- unlist(strsplit(tolower(x), "\\s*\\+\\s*|\\s*;\\s*"));
  v <- trimws(gsub("\\s+", " ", v)); v[nzchar(v)] }
parts <- list(
  adult_pos = lapply(d1$`Adults' Position`, tok),
  sub_pos   = lapply(d1$`Subadults' Position`, tok),
  care      = as.list(ifelse(d1$`Signs of Care toward the Subadults?` == "y", "care_yes", "care_no")),
  eye       = as.list(ifelse(d1$`Eye Contact among Adults/Subadults?` == "y", "eye_yes", "eye_no")),
  body      = as.list(ifelse(d1$`Body Contact between Adults and Subadults?` == "y", "body_yes", "body_no")),
  clothes   = lapply(d1$`Subadult Clothes`, tok),
  breast    = as.list(ifelse(d1$`Breastfeeding?` == "y", "breast_yes", "breast_no"))
)
states <- unlist(lapply(names(parts), function(nm) paste0(nm, "::", unique(unlist(parts[[nm]])))))
M <- matrix(0L, n, length(states))
for (nm in names(parts)) {
  idx <- which(startsWith(states, paste0(nm, "::")))
  base <- sub(paste0("^", nm, "::"), "", states[idx])
  for (i in seq_len(n)) {
    hit <- match(intersect(parts[[nm]][[i]], base), base)
    if (length(hit) && !all(is.na(hit))) M[i, idx[hit[!is.na(hit)]]] <- 1L
  }
}
M <- M[, colSums(M) >= ceiling(0.01 * n), drop = FALSE]

S <- matrix(0, n, n)
for (i in seq_len(n - 1)) for (j in (i + 1):n) {
  a <- M[i, ]; b <- M[j, ]; u <- sum(a | b)
  if (u > 0) S[i, j] <- S[j, i] <- sum(a & b) / u
}
el <- which(S >= 0.5 & upper.tri(S), arr.ind = TRUE)
g <- simplify(add_edges(make_empty_graph(n, directed = FALSE), as.vector(t(el))))
cat("graph:", vcount(g), "nodes", ecount(g), "edges density", round(edge_density(g), 3), "\n")

reg  <- d1$`Historical region`; regi <- as.integer(factor(reg))
setl <- d1$Settlement
obs  <- assortativity_nominal(g, regi, directed = FALSE)
cat(sprintf("\nobserved assortability = %+.4f\n", obs))

# null A: row-level label permutation
set.seed(1); A <- replicate(999, assortativity_nominal(g, sample(regi), directed = FALSE))
cat(sprintf("A) row permutation     : null=%+.4f+-%.4f  z=%+6.1f  p=%.4f\n",
            mean(A), sd(A), (obs - mean(A)) / sd(A), (sum(A >= obs) + 1) / 1000))

# null B: settlement-level permutation (keeps all rows of a settlement together)
set.seed(1)
sreg <- tapply(reg, setl, function(x) x[1])            # region per settlement
ssize <- table(setl)                                   # settlement sizes
sregv <- unname(sreg)
B <- replicate(999, {
  p <- sample(sregv)                                   # shuffle region among settlements
  names(p) <- names(sreg)
  rowreg <- p[setl]                                    # rows inherit their settlement's region
  assortativity_nominal(g, as.integer(factor(rowreg)), directed = FALSE)
})
cat(sprintf("B) settlement perm     : null=%+.4f+-%.4f  z=%+6.1f  p=%.4f\n",
            mean(B), sd(B), (obs - mean(B)) / sd(B), (sum(B >= obs) + 1) / 1000))

# how much of the signal is between-region vs within-settlement structure?
cat("\nsettlements:", length(sreg), " | rows/settlement median:",
    median(as.numeric(table(setl))), " max:", max(as.numeric(table(setl))), "\n")
```

---

## 7. Open next steps

- Fold the benchmark section (code + tables) into `Tutorial.qmd` or `README.qmd`
- Run the `Number of Items`-weighted sensitivity pass
- Decide NA policy (complete-case vs explicit "not recorded" state)
- Merge or drop Magna Graecia before formal inference
