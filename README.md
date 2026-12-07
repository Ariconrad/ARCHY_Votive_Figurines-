# Votive Figurines Dataset Analysis
Ariana Conrad

## Hypothesis

1- The terracotta votive figurines differ by historical region in the
positions and clothes of the subadult, as well the signs of care towards
the subadult and the contact with the subadult from the adult.

2- There are no distinct differences with positions and the clothes of
the subadult, nor with the signs of care towards the subadult and the
contact with the subadult from the adult by the historical region of the
terracotta votive figurines.

3- There are some distinct differences with positions and the clothes of
the subadult, but not with the signs of care towards the subadult and
the contact with the subadult from the adult by the historical region of
the terracotta votive figurines.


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
library(ggplot2)
```

    Warning: package 'ggplot2' was built under R version 4.5.3

``` r
votive_Figurines <- readxl::read_excel("data/m_othering_14_04_2025.xlsx")  
Variable_data <- votive_Figurines |> slice_head(n = 5) |>
    select(c(-`Modern administrative region`, -`Manufacturing Technique`, -`Exact Location?`, -Latitude, -Longitude, -`Estimated Unc. Radius (km)`, -Site, -`Context Description`, -`Sacred Place Location`, -`Presence of Water?`, -`Buried Person`, -`Additional Votives Related to Motherhood/Childhood`, -`Typology (Pedrucci 2021; 2022)`, -`Sub-Typology (Pedrucci 2021; 2022)`, -`Reported Max. Height (cm)`, -`Complete Object?`, `Number of Subadults`)) 
```

The grouping variables of the data includes the historical region and
settlement. Input variables of the data includes the adults’ position,
subadults position, signs of care towards the subadult, breastfeeding,
and the subadults’ clothes. The weakest link of the data would probably
be the difference of counts of the terracotta votive figurines since
there are a lot more counts for some historical regions than others.

\##A first look without machine learning

``` r
set.seed(459)
votive_Figurines |> ggplot(aes(y = `Number of Items`, x = `Historical region`)) +
  geom_col(fill= "maroon") +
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

\##Predictions

1- My expected outcome would look like a network analysis plot showing
the relationship/connections between variables.

2- My benchmark will be a settlement-stratified permutation null
benchmark, which will evaluate observed spacial patterns while taking
confounding variables into account.

If my hypothesis is right, the output will look like there are
significant differences in features of the terracotta votive figurines
between regions and the benchmark will show the data significantly
different from the null model.

If my null hypothesis is right, the output will look like there are not
significant differences in features of the terracotta votive figurines
between regions and the benchmark will show the data similar to the null
model.

If my alternative explanation is right, the output will look like there
are some differences in features, but not all features, of the
terracotta votive figurines between regions and the benchmark will show
the data on the far-left or far-right tails of the sampling
distribution.
