# Mothering Features of Terracotta Votive Figurines: Ancient Italy
Ariana Conrad

## Hypothesis

Hypothesis: The terracotta votive figurines differ by historical region
in the positions and clothes of the subadult, as well the signs of care
towards the subadult and the contact with the subadult from the adult.

Null Hypothesis: There are no distinct differences with positions and
the clothes of the subadult, nor with the signs of care towards the
subadult and the contact with the subadult from the adult by the
historical region of the terracotta votive figurines.

Alternate Hypothesis: There are some distinct differences with positions
and the clothes of the subadult, but not with the signs of care towards
the subadult and the contact with the subadult from the adult by the
historical region of the terracotta votive figurines.

## Variables

``` r
library(dplyr)
```

    Warning: package 'dplyr' was built under R version 4.5.3

    Attaching package: 'dplyr'

    The following objects are masked from 'package:stats':

        filter, lag

    The following objects are masked from 'package:base':

        intersect, setdiff, setequal, union

``` r
library(tidyr)
```

    Warning: package 'tidyr' was built under R version 4.5.3

``` r
library(ggplot2)
```

    Warning: package 'ggplot2' was built under R version 4.5.3

``` r
# one row per database record (used for the machine learning)
votive_records <- readxl::read_excel("data/m_othering_14_04_2025.xlsx")
# repeat each record by its number of items to get one row per figurine
# (used only for the descriptive plots)
votive_Figurines <- votive_records |>
uncount(`Number of Items`)
```

The grouping variables of the data includes the historical region and
settlement. Input variables of the data includes the adults’ position,
subadults position, signs of care towards the subadult, breastfeeding,
and the subadults’ clothes. The weakest link of the data would probably
be the difference of counts of the terracotta votive figurines since
there are a lot more counts for some historical regions than others.

## A first look without machine learning

``` r
set.seed(459)
# bar chart of the number of figurines in each historical region
votive_Figurines |>
ggplot(aes( x = `Historical region`)) +
geom_bar(fill= "maroon") +
labs(title = "Counts of Votive Figurines by Historical Region",
y = "Counts",
x = "Historical Region") +
theme_minimal()
```

<div id="fig-bar-region-count">

![](README_files/figure-commonmark/fig-bar-region-count-1.png)

Figure 1: This bar graph show the counts of terracotta votive figurines
for each historical region. An archaeologist would be able to understand
the representation of each region in the dataset and what were the
regions that terracotta votive figurines were most found in. This graph
still leaves out information about the adult and the subadult depicted
on the votive figurines.

</div>

``` r
# count the figurines for each subadult position, then plot the counts
# from most to least common
votive_Figurines |>
summarise(n_figurines = n(), .by = `Subadults' Position`) |>
ggplot(aes(x = reorder(`Subadults' Position` , n_figurines),

y = n_figurines)) +
# facet_wrap(~`Historical region`) +
geom_col(fill= "maroon") +
coord_flip() +
theme_minimal()
```

<div id="fig-bar-subadult-position">

![](README_files/figure-commonmark/fig-bar-subadult-position-1.png)

Figure 2: text here

</div>

## Predictions

If my hypothesis is right, the output will look like a Gini feature
importance plot with high Gini values of the features and the benchmark
will show show the permutation test with a p–value under 0.05

If my null hypothesis is right, the output will look like Gini feature
importance plot with low Gini values of the features and the benchmark
will show the permutation test with a p–value over 0.05

If my alternative explanation is right, the output will look like Gini
feature importance plot with high and low Gini values of the features
and the benchmark will show permutation test with a p–value under 0.05

## Methods

I will use a supervised learning method called random forest with the R
packages: tidymodels and randomForest. Segarra (2026) also uses random
forest to explore the orographic and environmental factors associated
with the establishments of Neolithic settlements to answer the question
of how environmental and topographic conditions influenced the Early
Neolithic expansion into north-eastern Iberian.

The M/OTHERING dataset (Pedrucci 2026) includes various information
about terracotta votive figurines and describes their spatial coverage,
temporal coverage, and different object features (mostly related to the
adults and subadults seen in the figurines).

The inputs are the historical region and the features including the
positions/clothes of the subadult, signs of care towards the subadult,
and contact with the subadult from the adult. The data will be split
into the training and testing data. With the help of a tutorial by
tidymodels, a 5-fold cross-validation and an area under the curve (AUC)
receiver operating characteristic (ROC) curve was used to test the
model’s ability to predict the region of a figurine. A limitation of the
dataset is its small size, so only a rough estimate of the results can
be found without resampling using a 5-fold cross-validation. A
permutation test was then be preformed as a benchmark metric.

## Results

``` r
library(tidyverse)
```

    Warning: package 'tidyverse' was built under R version 4.5.3

    Warning: package 'purrr' was built under R version 4.5.3

    Warning: package 'forcats' was built under R version 4.5.3

    Warning: package 'lubridate' was built under R version 4.5.3

    ── Attaching core tidyverse packages ──────────────────────── tidyverse 2.0.0 ──
    ✔ forcats   1.0.1     ✔ readr     2.1.5
    ✔ lubridate 1.9.5     ✔ stringr   1.5.1
    ✔ purrr     1.2.2     ✔ tibble    3.3.0
    ── Conflicts ────────────────────────────────────────── tidyverse_conflicts() ──
    ✖ dplyr::filter() masks stats::filter()
    ✖ dplyr::lag()    masks stats::lag()
    ℹ Use the conflicted package (<http://conflicted.r-lib.org/>) to force all conflicts to become errors

``` r
library(tidymodels)
```

    Warning: package 'tidymodels' was built under R version 4.5.3

    ── Attaching packages ────────────────────────────────────── tidymodels 1.5.0 ──
    ✔ broom        1.0.13     ✔ rsample      1.3.2 
    ✔ dials        1.4.4      ✔ tailor       0.1.0 
    ✔ infer        1.1.0      ✔ tune         2.1.0 
    ✔ modeldata    1.6.0      ✔ workflows    1.3.0 
    ✔ parsnip      1.6.1      ✔ workflowsets 1.1.1 
    ✔ recipes      1.4.0      ✔ yardstick    1.4.0 

    Warning: package 'broom' was built under R version 4.5.3

    Warning: package 'dials' was built under R version 4.5.3

    Warning: package 'scales' was built under R version 4.5.3

    Warning: package 'infer' was built under R version 4.5.3

    Warning: package 'modeldata' was built under R version 4.5.3

    Warning: package 'parsnip' was built under R version 4.5.3

    Warning: package 'recipes' was built under R version 4.5.3

    Warning: package 'rsample' was built under R version 4.5.3

    Warning: package 'tailor' was built under R version 4.5.3

    Warning: package 'tune' was built under R version 4.5.3

    Warning: package 'workflows' was built under R version 4.5.3

    Warning: package 'workflowsets' was built under R version 4.5.3

    Warning: package 'yardstick' was built under R version 4.5.3

    ── Conflicts ───────────────────────────────────────── tidymodels_conflicts() ──
    ✖ scales::discard() masks purrr::discard()
    ✖ dplyr::filter()   masks stats::filter()
    ✖ recipes::fixed()  masks stringr::fixed()
    ✖ dplyr::lag()      masks stats::lag()
    ✖ yardstick::spec() masks readr::spec()
    ✖ recipes::step()   masks stats::step()

``` r
tidymodels_prefer()

# keep one row per database record, the region, the settlement (used to
# group the records), and the five features; drop records with missing
# values; and turn every column into a factor (categorical variable)
Clean_figurines <- votive_records |>
select(c(`Historical region`,

Settlement,
`Adults' Position`,
`Subadults' Position`,
`Signs of Care toward the Subadults?`,
`Body Contact between Adults and Subadults?`,
`Subadult Clothes`)) |>

drop_na() |>
mutate(across(everything(), as.factor))
```

``` r
#|label: Split-the-Data

# all records from one settlement go into either the training set or the
# testing set, never both
set.seed(459)
figurines_split <- group_initial_split(Clean_figurines,

group = Settlement, prop = 0.8)

figurines_train <- training(figurines_split)
figurines_test <- testing(figurines_split)
```

``` r
#|label: Baseline

# the proportion of training records in each region; the largest
# proportion is the accuracy of always guessing the most common region
clas_props <-
figurines_train |>
count(`Historical region`) |>
mutate(prop = n / sum(n))
baseline_accuracy <- round(max(clas_props$prop), 2)
baseline_accuracy
```

    [1] 0.39

``` r
#|lable: Random-Forest

# a random forest that classifies records into regions; permutation
# importance records how much each feature helps the predictions
rf_spec <-
rand_forest(mtry = 3, trees = 500) |>
set_engine("ranger", importance = "permutation") |>
set_mode("classification")

# the five features used to predict the region (Settlement is left out:
# it only groups the records)
rf_formula <- `Historical region` ~ 
`Subadults' Position` +
`Signs of Care toward the Subadults?` +
`Body Contact between Adults and Subadults?` +
`Subadult Clothes`
# fit the forest to the training set
set.seed(459)
rf_one <- rf_spec |>
fit(rf_formula,
data = figurines_train)
rf_engine <- extract_fit_engine(rf_one)
```

After the data is split into either the training or testing dataset, the
training set consists of 658 figurines and the testing set consists of
38 figurines. The baseline accuracy of the model is 0.39. The training
set is then used to fit the random forest made up of 500 classification
trees, which tries 3 of the 4 important features at every split in the
tree.

``` r
# predict the region of each training record: the predicted region plus
# the probability of each region, next to the true region
rf_training_pred <-
predict(rf_one, figurines_train) |>
bind_cols(predict(rf_one,

figurines_train,
type = "prob")) |>
# Add the true outcome data back in
bind_cols(figurines_train |>

select(`Historical region`))

# area under the ROC curve for the training set predictions
rf_training_pred |> # training set predictions
roc_auc(truth = `Historical region`, .pred_Apulia:.pred_Sicilia)
```

    # A tibble: 1 × 3
      .metric .estimator .estimate
      <chr>   <chr>          <dbl>
    1 roc_auc hand_till      0.928

``` r
# accuracy for the training set predictions
rf_training_pred |> # training set predictions
accuracy(truth = `Historical region`, .pred_class)
```

    # A tibble: 1 × 3
      .metric  .estimator .estimate
      <chr>    <chr>          <dbl>
    1 accuracy multiclass     0.719

``` r
# the same predictions for the testing records
rf_testing_pred <-
predict(rf_one, figurines_test) |>
bind_cols(predict(rf_one, figurines_test, type = "prob")) |>
bind_cols(figurines_test |> select(`Historical region`))
# area under the ROC curve for the test set predictions
rf_testing_pred |> # test set predictions
roc_auc(truth = `Historical region`, .pred_Apulia:.pred_Sicilia)
```

    # A tibble: 1 × 3
      .metric .estimator .estimate
      <chr>   <chr>          <dbl>
    1 roc_auc hand_till      0.860

``` r
# accuracy for the test set predictions
rf_testing_pred |> # test set predictions
accuracy(truth = `Historical region`, .pred_class)
```

    # A tibble: 1 × 3
      .metric  .estimator .estimate
      <chr>    <chr>          <dbl>
    1 accuracy multiclass     0.605

``` r
# keep the four results as numbers to quote in the text
train_auc <- roc_auc(rf_training_pred, truth = `Historical region`, .pred_Apulia:.pred_Sicilia)
train_acc <- accuracy(rf_training_pred, truth = `Historical region`, .pred_class)
test_auc <- roc_auc(rf_testing_pred, truth = `Historical region`, .pred_Apulia:.pred_Sicilia)
test_acc <- accuracy(rf_testing_pred, truth = `Historical region`, .pred_class)
```

The model predicts the region of a figurine and the response is compared
to the true region. This is first conducted on training set, which ended
with an accuracy of 0.72 and a ROC AUC of 0.93. Then the same process is
completed with the testing set with an accuracy of 0.61 and ROC AUC to
0.86. Compared to earlier stated baseline accuracy, the model’s testing
accuracy scored higher. The random forest has showed that it can provide
a rough estimate of the regional information about the figurines.

``` r
# split the training set into 5 folds, keeping each settlement in one fold
set.seed(345)
folds <- group_vfold_cv(figurines_train, group = Settlement, v = 5)
# bundle the random forest and the formula into one workflow
rf_wf <-
workflow() |>
add_model(rf_spec) |>
add_formula(rf_formula)
# fit the workflow 5 times, each time predicting the fold left out, and
# save those predictions
set.seed(456)
rf_fit_rs <-
rf_wf |>
fit_resamples(folds, control = control_resamples(save_pred = TRUE))
```

    → A | warning: ✖ No observations were detected in `truth` for level: Sicilia.
                   ℹ Computation will proceed by ignoring those levels.

    There were issues with some computations   A: x1

    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Latium, and
                     Lucania.
                   ℹ Computation will proceed by ignoring those levels.

    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → E | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

``` r
cv_metrics <- collect_metrics(rf_fit_rs)
cv_metrics
```

    # A tibble: 3 × 6
      .metric     .estimator  mean     n std_err .config        
      <chr>       <chr>      <dbl> <int>   <dbl> <chr>          
    1 accuracy    multiclass 0.274     5  0.0208 pre0_mod0_post0
    2 brier_class multiclass 0.444     5  0.0385 pre0_mod0_post0
    3 roc_auc     hand_till  0.750     5  0.0403 pre0_mod0_post0

Here shows the random forest fit with 5-fold cross-validation. This
means that the data was split into five folds, four meant to train the
forest and one held out to test the model. The average accuracy for each
fold was 0.27, below the baseline, so a single would not be accurate or
useful in determining regional differences of the figurines features. On
the other hand, the ROC AUC of the forest was above the baseline
accuracy with a value of 0.75. A ROC AUC score of 0.5 is similar to
random guessing, or flipping a coin, but a score of 1 means the random
forest was able to perfectly predicts the region of the figurine across
all the features of interest. The result of the ROC AUC score shows a
weak to moderate support for the features of the figurines
differentiating by regions.

``` r
# draw one ROC curve per region (that region versus all others) from the
# predictions for the left-out folds
collect_predictions(rf_fit_rs) |>
roc_curve(truth = `Historical region`, .pred_Apulia:.pred_Sicilia) |>
autoplot()
# the predictions for the left-out folds
cv_pred <- collect_predictions(rf_fit_rs)
# the area under each region's ROC curve (that region versus all others):
# for each region, mark records as "this region" or not, then compute the
# area from the predicted probability of that region
region_auc <- map_dfr(levels(cv_pred$`Historical region`), function(r) {
cv_pred |>
mutate(is_region = factor(`Historical region` == r, levels = c(TRUE, FALSE))) |>
roc_auc(is_region, all_of(paste0(".pred_", r))) |>
mutate(region = r)
})
region_auc
```

    # A tibble: 7 × 4
      .metric .estimator .estimate region  
      <chr>   <chr>          <dbl> <chr>   
    1 roc_auc binary         0.515 Apulia  
    2 roc_auc binary         0.565 Bruttium
    3 roc_auc binary         0.572 Campania
    4 roc_auc binary         0.673 Etruria 
    5 roc_auc binary         0.747 Latium  
    6 roc_auc binary         0.563 Lucania 
    7 roc_auc binary         0.529 Sicilia 

<div id="fig-ROC-curve">

![](README_files/figure-commonmark/fig-ROC-curve-1.png)

Figure 3: The ROC curves for each region based on the predictions of the
left-out folds.

</div>

The AUC scores seen in
<a href="#fig-ROC-curve" class="quarto-xref">Figure 3</a> showed Latium
as the highest AUC (0.75) and Apulia with the lowest AUC (0.52). Five
regions have an area below 0.6, which shows that there are differences
between some of the regions, but not every region.

``` r
# get the permutation importance of each feature from the fitted forest,
# sort the features by importance, and plot them as bars
rf_importance <- sort(ranger::importance(rf_engine), decreasing = TRUE)
rf_importance |>
enframe(name = "feature", value = "Importance") |>
mutate(feature = fct_reorder(feature, Importance)) |>
ggplot(aes(x = feature, y = Importance, fill = Importance)) +
geom_col() +
coord_flip() +
scale_fill_viridis_c() +
labs(
title = "Feature Importance (Permutation)",
x = "Feature",
y = "Mean decrease in accuracy",
fill = "Mean decrease\nin accuracy"
) +
theme_minimal()
```

<div id="fig-feature-importance-plot">

![](README_files/figure-commonmark/fig-feature-importance-plot-1.png)

Figure 4: The permutation feature importance plot showing how much the
forest relied on each feature to predict the region of each figurine.

</div>

<a href="#fig-feature-importance-plot" class="quarto-xref">Figure 4</a>
shows that The forest relied on the subadults’ position the most, since
it had the largest drop of 0.32. The body contact between adults and
subadults had the smallest drop of 0.08.

``` r
# the resampled ROC AUC of the real model
observed_auc <-
collect_metrics(rf_fit_rs) |>
filter(.metric == "roc_auc") |>
pull(mean)
# one row per settlement with its region
settlement_regions <-
figurines_train |>
distinct(Settlement, `Historical region`)
# permutation test: shuffle the regions among the settlements, refit the
# workflow on the same 5 folds, and record the ROC AUC; repeat 199 times
set.seed(789)
null_auc <- map_dbl(1:199, function(i) {
# give each settlement a region drawn at random from the real regions
shuffled_regions <-
settlement_regions |>
mutate(`Historical region` = sample(`Historical region`))
# replace each record's region with its settlement's shuffled region
shuffled_train <-
figurines_train |>
select(-`Historical region`) |>
left_join(shuffled_regions, by = "Settlement")
# rebuild the same 5 folds (same seed) on the shuffled data
shuffled_folds <- withr::with_seed(
345, group_vfold_cv(shuffled_train, group = Settlement, v = 5))
# fit the workflow on the shuffled folds and keep the ROC AUC
rf_wf |>
fit_resamples(shuffled_folds) |>
  collect_metrics() |>
filter(.metric == "roc_auc") |>
pull(mean)
})
```

    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.

    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.

    → C | warning: ✖ No observations were detected in `truth` for levels: Etruria and Lucania.
                   ℹ Computation will proceed by ignoring those levels.

    There were issues with some computations   A: x1   B: x1   C: x1

    → D | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.

    There were issues with some computations   A: x1   B: x1   C: x1
    → E | warning: ✖ No observations were detected in `truth` for levels: Apulia and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Etruria and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2   B: x1   C: x1
    There were issues with some computations   A: x2   B: x1   C: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → E | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2   B: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2   B: x1
    There were issues with some computations   A: x2   B: x1   C: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → E | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Latium and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x2
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x2
    There were issues with some computations   A: x1   B: x2   C: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Campania.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → E | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Etruria and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → E | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → E | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → E | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x2   B: x1   C: x2

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: Dropped unused factor level(s) in dependent variable: Apulia.
    → E | error:   Failed to compute `roc_auc()`.
                   Caused by error in `group[estimate]`:
                   ! Can't subset columns that don't exist.
                   ✖ Column `.pred_Apulia` doesn't exist.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x2   E: x1
    There were issues with some computations   A: x1   B: x2   C: x1   D: x2   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    → E | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Latium, and
                     Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x1   C: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Campania.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Etruria and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x2   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    → E | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Lucania and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x2   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Latium, and
                     Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Latium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Campania, and
                     Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → E | warning: ✖ No observations were detected in `truth` for level: Campania.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x2   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Etruria, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → E | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Etruria and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → E | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → E | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Etruria and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Latium and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x1   C: x2

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2   B: x1   C: x1
    There were issues with some computations   A: x2   B: x1   C: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Latium and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x1   C: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Etruria and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x2   B: x3

    → A | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Campania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → E | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → E | warning: ✖ No observations were detected in `truth` for levels: Latium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x1   C: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Etruria and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Latium and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Etruria, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Campania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    → E | warning: ✖ No observations were detected in `truth` for level: Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia, Etruria, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2
    → C | warning: Dropped unused factor level(s) in dependent variable: Bruttium.
    There were issues with some computations   A: x2
    → D | error:   Failed to compute `roc_auc()`.
                   Caused by error in `group[estimate]`:
                   ! Can't subset columns that don't exist.
                   ✖ Column `.pred_Bruttium` doesn't exist.
    There were issues with some computations   A: x2
    There were issues with some computations   A: x3   B: x1   C: x2   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    → E | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → E | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Campania, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → E | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Etruria, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2   B: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2   B: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2   B: x1
    There were issues with some computations   A: x2   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Etruria and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2   B: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2   B: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2   B: x1
    There were issues with some computations   A: x2   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia, Etruria, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Latium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Campania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x2   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → E | warning: ✖ No observations were detected in `truth` for levels: Apulia, Etruria, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia, Etruria, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x2   B: x1   C: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Etruria, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x2   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia, Campania, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x1   C: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia, Etruria, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Latium, and
                     Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x2   C: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x1   C: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → E | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    There were issues with some computations   A: x1   B: x1   C: x2   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium,
                     Etruria, and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2
    There were issues with some computations   A: x2   B: x1   C: x2

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x1   C: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Etruria, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → E | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → E | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: Dropped unused factor level(s) in dependent variable: Bruttium.
    There were issues with some computations   A: x1
    → D | error:   Failed to compute `roc_auc()`.
                   Caused by error in `group[estimate]`:
                   ! Can't subset columns that don't exist.
                   ✖ Column `.pred_Bruttium` doesn't exist.
    There were issues with some computations   A: x1
    → E | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x2   B: x1   C: x2   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2   B: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2   B: x1
    There were issues with some computations   A: x2   B: x1   C: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Etruria, and
                     Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x2
    There were issues with some computations   A: x1   B: x3

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Campania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → E | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Etruria and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2   B: x1   C: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2   B: x1   C: x1
    There were issues with some computations   A: x2   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → E | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x2   B: x2   C: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → E | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Etruria and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → E | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Campania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Lucania and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → E | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium,
                     Latium, and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Etruria and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → E | warning: ✖ No observations were detected in `truth` for levels: Lucania and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2   B: x1
    → C | warning: Dropped unused factor level(s) in dependent variable: Bruttium.
    There were issues with some computations   A: x2   B: x1
    → D | error:   Failed to compute `roc_auc()`.
                   Caused by error in `group[estimate]`:
                   ! Can't subset columns that don't exist.
                   ✖ Column `.pred_Bruttium` doesn't exist.
    There were issues with some computations   A: x2   B: x1
    There were issues with some computations   A: x3   B: x1   C: x2   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → E | warning: ✖ No observations were detected in `truth` for level: Campania.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Campania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → E | warning: ✖ No observations were detected in `truth` for level: Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → D | warning: Dropped unused factor level(s) in dependent variable: Bruttium.
    There were issues with some computations   A: x1   B: x1   C: x1
    → E | error:   Failed to compute `roc_auc()`.
                   Caused by error in `group[estimate]`:
                   ! Can't subset columns that don't exist.
                   ✖ Column `.pred_Bruttium` doesn't exist.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x2   C: x1   D: x2   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2   B: x1   C: x1   D: x1
    There were issues with some computations   A: x2   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2   B: x1   C: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2   B: x1   C: x1
    There were issues with some computations   A: x2   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → E | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Latium, and
                     Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Latium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2
    → C | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2
    There were issues with some computations   A: x2   B: x1   C: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Latium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Campania, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → E | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Etruria, and
                     Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → E | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Latium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Etruria, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x1   C: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x2   C: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Campania, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    → E | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x3   B: x1   C: x1
    There were issues with some computations   A: x3   B: x1   C: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → E | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2   B: x2
    → C | warning: ✖ No observations were detected in `truth` for level: Campania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2   B: x2
    There were issues with some computations   A: x2   B: x2   C: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → E | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2   B: x1
    There were issues with some computations   A: x2   B: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Etruria, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Campania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Campania.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    → E | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → E | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Etruria, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x2

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x2   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Etruria and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    → E | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → E | warning: ✖ No observations were detected in `truth` for levels: Apulia and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Latium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2   B: x1   C: x1   D: x1
    There were issues with some computations   A: x2   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → E | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x2   B: x1   C: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x2
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x2
    There were issues with some computations   A: x1   B: x2   C: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: Dropped unused factor level(s) in dependent variable: Apulia.
    → E | error:   Failed to compute `roc_auc()`.
                   Caused by error in `group[estimate]`:
                   ! Can't subset columns that don't exist.
                   ✖ Column `.pred_Apulia` doesn't exist.
    → F | warning: ✖ No observations were detected in `truth` for levels: Apulia and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia, Latium, and
                     Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Etruria, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x2   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Latium and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    There were issues with some computations   A: x1   B: x2   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium,
                     Latium, and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → E | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Campania.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x2   C: x1   D: x1
    There were issues with some computations   A: x1   B: x2   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Etruria and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Campania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x1   C: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Etruria and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x2
    There were issues with some computations   A: x1   B: x3

    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Latium, and
                     Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x2

    → A | warning: ✖ No observations were detected in `truth` for level: Campania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for levels: Etruria and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    → E | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Etruria and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Etruria, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x2   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    → E | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Etruria and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x2   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Campania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x2   C: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Etruria, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

``` r
# p-value: the share of shuffled models that did at least as well as the
# real model (counting the real model once)
p_value <- (1 + sum(null_auc >= observed_auc)) / (1 + length(null_auc))
observed_auc
```

    [1] 0.7500794

``` r
p_value
```

    [1] 0.005

For the permutation test, the regions were shuffled 199 times. Each time
the forest was refit with 5-fold cross-validated. The test revealed the
real model to have a ROC AUC of 0.75 with a given p-value of p = 0.005.
The null hypothesis is rejected, but the model can’t determine exactly
what features differ, just that is a difference.

``` r
# histogram of the shuffled-model ROC AUCs, with a red line at the real
# model's ROC AUC
tibble(null_auc) |>
ggplot(aes(x = null_auc)) +
geom_histogram(bins = 30, fill = "grey70") +
geom_vline(xintercept = observed_auc, colour = "red") +
labs(x = "ROC AUC (resampled)", y = "Number of shuffled models") +
theme_minimal()
```

<div id="fig-ROC-AUC-suffled">

![](README_files/figure-commonmark/fig-ROC-AUC-suffled-1.png)

Figure 5: text here

</div>

text

``` r
# a workflow with the same random forest but only two features: signs of
# care and body contact (mtry = 2 because there are only two features)
care_wf <-
workflow() |>
add_model(rf_spec |> set_args(mtry = 2)) |>
add_formula(`Historical region` ~ `Signs of Care toward the Subadults?` +

`Body Contact between Adults and Subadults?`)
# fit it on the same 5 folds as the full model and keep its ROC AUC
set.seed(456)
care_metrics <-
care_wf |>
fit_resamples(folds) |>
collect_metrics()
```

    → A | warning: ✖ No observations were detected in `truth` for level: Sicilia.
                   ℹ Computation will proceed by ignoring those levels.

    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Latium, and
                     Lucania.
                   ℹ Computation will proceed by ignoring those levels.

    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.

    → D | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.

    → E | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.

``` r
care_auc <- care_metrics$mean[care_metrics$.metric == "roc_auc"]
# the same permutation test as above, using the two-feature workflow
set.seed(789)
care_null_auc <- map_dbl(1:199, function(i) {
# give each settlement a region drawn at random from the real regions
shuffled_regions <-
settlement_regions |>
mutate(`Historical region` = sample(`Historical region`))
# replace each record's region with its settlement's shuffled region
shuffled_train <-
figurines_train |>
select(-`Historical region`) |>
left_join(shuffled_regions, by = "Settlement")
# rebuild the same 5 folds (same seed) on the shuffled data
shuffled_folds <- withr::with_seed(
345, group_vfold_cv(shuffled_train, group = Settlement, v = 5))
# fit the two-feature workflow on the shuffled folds and keep the ROC AUC
care_wf |>
fit_resamples(shuffled_folds) |>
collect_metrics() |>
filter(.metric == "roc_auc") |>
pull(mean)
})
```

    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.

    There were issues with some computations   A: x1

    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.

    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Etruria and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → E | warning: ✖ No observations were detected in `truth` for levels: Apulia and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Etruria and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → E | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → E | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Latium and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x2   C: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Campania.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → E | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Etruria and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → E | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → E | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x1   C: x2

    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → E | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x2   B: x1   C: x2

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: Dropped unused factor level(s) in dependent variable: Apulia.
    → E | error:   Failed to compute `roc_auc()`.
                   Caused by error in `group[estimate]`:
                   ! Can't subset columns that don't exist.
                   ✖ Column `.pred_Apulia` doesn't exist.
    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x1   C: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    → E | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Latium, and
                     Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Campania.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Etruria and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    → E | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Lucania and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Latium, and
                     Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Latium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Campania, and
                     Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → E | warning: ✖ No observations were detected in `truth` for level: Campania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x2   D: x1
    There were issues with some computations   A: x1   B: x1   C: x2   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Etruria, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → E | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Etruria and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → E | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → E | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Etruria and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x2   C: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Latium and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x2   B: x1   C: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Latium and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Etruria and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x1   C: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Campania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → E | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → E | warning: ✖ No observations were detected in `truth` for levels: Latium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x2   B: x1   C: x2

    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Etruria and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Latium and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Etruria, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Campania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → E | warning: ✖ No observations were detected in `truth` for level: Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia, Etruria, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x2
    There were issues with some computations   A: x1   B: x1   C: x2

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: Dropped unused factor level(s) in dependent variable: Bruttium.
    → D | error:   Failed to compute `roc_auc()`.
                   Caused by error in `group[estimate]`:
                   ! Can't subset columns that don't exist.
                   ✖ Column `.pred_Bruttium` doesn't exist.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → E | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → E | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Campania, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → E | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Etruria, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Etruria and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2
    → B | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2
    → D | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2
    There were issues with some computations   A: x2   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia, Etruria, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Latium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Campania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x2   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → E | warning: ✖ No observations were detected in `truth` for levels: Apulia, Etruria, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x1   C: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia, Etruria, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Etruria, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2   B: x1   C: x1   D: x1
    There were issues with some computations   A: x2   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia, Campania, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia, Etruria, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Latium, and
                     Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x2   C: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → E | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x1   C: x2   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium,
                     Etruria, and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2   B: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2   B: x1
    There were issues with some computations   A: x2   B: x1   C: x2

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Etruria, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    → E | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → E | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: Dropped unused factor level(s) in dependent variable: Bruttium.
    → D | error:   Failed to compute `roc_auc()`.
                   Caused by error in `group[estimate]`:
                   ! Can't subset columns that don't exist.
                   ✖ Column `.pred_Bruttium` doesn't exist.
    → E | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Etruria, and
                     Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x3

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Campania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → E | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Etruria and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → E | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → E | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Etruria and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → E | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Campania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2   B: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Lucania and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2   B: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2   B: x1
    There were issues with some computations   A: x2   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    → E | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium,
                     Latium, and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Etruria and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    → E | warning: ✖ No observations were detected in `truth` for levels: Lucania and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: Dropped unused factor level(s) in dependent variable: Bruttium.
    → D | error:   Failed to compute `roc_auc()`.
                   Caused by error in `group[estimate]`:
                   ! Can't subset columns that don't exist.
                   ✖ Column `.pred_Bruttium` doesn't exist.
    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → E | warning: ✖ No observations were detected in `truth` for level: Campania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Campania.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → E | warning: ✖ No observations were detected in `truth` for level: Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: Dropped unused factor level(s) in dependent variable: Bruttium.
    There were issues with some computations   A: x1   B: x2   C: x1   D: x1
    → E | error:   Failed to compute `roc_auc()`.
                   Caused by error in `group[estimate]`:
                   ! Can't subset columns that don't exist.
                   ✖ Column `.pred_Bruttium` doesn't exist.
    There were issues with some computations   A: x1   B: x2   C: x1   D: x1
    There were issues with some computations   A: x1   B: x2   C: x1   D: x2   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x2   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → E | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Latium, and
                     Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Latium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x2   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Latium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Campania, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → E | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Etruria, and
                     Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → E | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Latium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x1   C: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Etruria, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Campania, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    → E | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x2   C: x1   D: x1
    There were issues with some computations   A: x1   B: x2   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → E | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Campania.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x2

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → E | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x2   B: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Etruria, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Campania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Campania.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → E | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x2
    There were issues with some computations   A: x1   B: x3

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → E | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Etruria, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x2

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x2
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x2
    There were issues with some computations   A: x1   B: x1   C: x2   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x2   B: x1   C: x1
    There were issues with some computations   A: x2   B: x1   C: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Etruria and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → E | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x2   B: x1   C: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → E | warning: ✖ No observations were detected in `truth` for levels: Apulia and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Latium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x2   B: x1   C: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → E | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x1   C: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: Dropped unused factor level(s) in dependent variable: Apulia.
    → E | error:   Failed to compute `roc_auc()`.
                   Caused by error in `group[estimate]`:
                   ! Can't subset columns that don't exist.
                   ✖ Column `.pred_Apulia` doesn't exist.
    → F | warning: ✖ No observations were detected in `truth` for levels: Apulia and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x2   E: x…
    There were issues with some computations   A: x1   B: x1   C: x1   D: x2   E: x…

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia, Latium, and
                     Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Etruria, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for level: Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Latium and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x2   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium,
                     Latium, and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → E | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Campania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    → D | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1
    There were issues with some computations   A: x1   B: x2   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Etruria and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Campania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x1   C: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Etruria and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Latium, and
                     Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Campania.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Etruria and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    → E | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Etruria and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Etruria, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for level: Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x2   B: x1   C: x1   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Apulia, Bruttium, and
                     Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    → E | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1
    There were issues with some computations   A: x1   B: x1   C: x1   D: x1   E: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Etruria and Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1   B: x1   C: x2   D: x1
    There were issues with some computations   A: x1   B: x1   C: x2   D: x1

    → A | warning: ✖ No observations were detected in `truth` for level: Apulia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Campania.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for level: Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    → A | warning: ✖ No observations were detected in `truth` for level: Lucania.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → B | warning: ✖ No observations were detected in `truth` for levels: Bruttium and Latium.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    → C | warning: ✖ No observations were detected in `truth` for levels: Apulia and Etruria.
                   ℹ Computation will proceed by ignoring those levels.
    There were issues with some computations   A: x1
    There were issues with some computations   A: x1   B: x2   C: x1

    → A | warning: ✖ No observations were detected in `truth` for levels: Apulia and Sicilia.
                   ℹ Computation will proceed by ignoring those levels.
    → B | warning: ✖ No observations were detected in `truth` for level: Bruttium.
                   ℹ Computation will proceed by ignoring those levels.
    → C | warning: ✖ No observations were detected in `truth` for levels: Bruttium, Etruria, and
                     Latium.
                   ℹ Computation will proceed by ignoring those levels.
    → D | warning: ✖ No observations were detected in `truth` for levels: Apulia and Lucania.
                   ℹ Computation will proceed by ignoring those levels.

``` r
# p-value for the two-feature model
care_p_value <- (1 + sum(care_null_auc >= care_auc)) / (1 + length(care_null_auc))
care_auc
```

    [1] 0.4968146

``` r
care_p_value
```

    [1] 0.53

text here

``` r
# histogram of the shuffled two-feature ROC AUCs, with a red line at the
# real two-feature model's ROC AUC
tibble(care_null_auc) |>
ggplot(aes(x = care_null_auc)) +
geom_histogram(bins = 30, fill = "grey70") +
geom_vline(xintercept = care_auc, colour = "red") +
labs(x = "ROC AUC (resampled)", y = "Number of shuffled models") +
theme_minimal()
```

<div id="fig-ROC-AUC-suffled-2">

![](README_files/figure-commonmark/fig-ROC-AUC-suffled-2-1.png)

Figure 6: text here

</div>

text here

## References

Evaluate your model with resampling. tidymodels.
https://www.tidymodels.org/start/resampling/

Pedrucci, Giulia, Ricardo Fernandes, Carlo Cocozza. 2025. “M/OTHERING: A
Database of Terracotta Votive Figurines Representing Adults with
Subadults from Ancient Italy.” Journal of open archaeology data 13: 14.
https://doi.org/10.5334/joad.163

Segarra, Joel, and Jose Luis Araus. 2026. “Spatial Patterns of Early
Neolithic Expansion in the North-Eastern Iberian Peninsula, Western
Mediterranean: A Landscape and Environmental Machine Learning Approach.”
Journal of Archaeological Science, Reports 72 (June). Elsevier
Ltd. doi:10.1016/j.jasrep.2026.105783.
